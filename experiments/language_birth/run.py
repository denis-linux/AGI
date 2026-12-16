#!/usr/bin/env python3
"""Python 3.10+. Random-init language learning and book-guided algorithm search."""
import os,sys,subprocess,venv,argparse,json,time,random,itertools,re,urllib.request
from pathlib import Path
p=argparse.ArgumentParser()
p.add_argument('--steps',type=int,default=20000)
p.add_argument('--rounds',type=int,default=8)
p.add_argument('--out',default='language_results')
p.add_argument('--device',default='auto')
p.add_argument('--smoke',action='store_true')
p.add_argument('--ollama-model',default='')
p.add_argument('--seeds',type=int,default=3)
p.add_argument('--loss-tolerance',type=float,default=.05)
a=p.parse_args()
if a.seeds<1 or a.rounds<1: p.error('positive seeds and rounds required')
root=Path(a.out).resolve(); root.mkdir(parents=True,exist_ok=True)
root=root/'v2'; root.mkdir(exist_ok=True)
if not os.environ.get('LB_ENV'):
    env=root.parent/'.venv'; exe=env/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
    if not exe.exists(): venv.EnvBuilder(with_pip=True).create(env)
    subprocess.check_call([str(exe),'-m','pip','install','torch','datasets==3.6.0','tokenizers==0.21.4'])
    os.environ['LB_ENV']='1'
    os.execv(str(exe),[str(exe),str(Path(__file__).resolve()),*sys.argv[1:]])
import torch
from torch import nn
from torch.nn import functional as F
from tokenizers import Tokenizer,models,trainers,pre_tokenizers,decoders
torch.set_num_threads(4)
dev=('cuda' if torch.cuda.is_available() else 'cpu') if a.device=='auto' else a.device
if dev=='cuda': torch.set_float32_matmul_precision('high')
T=96; B=32 if not a.smoke else 2
names='Alice Bob Emma Jack Lily Tom Anna Ben Lucy Sam Mia Leo'.split()
objects='apple ball book cup key hat pen toy'.split()
colors='red blue green yellow white black'.split()
places='kitchen garden bedroom school park office'.split()
cases=list(itertools.product(names,objects,colors,places)); random.Random(123).shuffle(cases)
def example(c,k):
    n,o,col,loc=c
    q,ans=[(f'What does {n} have?',o),(f'What color is the {o}?',col),(f'Where is {n}?',loc)][k]
    return f'{n} has a {col} {o}. {n} is in the {loc}. Question: {q} Answer:',ans
records=[q+' '+ans+'.' for c in cases[900:] for k in range(3) for q,ans in [example(c,k)]]
cache=root.parent/'stories.json'
if a.smoke: stories=['Once upon a time a cat played in a garden.']*20
elif cache.exists(): stories=json.loads(cache.read_text())
else:
    from datasets import load_dataset
    stories=[r['text'] for r in itertools.islice(load_dataset('roneneldan/TinyStories',split='train',streaming=True),20000)]
    cache.write_text(json.dumps(stories))
