# Advisor Programmer — first implementation

Install the agent harness only, without LLM weights. OpenHands SDK/tools pinned to 1.69.0; Python 3.12+, Linux, venv and GNU timeout required.

```bash
bash "source code/advisor/install/1-install-programmer.sh"
```

If venv support is missing on Ubuntu, install the matching python3-venv package separately. No sudo is used by the installer.

Connect an already-running OpenAI-compatible server (llama.cpp, Ollama /v1, vLLM or LM Studio). Replace coder with the exact served model ID. Check GET /v1/models if supported.

```bash
export LLM_BASE_URL=http://127.0.0.1:8080/v1
export LLM_MODEL=openai/coder
export LLM_API_KEY=local
mkdir -p "$HOME/rhia-work/demo"
"$HOME/.local/share/rhia/programmer/run-programmer.sh" --workspace "$HOME/rhia-work/demo" --allow-local-execution "Create a small C program, Makefile, tests and README. Build and test it."
```

For cloud providers use their supported LiteLLM provider/model identifier and real API key; unset LLM_BASE_URL unless a custom endpoint is required. Do not commit keys. Cloud providers receive project context. LLM_NATIVE_TOOL_CALLING=0 optionally requests SDK's non-native tool mode; compatibility depends on the model. RHIA_TIMEOUT defaults to 3600s. RHIA_PROGRAMMER_HOME and PYTHON_BIN override installation location/interpreter.

Architecture: Advisor → task → Programmer runner → OpenHands SDK → existing Coder API → terminal/file editor/task tracker → execution feedback → report. This first version is a CLI callable by Advisor; no network-facing agent service or Advisor orchestration is installed.

Security: local workspace is NOT a sandbox. The terminal runs with the OS user's permissions; prompt restrictions do not enforce isolation. Run only on a dedicated unprivileged account or inside an isolated container without secrets and with restricted network access. Do not use root or mount sensitive host folders. Explicit opt-in is required. Timeout is not a resource/security sandbox. Review results before integrating or publishing.

Installer checks dependency consistency and Python tool imports via --help. End-to-end model calls and code execution remain untested on target hardware.

## Install all Advisor components

Download the dispatcher and run it (no manual clone required):

```bash
curl -fL 'https://raw.githubusercontent.com/denis-linux/AGI/main/source%20code/advisor/install/0-install-list.sh' -o 0-install-list.sh && bash 0-install-list.sh
```

Review downloaded scripts before execution; main is mutable. The dispatcher uses a temporary checkout if no numbered installers are beside it, runs regular files named `1-install-*.sh`, `2-install-*.sh`, etc. in version order, checks Bash syntax first, skips itself and stops at the first failure. Use `--list` to preview. From an existing checkout run `bash "source code/advisor/install/0-install-list.sh"`. Local checkout uses local files, not automatic updates. Future installers must follow the numbered naming convention and should be safe to rerun. No LLM is installed by the current programmer installer.
