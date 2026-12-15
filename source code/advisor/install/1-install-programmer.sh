#!/usr/bin/env bash
set -Eeuo pipefail
umask 077
if [[ $(id -u) == 0 ]]; then
  echo "Run as a normal user, not root." >&2; exit 1
fi
PREFIX="$(realpath -m "${RHIA_PROGRAMMER_HOME:-$HOME/.local/share/rhia/programmer}")"
PYTHON="${PYTHON_BIN:-python3}"
VERSION="${OPENHANDS_VERSION:-1.69.0}"
"$PYTHON" -c 'import sys; assert sys.version_info >= (3,12), "Python 3.12+ required"'
mkdir -p "$PREFIX"
if [[ ! -x "$PREFIX/venv/bin/python" ]]; then
  "$PYTHON" -m venv "$PREFIX/venv"
fi
"$PREFIX/venv/bin/python" -m pip install "openhands-sdk==$VERSION" "openhands-tools==$VERSION"
"$PREFIX/venv/bin/python" -m pip check
cat > "$PREFIX/programmer.py" <<'PY'
import argparse
import os
from pathlib import Path
from openhands.sdk import LLM, Agent, Conversation, Tool
from openhands.tools.terminal import TerminalTool
from openhands.tools.file_editor import FileEditorTool
from openhands.tools.task_tracker import TaskTrackerTool

p = argparse.ArgumentParser(description="RHIA Advisor Programmer")
p.add_argument("--workspace", required=True)
p.add_argument("--allow-local-execution", action="store_true",
               help="Acknowledge terminal runs with your OS user's permissions")
p.add_argument("task")
a = p.parse_args()
if os.geteuid() == 0 or not a.allow_local_execution:
    p.error("Use a non-root isolated account/container and explicitly allow execution.")
workspace = Path(a.workspace).expanduser().resolve(strict=True)
if not workspace.is_dir() or workspace in (Path.home(), Path("/")):
    p.error("Choose a dedicated project directory.")
model = os.environ.get("LLM_MODEL")
if not model:
    p.error("Set LLM_MODEL to provider/model or openai/<API model ID>.")
base = os.environ.get("LLM_BASE_URL") or None
key = os.environ.get("LLM_API_KEY")
if not key:
    p.error("Set LLM_API_KEY (a dummy value is fine for a local unauthenticated API).")
llm = LLM(model=model, base_url=base, api_key=key,
          native_tool_calling=os.getenv("LLM_NATIVE_TOOL_CALLING", "1") != "0")
agent = Agent(llm=llm, tools=[Tool(name=t.name) for t in
              (TerminalTool, FileEditorTool, TaskTrackerTool)])
conversation = Conversation(agent=agent, workspace=str(workspace))
conversation.send_message(
    "Implement the following task in the project. Inspect existing files first. "
    "Plan, edit, build, run relevant tests and fix errors. Preserve unrelated work. "
    "Do not use sudo, access secrets, change files outside the project or push remotely. "
    "Report actual tests, remaining issues and exact launch commands. "
    "Never claim success without evidence.\n\nTask:\n" + a.task
)
conversation.run()
print("Agent run ended; inspect its report and test results.")
PY
"$PREFIX/venv/bin/python" "$PREFIX/programmer.py" --help >/dev/null
"$PREFIX/venv/bin/python" -m pip freeze > "$PREFIX/requirements.lock"
cat > "$PREFIX/run-programmer.sh" <<'RUN'
#!/usr/bin/env bash
set -Eeuo pipefail
HERE="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
exec timeout --kill-after=30s "${RHIA_TIMEOUT:-3600s}" "$HERE/venv/bin/python" "$HERE/programmer.py" "$@"
RUN
chmod 700 "$PREFIX/run-programmer.sh"
printf '\nInstalled: %s/run-programmer.sh\nNo model downloaded or API called.\n' "$PREFIX"
