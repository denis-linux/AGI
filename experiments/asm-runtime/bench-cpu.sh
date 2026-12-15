#!/usr/bin/env bash
# AGI experiment 01: CPU inference, identical Q8_0 weights.
set -Eeuo pipefail
ROOT="${BENCH_ROOT:-$HOME/.cache/agi-asm-bench}"
THREADS="${THREADS:-1,4,8,18,36}"
REPEATS="${REPEATS:-3}"
mkdir -p "$ROOT"
ROOT="$(cd "$ROOT" && pwd)"
RUN="$ROOT/results/$(date -u +%Y%m%dT%H%M%SZ)-$$"
mkdir -p "$RUN"
exec > >(tee "$RUN/run.log") 2>&1
trap 'echo "FAILED at line $LINENO; logs: $RUN" >&2' ERR
for cmd in git curl nasm ld make python3 sha256sum tar; do
  command -v "$cmd" >/dev/null || { echo "Missing $cmd. Install: sudo apt-get install git curl nasm binutils make python3 python3-venv ca-certificates"; exit 1; }
done
for flag in avx2 fma f16c; do
  grep -qw "$flag" /proc/cpuinfo || { echo "Missing CPU flag: $flag"; exit 1; }
done
echo "Results: $RUN"
lscpu > "$RUN/lscpu.txt"
free -h > "$RUN/memory.txt"
uname -a > "$RUN/uname.txt"
if [[ ! -d "$ROOT/llm.asm/.git" ]]; then
  git clone --depth 1 https://github.com/alesha-pro/llm.asm.git "$ROOT/llm.asm"
fi
cd "$ROOT/llm.asm"
git rev-parse HEAD | tee "$RUN/asm-commit.txt"
# Do not pull automatically: repeat runs use the same source revision.
make inference FAST_Q8=1
python3 -m venv "$ROOT/venv"
"$ROOT/venv/bin/python" -m pip install numpy
mkdir -p "$ROOT/models" "$ROOT/llama"
GGUF="$ROOT/models/Qwen3-0.6B-Q8_0.gguf"
ASM="$ROOT/models/qwen3-0.6b-q8_0.asmbin"
if [[ ! -s "$GGUF" ]]; then
  curl -fL --retry 3 'https://huggingface.co/Qwen/Qwen3-0.6B-GGUF/resolve/23749fefcc72300e3a2ad315e1317431b06b590a/Qwen3-0.6B-Q8_0.gguf' -o "$GGUF.part"
  mv "$GGUF.part" "$GGUF"
fi
"$ROOT/venv/bin/python" scripts/export_gguf_qwen3.py --gguf "$GGUF" --out "$ASM"
ARCHIVE="$ROOT/llama-b13093-bin-ubuntu-x64.tar.gz"
if [[ ! -s "$ARCHIVE" ]]; then
  curl -fL --retry 3 'https://github.com/ggml-org/llama.cpp/releases/download/b13093/llama-b13093-bin-ubuntu-x64.tar.gz' -o "$ARCHIVE.part"
  mv "$ARCHIVE.part" "$ARCHIVE"
fi
echo "3fd8d1d38eb8e02025edbd4a9e4ce2f68ed35ea8436c1608e68212058abf53ff  $ARCHIVE" | sha256sum -c -
tar -xzf "$ARCHIVE" -C "$ROOT/llama"
LLAMA_BENCH="$(find "$ROOT/llama" -type f -name llama-bench -print -quit)"
[[ -n "$LLAMA_BENCH" && -x "$LLAMA_BENCH" ]]
export LD_LIBRARY_PATH="$(dirname "$LLAMA_BENCH"):${LD_LIBRARY_PATH:-}"
export PATH="$ROOT/venv/bin:$PATH"
sha256sum "$GGUF" "$ASM" build/asm-llm "$LLAMA_BENCH" > "$RUN/sha256.txt"
# Upstream harness checks comparable workloads and complete samples.
args=(--qwen3-q8 --asm-bin "$PWD/build/asm-llm" --llama-bench "$LLAMA_BENCH" -m "$ASM" -g "$GGUF" -p 34 -n 64 -t "$THREADS" -r "$REPEATS" --out "$RUN/bench" --report "$RUN/report.json")
mkdir -p "$RUN/bench"
bash scripts/bench_compare.sh "${args[@]}" --check-tools
bash scripts/bench_compare.sh "${args[@]}"
echo "DONE: $RUN"
echo "Send report.json and run.log for analysis."
# No GPU, sudo, kernel changes or automatic upload.
