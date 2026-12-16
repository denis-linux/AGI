#!/usr/bin/env python3
"""AGI capacity sweep: analytical offered-load model, not hardware benchmark."""
import argparse, json, math
from pathlib import Path

def run(a):
    report=[]
    for rate in (1,6,30,60,300):
        routers=1
        n=1
        while True:
            peer=n*rate/60 if n>1 else 0
            traffic=2*peer
            work=a.external/60+peer/n
            def measure(r):
                return {'router':traffic/(r*a.router), 'network':traffic*a.bytes*8/(r*a.mbps*1e6), 'llm':work*a.llm_seconds, 'rag':work*a.rag_seconds}
            before=measure(routers)
            old=routers
            # Compare ideal independent router shards against the same offered load.
            needed=max(1,math.ceil(traffic/(a.router*a.target)),math.ceil(traffic*a.bytes*8/(a.mbps*1e6*a.target)))
            if max(before['router'],before['network'])>=1:
                routers=max(routers,needed)
            after=measure(routers)
            local=max(after['llm'],after['rag'])
            bottlenecks=[k for k,v in before.items() if v>=1]
            row={'units':n,'peer_calls_per_unit_min':rate,'offered_messages_sec':traffic,'routers_before':old,'routers_after':routers,'before':before,'after':after,'bottlenecks':bottlenecks,'router_backlog_growth_sec_before':max(0,traffic-min(old*a.router,old*a.mbps*1e6/(8*a.bytes))),'stable_after':max(after.values())<1,'estimated_external_completion_upper_bound_sec':n*a.external/60/max(1,max(after.values())),'action':('add_router_shards' if routers>old else 'none'),'local_action':('reduce_peer_rate_or_measure_faster_local_pipeline' if local>=1 else 'none')}
            report.append(row)
            if bottlenecks or n==a.max_units: print(f"rate={rate:3}/min N={n:>10,} bottlenecks={','.join(bottlenecks) or '-'} routers={old}->{routers} peak={max(after.values()):.2f}")
            if n==a.max_units: break
            n=min(a.max_units,max(n+1,math.ceil(n*a.growth)))
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    for name,default,typ in [('max-units',1000000,int),('growth',1.25,float),('router',100,float),('mbps',1,float),('bytes',1024,int),('external',6,float),('llm-seconds',1,float),('rag-seconds',.05,float),('target',.75,float)]: p.add_argument('--'+name,default=default,type=typ)
    p.add_argument('--output',default=str(Path.home() / 'Downloads' / 'agi_report.json'));a=p.parse_args()
    if not all(math.isfinite(x) and x>0 for k,x in vars(a).items() if k!='output') or a.growth<=1 or not 0<a.target<1: p.error('positive finite parameters, growth > 1, target between 0 and 1 required')
    rows=run(a)
    summary=[]
    for rate in (1,6,30,60,300):
        subset=[r for r in rows if r['peer_calls_per_unit_min']==rate]
        summary.append({'rate':rate,'first_sampled_bottleneck':next((r for r in subset if r['bottlenecks']),None),'last_stable_sample':max((r['units'] for r in subset if r['stable_after']),default=None),'final':subset[-1]})
    output = Path(a.output).expanduser().resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({'model':'ideal sharded fluid capacity; no measured latency, recursive calls or hardware constraints','config':vars(a),'summary':summary,'rows':rows},indent=2),encoding='utf-8')
    print('Полный путь к отчёту:', output)
if __name__=='__main__': main()