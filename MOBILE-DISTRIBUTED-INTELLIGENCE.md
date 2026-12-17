# Mobile Distributed Intelligence (MDI/1)

> **Расширение 17.12.2026 — [HDI/1](HETEROGENEOUS-DISTRIBUTED-INTELLIGENCE.md):** мобильный режим является частным случаем гетерогенной сети любых авторизованных устройств. Телефоны, ноутбуки, серверы, ПК и IoT предоставляют специализированные инструменты; задачи распределяются по измеренным возможностям и исполняются параллельно при независимости. Offline phone-only сохраняется как режим, а не ограничение архитектуры.

> **Canonical AU/1:** [Autonomous Unit](AUTONOMOUS-UNIT.md) takes precedence: each Unit has its own local answering LLM and private host-local database; local execution first, peer answers only when needed. No mandatory shared knowledge database or distributed inference. Shared task metadata is not shared employee memory.

> [DUNA/1 — Departmental Unit Network](DEPARTMENTAL-UNIT-NETWORK.md): independent professional pools, capability routing, per-department load balancing, shared host resource arbitration, durable task leases, HA and validated personal learning and optional peer knowledge exchange. Extends MDI; preserves tier permissions. Proposed, not implemented.
Status: proposed, not implemented. Primary engineering goal: offline mobile intelligence with optional horizontal scaling, minimal context and communication cost. Scientific novelty is secondary and unproven.

