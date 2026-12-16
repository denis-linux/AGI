#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out="$HOME/Downloads/AGI-$(date +%Y%m%d-%H%M%S)-$$"
mkdir -p "$out"
python3 -u agi_stress.py "$@" --output "$out/agi_report.json" 2>&1 | tee "$out/agi_stress.log"
printf '\nОтчёт: %s\nЛог: %s\n' "$out/agi_report.json" "$out/agi_stress.log"
if [[ "$(uname -s)" == Darwin ]]; then open -R "$out/agi_report.json" || true; fi
