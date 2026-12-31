---
name: install-cli
description: "Write the claude-security command to ~/.local/bin, to run a scan by name from your shell."
disable-model-invocation: true
source_repo: anthropics/claude-plugins-official
license: Apache-2.0
license_source: "https://github.com/anthropics/claude-plugins-official/blob/c9308d8f85c0dd11919e9c9620743e5246980241/LICENSE"

---

Run `python3 "${CLAUDE_PLUGIN_ROOT}/scripts/cli.py" --install` as one Bash command. Show its output as printed. Do nothing else. If Claude Code does not allow the call, say so, and that nothing was installed.