## Architecture
Logical Unit = role + task state + memory references + permissions + budget. Each Unit runs its own local LLM and private database; optional co-location may share immutable weights, never inference state or personal memory. CPU handles scheduling, tools and lookup; CPU/GPU/NPU inference placement is benchmark-driven. A million logical units is not a million simultaneous models or mathematical neurons. Phone-only mode must work without server; LAN and WAN are optional extensions.
Preserve Mini-AI → Assist → Advisor permissions: deterministic tools and retrieval at all tiers, generative peer delegation only Advisor. Memory operator defaults to deterministic search, optional model subject to tier policy. Existing FNA/CCS/CBC/OEL remain subordinate mechanisms. No mandatory large Professor or cloud.
```mermaid
flowchart TD
 U[Phone request] --> R[Router and budget]
 R --> K{Verified skill?}
 K -->|yes| T[Deterministic executor]
 K -->|no| N[Unit-local LLM]
 N <--> M[Private Unit database and memory operator]
 N --> D[Bounded task DAG]
 D --> W[Local or remote workers]
 W --> V[Verify and aggregate]
 T --> V
 V --> A[Response]
 V --> S[Versioned experience]
```
## Execution algorithm
1. Authenticate request; assign root ID, goal, deadline, acceptance tests and resource budget.
2. Check exact cache and verified skill applicability; execute directly if sufficient.
3. Otherwise route to smallest sufficient model; tokenize user input once where feasible; reuse compatible prefix KV cache.
4. Retrieve only required evidence using typed queries, local index, content hashes and provenance; pin constraints and replace irrelevant context via CCS. Do not feed whole DB into model.
5. Decompose into DAG only when useful. Estimate local versus remote completion cost (queue + compute + transfer + RTT), quality, energy, privacy and deadline. Prefer local; escalate only if permitted.
6. Reserve disjoint child budgets atomically; schedule ready tasks with bounded queues and per-tenant fairness. Workers pull leases; deduplicate by task ID and input/version hash.
7. Workers execute typed tools or bounded inference; return status, structured results, evidence refs, uncertainty and resource usage. Dependencies unlock on verified completion.
8. Aggregate hierarchically; verify with tests or independent checks; retry only idempotent work with jitter, deadline and retry budget. Cancel descendants when no longer needed.
9. Render human answer only at boundary. Commit verified experience with version, tests and applicability; quarantine unverified updates.
10. On budget exhaustion return verified partial result or explicit failure; release leases and resources.
## Protocol
L0 opcodes/IDs; L1 typed numeric data; L2 content-addressed references; L3 embeddings with model/version; L4 natural language; L5 full context only when justified. JSON prototype then benchmark Protobuf/MessagePack. Example request {root_id,task_id,parent_id,op,input_ref,deadline,priority,budget,capability,version}; result {task_id,status,output_ref,evidence,usage,error}. Authenticated encrypted transport, scoped permissions, schema validation, replay protection. Never execute arbitrary remote code without sandbox and authorization. Hidden states require compatible models/trained adapters; no assumption of universal latent language.
Tokenization itself is usually cheaper than prefill/decode and KV memory. Ordinary LLMs still need tokens; structured messages bypass LLM when possible. References do not magically make data visible to model. Measure tokenizer, prefill, decode separately.
## Cluster
Illustrative 100 regions × 100 groups × 100 logical units = 1M. Sharded capability directory, replicated coordinators, bounded neighbor sets, local-first routing, direct authorized peer exchange when useful. No all-to-all broadcast or single global scheduler. Full mesh potential pairs N(N-1)/2 = 499999500000 at N=1M. Logical groups can share a physical host; locality must distinguish in-process, LAN and WAN. Leases, fencing, idempotency, checkpoints, replica failover; eventual consistency for experience, strong atomic reservation for budgets. Offline local operation; reconcile versioned knowledge after reconnect.
## Capacity and peaks
R=N*a*r*f requests/s; payload traffic R*(request_bytes+response_bytes); WAN fraction (1-locality)*traffic. Example N=1M,a=.1,r=5,f=2,256 bytes each direction: 1M requests/s,512 MB/s aggregate payload,51.2 MB/s WAN at 90% locality. Excludes headers, replication, retries, discovery. At all active multiply by 10. Fanout 3 at depth 8 yields 6561 tasks at that level; total 9841 including root. Queue stability requires arrival rate below measured service capacity; track p95/p99, queue age, utilization and packet rate. A small message can saturate packet processing before bandwidth. Compute and DB may dominate; do not assume server load negligible.
Peak triggers: recursive fanout, cache misses, synchronized inference, completion fan-in, replication, model loads, failover and retries. Mitigation: global root budgets, bounded queues, backpressure, admission control, token buckets, circuit breakers, singleflight cache misses, jitter, batching, hierarchical reduction, reserve capacity and load shedding. Example root budget 100 descendants, depth 5, 1 MiB network, 10 LLM calls, 5s deadline, 2 retries; tune empirically, never copy full budget to children.
Memory per host = resident model weights + active KV + runtime + private Unit databases + state + cache. 1M × 1 KiB = 1.024 GB raw state, excluding indexes and overhead. Store dormant states on disk; limit active contexts and thermal load. Android background restrictions and battery must be tested.
## Implementation and tests
Candidates: llama.cpp/MNN/ExecuTorch/LiteRT/ONNX Runtime Mobile; SQLite FTS5/BM25/OpenViking, USearch/FAISS; TCP/QUIC, NATS/libp2p/Kademlia; OpenTelemetry/Prometheus; SimPy/ns-3. Choose by measured results, not mandatory dependencies.
Stages: one Unit on Xeon/RTX3050; 10 logical units; 1000 logical units; Android offline; multiple devices; 100k and 1M simulated units; verified skill reuse. Simulated nodes do not establish physical scalability.
Compare monolithic LLM, RAG, structured tools, shared runtime, distributed DAG and adaptive scheduling at matched quality. Measure correctness, tokens/task, prefill/decode, cache hits, tasks/s, p50/p95/p99, bytes/task, packet rate, CPU/GPU/NPU, RAM, energy/task, temperature, queue depth, retries, failures and recovery. Sweep active fraction, fanout, payload, locality, cache hit rate and failures. Separate open-loop arrival tests from closed-loop throughput. Report saturation knee and confidence intervals, no fabricated results.
