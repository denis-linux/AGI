#!/usr/bin/env bash
set -Eeuo pipefail

# Local checkout: execute numbered installers from this directory.
# Standalone download / bash stdin: obtain a fresh checkout automatically.
if [[ $(id -u) == 0 ]]; then
  echo "Run as a normal user, not root." >&2
  exit 1
fi

export LC_ALL=C
SOURCE="${BASH_SOURCE[0]:-}"
DIR=""
if [[ -n "$SOURCE" && -f "$SOURCE" ]]; then
  DIR="$(cd -- "$(dirname -- "$SOURCE")" && pwd -P)"
fi

shopt -s nullglob
local_installers=()
if [[ -n "$DIR" ]]; then
  for file in "$DIR"/[1-9]*-install-*.sh; do
    [[ -f "$file" && ! -L "$file" ]] && local_installers+=("$file")
  done
fi

if (( ${#local_installers[@]} == 0 )); then
  command -v git >/dev/null || { echo "git is required for automatic checkout." >&2; exit 1; }
  TMP="$(mktemp -d)"
  trap 'rm -rf -- "$TMP"' EXIT
  echo "[RHIA] Fetching AGI repository..."
  git clone --depth 1 --branch main -- https://github.com/denis-linux/AGI.git "$TMP/AGI"
  DIR="$TMP/AGI/source code/advisor/install"
  printf '[RHIA] Revision: %s\n' "$(git -C "$TMP/AGI" rev-parse HEAD)"
fi

files=()
for file in "$DIR"/*.sh; do
  [[ -f "$file" && ! -L "$file" ]] || continue
  name="${file##*/}"
  [[ "$name" =~ ^[1-9][0-9]*-install-.*\.sh$ ]] || continue
  files+=("$file")
done
if (( ${#files[@]} == 0 )); then
  echo "No numbered installers found in $DIR" >&2
  exit 1
fi
# Numeric version ordering: 1, 2, ... 10. NUL-safe paths.
mapfile -d '' -t ordered < <(printf '%s\0' "${files[@]}" | sort -zV)
echo "[RHIA] Installation plan:"
printf '  %s\n' "${ordered[@]##*/}"
for file in "${ordered[@]}"; do
  bash -n "$file"
done
if [[ "${1:-}" == "--list" ]]; then exit 0; fi
if (( $# != 0 )); then echo "Usage: $0 [--list]" >&2; exit 2; fi

for file in "${ordered[@]}"; do
  printf '\n[RHIA] Installing %s\n' "${file##*/}"
  if (cd -- "$DIR" && bash "$file"); then
    printf '[RHIA] OK: %s\n' "${file##*/}"
  else
    rc=$?
    printf '[RHIA] FAILED: %s (exit %s)\n' "${file##*/}" "$rc" >&2
    exit "$rc"
  fi
done
printf '\n[RHIA] All %s installers completed successfully.\n' "${#ordered[@]}"