cut=int(len(stories)*.95)
tok=Tokenizer(models.BPE(unk_token='[UNK]')); tok.pre_tokenizer=pre_tokenizers.ByteLevel(add_prefix_space=False); tok.decoder=decoders.ByteLevel()
tok.train_from_iterator(itertools.chain(stories[:cut],records),trainers.BpeTrainer(vocab_size=2048,special_tokens=['[UNK]','[EOS]'],initial_alphabet=pre_tokenizers.ByteLevel.alphabet()))
tok.save(str(root/'tokenizer.json')); V=tok.get_vocab_size(); eos=tok.token_to_id('[EOS]')
def stream(rows): return torch.tensor(list(itertools.chain.from_iterable(tok.encode(s).ids+[eos] for s in rows)))
books=stream(stories[:cut]); facts=stream(records); val=stream(stories[cut:])
def batch(data,g,b=B):
    if len(data)<=T: data=data.repeat(T//len(data)+2)
    i=torch.randint(len(data)-T,(b,),generator=g)
    z=data[i[:,None]+torch.arange(T+1)].to(dev); return z[:,:-1],z[:,1:]
class Model(nn.Module):
    def __init__(self,width=128):
        super().__init__()
        self.emb=nn.Embedding(V,width); self.pos=nn.Embedding(T,width)
        self.layers=nn.ModuleList([nn.TransformerEncoderLayer(width,4,4*width,dropout=0,batch_first=True,norm_first=True,activation='gelu') for _ in range(4)])
        self.norm=nn.LayerNorm(width); self.head=nn.Linear(width,V,bias=False); self.head.weight=self.emb.weight
    def forward(self,x):
        t=x.size(1); z=self.emb(x)+self.pos(torch.arange(t,device=x.device))
        mask=torch.ones(t,t,device=x.device,dtype=torch.bool).triu(1)
        for layer in self.layers: z=layer(z,src_mask=mask,is_causal=True)
        return self.head(self.norm(z))
@torch.no_grad()
def assess(m,subset):
    m.eval(); hits=[0]*3; counts=[0]*3; groups={}
    for i,c in enumerate(subset):
        k=i%3; q,ans=example(c,k); ids=tok.encode(q).ids
        groups.setdefault(len(ids),[]).append((ids,ans,k,q))
    samples=[]
    for group in groups.values():
        for j in range(0,len(group),32):
            rows=group[j:j+32]; x=torch.tensor([r[0] for r in rows],device=dev); L=x.size(1)
            for _ in range(6): x=torch.cat((x,m(x[:,-T:])[:,-1].argmax(-1,keepdim=True)),1)
            for ids,(_,ans,k,q) in zip(x[:,L:].tolist(),rows):
                pred=tok.decode(ids); words=re.findall('[a-z]+',pred.lower()); hits[k]+=bool(words and words[0]==ans); counts[k]+=1
                if len(samples)<3: samples.append([q,ans,pred])
    m.train(); return [h/max(1,n) for h,n in zip(hits,counts)],samples
def log(row):
    print(json.dumps(row),flush=True)
    with (root/'metrics.jsonl').open('a') as f: f.write(json.dumps(row)+'\n')
def run(cfg,label,seed=42,final=False):
    torch.manual_seed(seed); rng=random.Random(seed); g=torch.Generator().manual_seed(seed)
    m=Model().to(dev); opt=torch.optim.AdamW(m.parameters(),lr=cfg['lr'])
    start=time.perf_counter(); streak=0; limit=2 if a.smoke else a.steps
    for step in range(limit+1):
        if step==0 or step%250==0 or step==limit:
            scores,samples=assess(m,cases[:12] if a.smoke else cases[:300])
            m.eval()
            with torch.no_grad():
                vg=torch.Generator().manual_seed(999)
                losses_val=[]
                for _ in range(1 if a.smoke else 8):
                    x,y=batch(val,vg,8); losses_val.append(float(F.cross_entropy(m(x).flatten(0,1),y.flatten())))
                loss=sum(losses_val)/len(losses_val)
            m.train()
            elapsed=time.perf_counter()-start
            log(dict(run=label,step=step,seconds=elapsed,tokens=step*B*T,scores=scores,val_loss=loss,examples=samples))
            streak=streak+1 if min(scores)>=.8 else 0
            if streak>=3 or step==limit:
                result=dict(config=cfg,seconds=elapsed,step=step,quality=min(scores),loss=loss,passed=streak>=3)
                if final:
                    result['holdout'],_=assess(m,cases[300:900])
                    result['holdout_loss']=loss
                torch.save(m.state_dict(),root/(label+'.pt'))
                return result
        if step==limit: break
        ratio=cfg['mix']
        if cfg['curriculum']: ratio=ratio*(.5+.5*min(1,(step+1)/500))
        x,y=batch(facts if rng.random()<ratio else books,g)
        opt.zero_grad(set_to_none=True)
        logits=m(x); losses=F.cross_entropy(logits.flatten(0,1),y.flatten(),reduction='none')
        loss=losses.mean()
        if cfg['hard']: loss=.5*loss+.5*losses.topk(max(1,losses.numel()//2)).values.mean()
        loss.backward(); nn.utils.clip_grad_norm_(m.parameters(),1); opt.step()
def rank(r):
    return (int(r['passed']),-r['seconds'] if r['passed'] else r['quality'],-r['loss'])
def propose(text,cfg):
    # Explicit heuristic transfer, not proof of latent algorithm discovery.
    rules=[('practice|repeat|habit|exercise','mix',.65,'practice -> increase task examples'),('gradual|simple|step|begin','curriculum',True,'progressive difficulty -> curriculum'),('error|mistake|failure|difficult','hard',True,'learn from errors -> emphasize high-loss tokens'),('slow|careful|patience','lr',.0003,'careful progress -> smaller learning rate')]
    choices=[(k,v,why) for pattern,k,v,why in rules if re.search(pattern,text,re.I) and cfg[k]!=v]
    if a.ollama_model:
        prompt='Extract a transferable learning strategy from this book excerpt. Return JSON with key (mix,curriculum,hard,lr), value, reason. Current configuration: '+json.dumps(cfg)+'\n'+text[:12000]
        try:
            req=urllib.request.Request('http://127.0.0.1:11434/api/generate',data=json.dumps(dict(model=a.ollama_model,prompt=prompt,stream=False,format='json')).encode(),headers={'Content-Type':'application/json'})
            with urllib.request.urlopen(req,timeout=300) as r: proposal=json.loads(json.load(r)['response'])
            k,v=proposal['key'],proposal['value']
            valid={'mix':[.35,.5,.65,.8],'curriculum':[True,False],'hard':[True,False],'lr':[.0003,.0005,.001]}
            if k in valid and v in valid[k] and cfg[k]!=v: return {**cfg,k:v},str(proposal.get('reason','model proposal'))
        except Exception as e: print('Ollama proposal failed:',e,flush=True)
    if not choices: return None,'No applicable rule'
    k,v,why=choices[0]; return {**cfg,k:v},why
# Paired multi-seed search with a random-search control and persistent deduplication.
import statistics,hashlib
base=dict(lr=.0005,mix=.5,curriculum=False,hard=False)
seeds=list(range(42,42+(1 if a.smoke else a.seeds)))
space=list(dict(lr=l,mix=m,curriculum=c,hard=h) for l,m,c,h in itertools.product([.0003,.0005,.001],[.35,.5,.65,.8],[False,True],[False,True]))
def key(c): return json.dumps(c,sort_keys=True)
signature=hashlib.sha256(json.dumps(dict(steps=a.steps,seeds=seeds,device=dev,smoke=a.smoke,torch=torch.__version__,stories=hashlib.sha256(json.dumps(stories).encode()).hexdigest()),sort_keys=True).encode()).hexdigest()[:16]
memory=root/('memory_'+signature+'.json')
archive=json.loads(memory.read_text()) if memory.exists() else {}
def persist():
    tmp=memory.with_suffix('.tmp'); tmp.write_text(json.dumps(archive,indent=2)); tmp.replace(memory)
def evaluate(c):
    k=key(c)
    if k in archive: return archive[k]
    label=signature+'_'+hashlib.sha256(k.encode()).hexdigest()[:12]
    rows=[run(c,label+'_'+str(seed),seed=seed) for seed in seeds]
    result=dict(config=c,runs=rows,seconds=statistics.median(r['seconds'] for r in rows),step=statistics.median(r['step'] for r in rows),loss=statistics.mean(r['loss'] for r in rows),quality=min(r['quality'] for r in rows),passed=all(r['passed'] for r in rows))
    archive[k]=result; persist(); return result
baseline=evaluate(base)
def eligible(r):
    return r['passed'] and r['loss']<=baseline['loss']*(1+a.loss_tolerance)
def score(r):
    return (eligible(r),-r['step'] if eligible(r) else r['quality'],-r['seconds'] if eligible(r) else -r['loss'])
def choose(old,new): return new if score(new)>score(old) else old
# Local sources may be added as plain text in books/. Gutenberg IDs are fallback sources.
sources=[]
for path in sorted(Path('books').glob('*.txt')):
    sources.append((str(path),path.read_text(errors='replace')))
for ident in [16286,132,5657,1342,11,84,98,1661,174,76]:
    if a.smoke: sources.append((str(ident),'practice gradual error')); continue
    path=root.parent/('book_'+str(ident)+'.txt')
    try:
        if not path.exists():
            with urllib.request.urlopen(f'https://www.gutenberg.org/cache/epub/{ident}/pg{ident}.txt',timeout=30) as r: path.write_bytes(r.read())
        sources.append((str(ident),path.read_text(errors='replace')))
    except Exception as e: log(dict(source=ident,error=str(e)))
rules=[('practice|repeat|habit|exercise','mix',[.65,.8],'practice'),('gradual|simple|step|begin','curriculum',[True],'progression'),('error|mistake|failure|difficult','hard',[True],'error focus'),('slow|careful|patience','lr',[.0003],'careful progress'),('quick|speed|rapid','lr',[.001],'rapid progress')]
best=baseline; guided_seen={key(base)}; control_seen={key(base)}
control=baseline; rng=random.Random(731)
for i in range(a.rounds):
    proposals={}
    for source,body in sources:
        for pattern,k,values,reason in rules:
            if re.search(pattern,body,re.I):
                for v in values:
                    c={**best['config'],k:v}
                    if key(c) not in guided_seen: proposals.setdefault(key(c),(c,source,reason))
    if a.ollama_model and sources:
        source,body=sources[i%len(sources)]
        c,reason=propose(body,best['config'])
        if c and key(c) not in guided_seen: proposals={key(c):(c,source,reason),**proposals}
    if not proposals: break
    c,source,reason=next(iter(proposals.values()))
    guided_seen.add(key(c)); trial=evaluate(c)
    old=best; best=choose(best,trial)
    log(dict(arm='guided',round=i,source=source,reason=reason,accepted=best is not old,candidate=trial))
    options=[c for c in space if key(c) not in control_seen]
    if not options: break
    c=rng.choice(options); control_seen.add(key(c)); trial=evaluate(c)
    control=choose(control,trial)
    log(dict(arm='random_control',round=i,candidate=trial))
    (root/'best.json').write_text(json.dumps(dict(guided=best,control=control,baseline=baseline),indent=2))
# Independent paired seeds and untouched combination holdout, for all arms.
confirmation={}
for arm,r in [('baseline',baseline),('guided',best),('control',control)]:
    confirmation[arm]=[run(r['config'],signature+'_final_'+arm+'_'+str(seed),seed=seed,final=True) for seed in range(142,142+len(seeds))]
result=dict(baseline=baseline,guided=best,control=control,confirmation=confirmation,guided_trials=len(guided_seen)-1,control_trials=len(control_seen)-1,loss_tolerance=a.loss_tolerance)
(root/'result.json').write_text(json.dumps(result,indent=2))
print('Finished:',root)
