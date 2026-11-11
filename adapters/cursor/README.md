# Cursor adapter

Cursor-only wiring for this library. The skills themselves live at the repo root and are agent-neutral.

| File | Purpose |
|------|---------|
| [auto.md](auto.md) | Prompt to paste into a Cursor Cloud Agent to add this library as a `.agents/skills` submodule |
| [CLOUD_AGENT_VERIFICATION.md](CLOUD_AGENT_VERIFICATION.md) | Prompts and checks for Cloud Agent setups |
| [setup-project-submodule.sh](setup-project-submodule.sh) | Local script: add the submodule and update `.cursor/environment.json` |
| [verify-pilot.sh](verify-pilot.sh) | Check a pilot project's submodule wiring |

`.cursor/environment.json` stays at the repo root because Cursor only reads it there. `scripts/setup-project-submodule.sh` is a shim that forwards here.

Cursor finds the skills at `~/.agents/skills/` (global clone) or `.agents/skills/` (project submodule). Those paths are unchanged.
