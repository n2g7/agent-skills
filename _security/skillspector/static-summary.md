# SkillSpector static scan summary

- Scanned at: `2026-12-31T07:11:08.963616+00:00`
- Skillspector: `SkillSpector v2.14.0`
- Mode: static (`--no-llm`)
- Skills discovered: **6636**
- Scanned OK: **6636** / failed: **0**
- Workers: **4**
- Duration: **1462.8s**
- High/Critical (by SkillSpector severity): **552**

## Severity counts

- CRITICAL: 267
- HIGH: 285
- MEDIUM: 949
- LOW: 5135

## Ranked skills (highest risk first)

| Score | Severity | Rec | Issues | Skill | Top rules |
|------:|----------|-----|-------:|-------|-----------|
| 100 | CRITICAL | DO_NOT_INSTALL | 55 | `007` | PE3×26, AR3×5, P1×4, P6×3, YR4×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 26 | `2slides-ppt-generator` | TT3×7, PE3×6, E1×5, SC1×3, SC4×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `agent-evals` | RP1×4, P6×3, P1×2, PE3, YR4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `agent-harness` | EA2×4, AE1×3, MP1×3, TM1×2, AST4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 9 | `agent-sandbox` | PE3×4, AS1×2, AR3, PE4, RP1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 36 | `ai-agent-security` | AE1×10, PE3×7, PE2×6, TM2×4, TM1×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 6 | `ai-red-teaming` | AR3, P1, P6, P7, PE3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 29 | `ai-security` | AR3×11, MP3×5, P1×4, P6×3, YR4×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 22 | `apple-container` | PE2×12, AE1×4, PE3×3, RP1×2, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 25 | `attack-chain` | PE2×5, YR4×5, PE3×4, YR1×4, RA2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 6 | `autoskill` | LP1×2, TT3×2, E1, PE2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 17 | `aws-penetration-testing` | SSRF1×8, PE2×2, E5, EA2, PE1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 22 | `azure-app-onboard` | EA2×6, AE1×5, PE3×5, RP1×2, TM1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 34 | `azure-deploy` | PE3×20, EA2×6, AE1×4, E1, RA1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 37 | `azure-kubernetes` | PE3×22, TM4×4, EA2×3, PE2×2, TM1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 67 | `azure-prepare` | PE3×47, TM3×8, RP1×5, E1×2, EA1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `azure-upgrade` | P2×4, EA2×3, AE1×2, AST4×2, PE3×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 17 | `biomni` | PE3×7, AST4×4, MP3×2, EA2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 14 | `bleu` | EA2×5, AE1×3, AS1×2, RP1×2, AR3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 21 | `book-to-skill` | TM3×10, AST4×4, TM1×4, AST3, EA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 4 | `boring-marketing-site-audit` | TT3×2, E1, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 13 | `brenda-database` | PE3×6, AE4×3, AE1×2, LP3, P5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 251 | `browse` | PE3×97, RA2×39, P1×20, TM1×14, E1×13 |
| 100 | CRITICAL | DO_NOT_INSTALL | 36 | `bug-bounty` | SSRF1×7, RP1×6, E1×4, EA2×4, YR4×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `build-mcpb` | RP1×8, AE1×4, EA2, PE3, TM1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 48 | `careful` | TM1×39, TM2×5, EA2, PE2, PE3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 48 | `cinetic` | AE1×16, E1×10, PE3×5, TM1×4, EA2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 7 | `ck` | AE1×2, AS1, EA2, LP3, MP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 13 | `claude-automation-recommender` | PE3×6, EA5×2, RP1×2, AE1, EA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 10 | `claude-code` | EA2×3, EA5×2, RP1×2, AS1, AS2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `claude-code-expert` | AS1×7, EA5×5, PE2, SC2, TM1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 30 | `cloud-penetration-testing` | SSRF1×14, PE3×6, E5×3, PE2×3, TM2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 457 | `cloudflare-deploy` | RP1×238, E1×171, PE3×17, SSRF2×9, EA2×6 |
| 100 | CRITICAL | DO_NOT_INSTALL | 12 | `cloudflare-security-audit` | TM3×4, EA2×2, AE1, P1, PE1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 21 | `cloudflare-zero-trust` | PE2×7, E1×6, TM2×3, PE3×2, RP1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `codex-agents` | AS1×5, EA5×2, RA2×2, TT2×2, AE1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 24 | `coding-agent-rollout` | EA2×6, AS1×3, TM1×3, AST4×2, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 63 | `comfyui-gateway` | PE3×22, RP1×14, E1×10, TM3×8, PE2×4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 30 | `command-development` | AS1×17, TM1×6, AE1×4, P2, RA1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `competitor-analysis` | AE1×5, TM1×3, AS1, LP1, TM2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 27 | `computer-use-agents` | EA2×17, RP1×3, TM1×3, AR1, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 21 | `connect-observability` | EA2×7, AST4×2, PE3×2, AR3, E2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 23 | `container-security-hardening` | RP1×10, TM1×5, PE2×3, PE5×2, AR2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 35 | `continuous-learning-v2` | TT2×9, AS1×6, EA2×6, AST4×3, TM2×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `conversion-tracking` | AR2×5, PE3×4, E1×2, EA2×2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 125 | `declarative-agent-developer` | RP1×102, EA2×6, PE3×5, AE1×4, E1×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 14 | `demo` | TM1×4, AE1×2, PE3×2, PE5×2, TM2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `design-how-build-design-system` | RP1×4, AE1×3, E1×3, AS3×2, AR2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `design-how-make-font` | E1×3, AST4×2, TT2×2, AE1, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 24 | `devops-iac-engineer` | PE3×13, AE1×4, EA2×2, TM1×2, AST4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 14 | `diary` | TT2×3, AST4×2, EA2×2, AST7, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 21 | `docker-development` | TM1×10, PE3×3, PE4×2, LP3, OH3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 27 | `ecl-harness-engineer` | PE3×7, RP1×7, TM1×5, AE1×2, EA2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 14 | `embedded-agents-agent-sdk` | PE3×4, AS2×3, EA2×2, AE1, E4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 23 | `embedded-agents-messages-api` | PE3×9, AS2×5, AE1×4, AS3, E4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 39 | `entra-app-registration` | PE3×24, PE1×7, AE1×4, P6×2, EA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 28 | `environment-setup-guide` | PE2×12, PE3×8, TM3×3, RA2×2, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 55 | `error-resolver` | PE2×15, RP1×14, E1×7, PE3×5, TM1×5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 7 | `ethical-hacking-methodology` | YR4×3, PE3×2, PE2, YR1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 24 | `fact-check-x-unified` | AST4×13, E2×7, LP3, TT1, TT2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `falco` | PE3×6, PE2×5, YR3×2, PE4, PE5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `fine-tuning-axolotl` | OH3×4, EA3×2, MP2×2, MP3×2, TM2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 154 | `fine-tuning-unsloth` | TM2×34, SC2×30, PE2×23, RP1×17, P9×11 |
| 100 | CRITICAL | DO_NOT_INSTALL | 17 | `gemini-agents` | AST4×5, TT2×4, AS1×2, E2×2, EA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `gemini-omni-flash-api` | AST4×7, AS3, LP3, TT3, TT5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `git-worktree-manager` | PE3×4, AST4×2, TT5×2, EA2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 43 | `gpu-server-management` | PE2×31, TM2×5, PE3×4, RP1×2, PE5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 31 | `gstack-upgrade` | RA2×11, TM1×9, TM2×3, AS1×2, EA2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 14 | `helm-chart-builder` | AE1×5, PE3×3, TM4×3, PE2×2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 149 | `heygen-best-practices` | E1×137, AE1×9, RP1, SSRF2, YR1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `hook-development` | AE1×6, PE3×3, TM1×2, E1, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 25 | `hugging-face-model-trainer` | PE2×9, AST4×4, E5×3, TM2×3, PE1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `hunt-file-upload` | SSRF1×6, PE3×4, TM1×3, E1, TM2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 23 | `hunt-k8s` | PE4×6, E1×5, SC2×5, SSRF1×5, PE5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 21 | `hunt-laravel` | PE3×10, SC2×6, AR3×3, E1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `hunt-llm-ai` | SSRF1×3, EA2×2, P6×2, EA4, P1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `hunt-rce` | PE3×9, SC2×3, E1, SSRF1, TM4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 32 | `idea-to-blueprint` | P2×24, AE1×4, LP3, OH3, P6 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `imagegen` | AE1×5, EA2×2, AS1, AST7, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 17 | `infographics` | PE3×11, LP1×2, AST4, E1, TT2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 19 | `infrastructure-lambda-labs` | PE3×5, PE2×4, E1×2, E5×2, SC2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 30 | `interview-mapper` | AR2×10, EA2×9, AE4×3, AST3×2, P7×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 10 | `ios-qa` | RA2×3, LP1×2, MP2×2, E1, EA4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 28 | `it-operations` | E1×7, AE1×4, E5×4, RA2×4, EA2×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 26 | `kali-linux` | PE2×16, RP1×4, TM2×3, YR4×2, TM1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 20 | `latex-posters` | PE3×12, LP1×2, TT2×2, AST4, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `launch-check` | PE3×8, AST4×3, E2, LP3, P2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 41 | `linux-privilege-escalation` | PE2×24, PE3×8, YR1×3, TM2×2, YR4×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 31 | `literature-review` | PE3×12, E1×10, AST4×3, LP1×2, TT2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 23 | `llm-security` | P7×4, AR3×3, P1×3, P2×3, YR4×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 120 | `loki-mode` | EA2×19, SC1×19, RP1×16, RA1×12, TM1×11 |
| 100 | CRITICAL | DO_NOT_INSTALL | 19 | `lore` | AST4×6, P1×3, AR3×2, RA1×2, AR2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 8 | `luma-imagegen` | PE3×4, E1, EA2, LP3, TT3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 25 | `macos-spm-app-packaging` | RA2×17, PE3×4, TM1×2, AE1, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 12 | `make-pdf` | PE2×4, LP1×2, PE3×2, TR2×2, AR2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 10 | `mcp-security-evidence-audit` | P1×2, PE3×2, RP1×2, YR4×2, AS2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `mcp-server-security` | AE1×7, PE3×2, SSRF1×2, TM1×2, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 81 | `media-use` | RP1×29, P9×13, E1×12, PE3×12, TM1×5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 6 | `metasploit` | YR4×3, PE3×2, YR1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 5 | `metasploit-framework` | YR4×2, P1, PE2, YR1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 98 | `microsoft-foundry` | E1×26, EA2×24, AE1×9, SC2×5, PE3×4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `microsoft-foundry/finetuning` | TT3×3, E1×2, TT2×2, AE1, AST1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 18 | `ml-paper-writing` | EA3×6, E1×5, AE1×2, TM2×2, EA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 41 | `network-101` | PE2×32, TM2×4, TM1×2, YR4×2, RA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 8 | `new-relic` | PE2×3, TM4×2, PE4, SC2, TM2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 22 | `notebooklm` | AST4×8, AS3×2, EA2×2, RA2×2, SC9×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `openai-codex-cli` | EA5×5, AS1×2, E2×2, EA2, RP1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 23 | `packer` | PE2×11, PE3×4, TM2×4, TM1×3, RA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 57 | `paper-lookup` | E1×43, SC2×7, LP1×3, PE3×2, AR2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 12 | `paperclip` | PE3×5, E1×2, EA2, SC2, TM1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 1247 | `pentest-tools` | PE3×588, SSRF1×178, E1×145, YR4×59, SC2×36 |
| 100 | CRITICAL | DO_NOT_INSTALL | 1187 | `pentest-tools/src-hunter` | PE3×572, SSRF1×175, E1×138, YR4×41, SC2×36 |
| 100 | CRITICAL | DO_NOT_INSTALL | 29 | `pi-agent` | AE1×7, RA2×3, EA2×2, RP1×2, TM1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 13 | `plan-design-review` | EA2×6, AE1×2, AS1×2, E1, EA5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `plugin-structure` | AE1×4, AS3×2, PE3×2, RA1, RA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 26 | `privilege-escalation-methods` | PE2×18, TM2×3, PE3×2, YR4×2, YR1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 11 | `prompt-injection-defense` | P6×3, P1×2, P7×2, YR4×2, P2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 289 | `rclone-cli` | PE3×94, PE2×65, TM1×25, RA1×19, TM3×17 |
| 100 | CRITICAL | DO_NOT_INSTALL | 80 | `remote-gpu-trainer` | RA2×25, PE3×21, PE2×7, AE1×6, AR2×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 13 | `research-lookup` | E1×9, TT3×2, AST4, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 31 | `reverse-engineer-marketing` | AE1×13, EA2×8, E1×6, P6×2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 51 | `reverse-engineering` | RA1×20, YR1×7, AE1×5, PE3×5, YR4×5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 23 | `scientific-schematics` | PE3×13, AE4×2, LP1×2, TT2×2, AST4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 39 | `scientific-slides` | PE3×23, TT2×4, AST4×3, E1×2, LP1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 32 | `security-arsenal` | PE3×18, SSRF1×9, E1×3, EA2, YR4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 42 | `security-best-practices` | E1×18, PE3×5, TM3×4, EA2×3, TM1×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 13 | `security-compliance` | YR1×3, E1×2, EA2×2, YR4×2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 18 | `security-pen-testing` | SSRF1×12, YR4×2, AE1, EA2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `senior-frontend` | AE1×6, E1×6, PE3×2, LP3, OH1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 15 | `session-reels` | PE3×10, AE1×3, LP3, MP2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 22 | `setup-gbrain` | TM1×9, PE3×4, E1×2, EA2×2, TR2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 81 | `shadcn` | RP1×73, AE1×2, EA2×2, RA1×2, AS1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 8 | `sharp-edges` | P1×2, AR2, EA2, EA4, RA1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 34 | `ship-gate` | PE3×24, AE1×4, EA2×2, EA1, EA4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 33 | `shopify-developer` | AE1×10, PE3×9, RP1×6, SSRF3×5, OH3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 51 | `shopify-development` | PE3×40, SC1×3, AE1×2, SSRF3×2, AST4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 45 | `skill-comply` | AST4×20, PE3×7, EA4×5, E2×3, AST7×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 33 | `skill-developer` | RP1×16, TM3×8, AS1×6, P3, RA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 55 | `skill-security-auditor` | PE3×13, EA1×8, AE1×7, PE2×5, P1×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 10 | `skill-tester` | AST4×4, RA2×2, TM1×2, LP3, PE3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 17 | `skill-validator` | PE3×10, SC2×3, AE1×2, LP3, P9 |
| 100 | CRITICAL | DO_NOT_INSTALL | 10 | `sora` | AE1×4, AST7×2, AS1, EA2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 9 | `spec` | AE1×2, PE3×2, RA2×2, TM3×2, EA5 |
| 100 | CRITICAL | DO_NOT_INSTALL | 9 | `speech` | AST3×2, TT3×2, AS1, AST7, E1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 13 | `supply-chain-attack-recon` | PE3×4, SC2×4, E1×2, RP1, YR1 |
| 100 | CRITICAL | DO_NOT_INSTALL | 5 | `survey-generator` | EA2×2, E1, LP1, TT3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 25 | `sybil-glm53-offload-setup` | RP1×9, PE2×4, E1×3, AST3×2, PE5×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 9 | `task-archive` | AE1×3, TM1×2, EA2, LP3, PE3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 53 | `taste-application` | AST4×25, AST3×9, SC4×6, SC1×5, E5×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 283 | `teams-app-developer` | E1×161, PE3×33, TM3×24, RP1×18, EA2×17 |
| 100 | CRITICAL | DO_NOT_INSTALL | 60 | `telegram` | E1×23, SC1×12, PE3×9, TT3×5, SC4×4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `terraform-azure` | PE2×5, PE3×4, TM2×4, EA2×2, SC2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 26 | `tlc-implement` | AST4×10, AE1×5, EA2×5, RP1×3, AR2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 42 | `tlc-spec-driven` | AST4×14, RP1×8, AST3×6, EA2×5, AE1×3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 12 | `tlc-spec-lean` | AST4×5, AE1×3, E2, EA2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 16 | `troubleshoot-observability` | EA2×8, AR3, AST4, E2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 38 | `turnstile-spin` | E1×22, AE1×8, EA2×4, SC2×3, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 39 | `ui-ux-pro-max` | E1×15, EA2×7, PE3×5, RP1×4, OH1×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 28 | `ui-widget-developer` | PE3×10, RP1×7, AE1×5, OH1×2, RA2×2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 12 | `uspto-database` | E1×8, TT3×3, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 20 | `varlock` | PE3×12, AS3×2, E2×2, SC2×2, RA2 |
| 100 | CRITICAL | DO_NOT_INSTALL | 14 | `verify-observability-fix` | EA2×6, AR3, AST4, E2, LP3 |
| 100 | CRITICAL | DO_NOT_INSTALL | 10 | `vulnerability-scanner` | PE3×3, AR3×2, TM3×2, AST4, EA4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 50 | `whatsapp-cloud-api` | PE3×17, SC1×11, AE1×8, SC4×6, E1×4 |
| 100 | CRITICAL | DO_NOT_INSTALL | 8 | `wordpress-penetration-testing` | E1×2, YR2×2, YR4×2, P1, YR1 |
| 99 | CRITICAL | DO_NOT_INSTALL | 11 | `dockurr-windows` | PE2×4, TM1×2, TM2×2, PE5, TM4 |
| 99 | CRITICAL | DO_NOT_INSTALL | 8 | `fictiv` | AE1×2, E4×2, PE1×2, LP3, P6 |
| 99 | CRITICAL | DO_NOT_INSTALL | 9 | `guardrail-hooks` | AE1×3, AS1×3, AST4, E2, LP3 |
| 99 | CRITICAL | DO_NOT_INSTALL | 11 | `hypogenic` | E1×5, PE3×2, AST10, EA2, LP1 |
| 99 | CRITICAL | DO_NOT_INSTALL | 14 | `protocolsio-integration` | PE3×9, LP1×3, E1, TM1 |
| 98 | CRITICAL | DO_NOT_INSTALL | 8 | `active-directory-attacks` | TM1×2, YR1×2, YR4×2, EA2, PE2 |
| 98 | CRITICAL | DO_NOT_INSTALL | 16 | `agenthub` | AST4×7, AS3×5, TM1×2, LP3, RA1 |
| 98 | CRITICAL | DO_NOT_INSTALL | 8 | `azure-appservice-deploy` | AE1×2, EA2×2, PE3×2, RA2, TM2 |
| 98 | CRITICAL | DO_NOT_INSTALL | 19 | `boring-marketing-creative` | E1×5, EA2×4, PE3×4, RP1×4, LP3 |
| 98 | CRITICAL | DO_NOT_INSTALL | 5 | `feature-tracking` | P1×2, AR3, RA1, YR4 |
| 98 | CRITICAL | DO_NOT_INSTALL | 12 | `rag-qdrant` | RP1×4, E1×2, AE1, EA2, OH1 |
| 97 | CRITICAL | DO_NOT_INSTALL | 8 | `claude-agents` | AST4×2, TT2×2, AS2, E2, EA5 |
| 97 | CRITICAL | DO_NOT_INSTALL | 16 | `mcp-builder` | AE1×6, E1×2, SC1×2, SC4×2, EA1 |
| 97 | CRITICAL | DO_NOT_INSTALL | 9 | `review` | RA2×4, EA5×2, TM2×2, AE1 |
| 97 | CRITICAL | DO_NOT_INSTALL | 4 | `safety-alignment-nemo-guardrails` | P1×2, P5, YR4 |
| 97 | CRITICAL | DO_NOT_INSTALL | 28 | `senior-backend` | E1×19, EA2×4, AE1×2, LP3, RP1 |
| 97 | CRITICAL | DO_NOT_INSTALL | 14 | `shopify-firebase-app` | PE3×8, RP1×3, AE1×2, P2 |
| 97 | CRITICAL | DO_NOT_INSTALL | 23 | `supabase-production` | RP1×15, EA2×4, AS2×2, PE3, TM1 |
| 96 | CRITICAL | DO_NOT_INSTALL | 23 | `azure-compute` | PE3×18, EA2×3, AE1, TM1 |
| 96 | CRITICAL | DO_NOT_INSTALL | 27 | `hunt-xxe` | PE3×21, SSRF1×4, E1, YR4 |
| 96 | CRITICAL | DO_NOT_INSTALL | 21 | `manage-skills` | AS3×11, AS1×5, RA2×3, TM1×2 |
| 96 | CRITICAL | DO_NOT_INSTALL | 26 | `stock-analysis` | AR2×10, AE4×6, EA2×6, AST7, LP3 |
| 95 | CRITICAL | DO_NOT_INSTALL | 16 | `cline-pilot` | EA2×4, RA2×4, TM1×3, AST4×2, RP1×2 |
| 95 | CRITICAL | DO_NOT_INSTALL | 50 | `startup-it-troubleshooting` | PE2×32, TM2×14, E1×2, SC2, TM1 |
| 94 | CRITICAL | DO_NOT_INSTALL | 30 | `ecc-contribution-review` | MP2×11, AS3×9, AST3×6, AST4×2, AR3 |
| 94 | CRITICAL | DO_NOT_INSTALL | 49 | `mac-maintenance` | RA2×28, AST4×14, EA3×2, PE3×2, AST5 |
| 94 | CRITICAL | DO_NOT_INSTALL | 12 | `markdown-mermaid-writing` | RP1×4, PE3×3, AE1×2, P9×2, RA2 |
| 94 | CRITICAL | DO_NOT_INSTALL | 7 | `netdata` | SC2×3, PE5×2, E1, PE4 |
| 94 | CRITICAL | DO_NOT_INSTALL | 14 | `ssh-penetration-testing` | PE3×9, E1, E3, PE2, YR1 |
| 94 | CRITICAL | DO_NOT_INSTALL | 27 | `trtc-ai-realtime-interpreter` | PE3×16, TM1×6, E1×2, RA2×2, AE1 |
| 93 | CRITICAL | DO_NOT_INSTALL | 18 | `3x-ui` | PE2×12, E1×2, TM2×2, PE5, SC2 |
| 93 | CRITICAL | DO_NOT_INSTALL | 7 | `azure-vms` | PE2×2, PE3×2, RA2, SC2, TM2 |
| 93 | CRITICAL | DO_NOT_INSTALL | 38 | `file-path-traversal` | PE3×35, E1, PE2, YR2 |
| 93 | CRITICAL | DO_NOT_INSTALL | 26 | `last30days` | PE3×16, E1×4, RA2×2, EA4, LP3 |
| 93 | CRITICAL | DO_NOT_INSTALL | 15 | `stageshow` | SC1×8, EA3×2, AE1, LP3, MP2 |
| 93 | CRITICAL | DO_NOT_INSTALL | 39 | `tailscale` | PE2×23, PE3×6, TM2×5, E1×4, RA2 |
| 92 | CRITICAL | DO_NOT_INSTALL | 26 | `caddy` | PE2×13, PE3×6, TM2×4, E1×2, RP1 |
| 92 | CRITICAL | DO_NOT_INSTALL | 5 | `design-shotgun` | AE1, AR1, E1, EA5, TM1 |
| 92 | CRITICAL | DO_NOT_INSTALL | 29 | `fastmcp-server` | PE3×14, EA2×10, P6×2, RP1×2, E1 |
| 92 | CRITICAL | DO_NOT_INSTALL | 5 | `mcp-security-check` | YR4×2, AS2, P1, TM1 |
| 92 | CRITICAL | DO_NOT_INSTALL | 14 | `mise` | PE2×7, TM2×4, RA1, TM3, YR1 |
| 92 | CRITICAL | DO_NOT_INSTALL | 16 | `sybil-inference-optimisation` | RA2×5, AST4×4, TT2×3, TT4×2, LP3 |
| 91 | CRITICAL | DO_NOT_INSTALL | 11 | `agents-generator` | RP1×7, AE1×2, AR2, MP3 |
| 91 | CRITICAL | DO_NOT_INSTALL | 7 | `audit-skills` | TM1×3, RA2×2, SC2, YR1 |
| 91 | CRITICAL | DO_NOT_INSTALL | 18 | `independent-review` | AST4×9, E2×5, RA2×2, LP3, PE3 |
| 91 | CRITICAL | DO_NOT_INSTALL | 17 | `vercel-optimize` | AE1×12, EA2×3, LP3, P6 |
| 90 | CRITICAL | DO_NOT_INSTALL | 5 | `flight-deck` | AE1×2, MP3×2, EA5 |
| 90 | CRITICAL | DO_NOT_INSTALL | 7 | `gcp-cloud-run` | TM1×2, AR1, E1, PE2, RA2 |
| 90 | CRITICAL | DO_NOT_INSTALL | 3 | `huggingface-tool-builder` | AE1, LP3, TT3 |
| 90 | CRITICAL | DO_NOT_INSTALL | 7 | `skill-retro` | AE1×2, AS3, AST4, LP3, PE3 |
| 89 | CRITICAL | DO_NOT_INSTALL | 22 | `azure-validate` | PE3×19, AE1×2, RA1 |
| 89 | CRITICAL | DO_NOT_INSTALL | 7 | `bun-development` | PE3×2, SC2×2, TM2×2, RP1 |
| 89 | CRITICAL | DO_NOT_INSTALL | 23 | `postgresql-cli` | P9×17, AE1×2, PE2×2, EA2, OH1 |
| 89 | CRITICAL | DO_NOT_INSTALL | 4 | `safety-alignment-llamaguard` | P5×3, E1 |
| 89 | CRITICAL | DO_NOT_INSTALL | 8 | `super-code` | AE1×4, TM1×3, EA2 |
| 89 | CRITICAL | DO_NOT_INSTALL | 14 | `vibecode-production-qa-validator` | RP1×9, SC2×2, TM2×2, PE3 |
| 89 | CRITICAL | DO_NOT_INSTALL | 6 | `web-scraper` | AE1×2, AR1, EA2, PE1, SC2 |
| 88 | CRITICAL | DO_NOT_INSTALL | 16 | `aks-network-capture` | TM4×8, TM1×6, LP3, RA2 |
| 88 | CRITICAL | DO_NOT_INSTALL | 8 | `aks-troubleshooting` | AE1×4, PE3×2, LP3, TM1 |
| 88 | CRITICAL | DO_NOT_INSTALL | 19 | `denario` | PE3×8, RP1×8, PE2, SC2, TM2 |
| 88 | CRITICAL | DO_NOT_INSTALL | 7 | `devops-deploy` | E1×2, EA2×2, TM1×2, YR1 |
| 88 | CRITICAL | DO_NOT_INSTALL | 8 | `electron-drive-skill` | AE1×3, TM3×2, EA1, LP3, PE3 |
| 88 | CRITICAL | DO_NOT_INSTALL | 9 | `readme` | PE3×3, PE2×2, TM1×2, EA2, RP1 |
| 88 | CRITICAL | DO_NOT_INSTALL | 13 | `skill-installer` | PE3×8, AST4, LP3, RA1, SC1 |
| 88 | CRITICAL | DO_NOT_INSTALL | 6 | `workflow-builder` | AE1×3, EA2, LP3, TM1 |
| 87 | CRITICAL | DO_NOT_INSTALL | 9 | `hig-patterns` | EA2×3, RA2×2, AE1, AR2, EA3 |
| 86 | CRITICAL | DO_NOT_INSTALL | 5 | `alphafold-database` | E5, SC2, TM1, TM2, YR4 |
| 86 | CRITICAL | DO_NOT_INSTALL | 6 | `gateguard` | TM1×3, AE1×2, PE3 |
| 86 | CRITICAL | DO_NOT_INSTALL | 7 | `gitops-workflow` | PE3×3, EA2, PE2, SC2, TM2 |
| 86 | CRITICAL | DO_NOT_INSTALL | 44 | `google-workspace-cli` | PE3×29, AST4×7, RP1×3, PE2×2, RA2×2 |
| 86 | CRITICAL | DO_NOT_INSTALL | 10 | `office-hours` | AE1×4, EA2×4, E1, EA5 |
| 86 | CRITICAL | DO_NOT_INSTALL | 21 | `plan-ceo-review` | EA2×12, EA3×5, AE1×3, EA5 |
| 86 | CRITICAL | DO_NOT_INSTALL | 8 | `tlc-plan` | AST4×3, AE1, E2, EA2, LP3 |
| 85 | CRITICAL | DO_NOT_INSTALL | 7 | `claude-in-chrome-troubleshooting` | AS1×3, TM1×3, RA2 |
| 85 | CRITICAL | DO_NOT_INSTALL | 170 | `cloudflare` | E1×124, RP1×32, PE3×8, EA2×3, EA4 |
| 85 | CRITICAL | DO_NOT_INSTALL | 10 | `diffdock` | RP1×4, AST3, AST7, EA2, SC3 |
| 85 | CRITICAL | DO_NOT_INSTALL | 19 | `expo-data-fetching` | PE3×8, E1×7, AE1×2, RP1×2 |
| 85 | CRITICAL | DO_NOT_INSTALL | 9 | `marketing-loops` | EA2×3, EA4×3, AE1×2, AR2 |
| 85 | CRITICAL | DO_NOT_INSTALL | 60 | `openclaw-local-mac-mini` | PE2×29, RA2×17, PE3×10, TM3×2, E1 |
| 85 | CRITICAL | DO_NOT_INSTALL | 29 | `trtc-ai-service` | PE3×12, RA2×8, E1×4, EA2×4, AE1 |
| 84 | CRITICAL | DO_NOT_INSTALL | 10 | `incident-response` | E5×4, PE3×3, RA2, YR1, YR4 |
| 84 | CRITICAL | DO_NOT_INSTALL | 11 | `mcp-server` | AE1×6, PE3×3, RP1×2 |
| 84 | CRITICAL | DO_NOT_INSTALL | 5 | `plan-devex-review` | AE1×2, EA5, PE3, RP1 |
| 84 | CRITICAL | DO_NOT_INSTALL | 6 | `setup-browser-cookies` | AS1×2, AS3×2, EA5, PE3 |
| 84 | CRITICAL | DO_NOT_INSTALL | 5 | `story-lifecycle` | AE1×2, LP3, P1, YR4 |
| 83 | CRITICAL | DO_NOT_INSTALL | 14 | `cicd-automation-workflow-automate` | PE3×8, RP1×3, AE1×2, EA2 |
| 83 | CRITICAL | DO_NOT_INSTALL | 7 | `conductor-manage` | RA2×3, AE1×2, TM1×2 |
| 83 | CRITICAL | DO_NOT_INSTALL | 7 | `graphrag` | PE3×2, TM1×2, TM3×2, EA5 |
| 83 | CRITICAL | DO_NOT_INSTALL | 5 | `minicut-film-studio` | RA1×3, AS1, TM1 |
| 83 | CRITICAL | DO_NOT_INSTALL | 7 | `okta-attack` | E1×3, SC2×2, YR1, YR4 |
| 82 | CRITICAL | DO_NOT_INSTALL | 8 | `continue-dev` | AS1×3, PE3×2, EA2, RA2, RP1 |
| 82 | CRITICAL | DO_NOT_INSTALL | 7 | `gitlab-ci` | PE2×3, E5, PE4, SC2, TM2 |
| 82 | CRITICAL | DO_NOT_INSTALL | 10 | `hivemind` | AE1×6, AR2, EA3, EA4, LP3 |
| 82 | CRITICAL | DO_NOT_INSTALL | 8 | `hunt-cicd` | PE3×4, E2×2, RP1, SSRF1 |
| 82 | CRITICAL | DO_NOT_INSTALL | 9 | `john-the-ripper` | PE3×5, PE2×2, TM1, YR4 |
| 82 | CRITICAL | DO_NOT_INSTALL | 9 | `make-me-an-expert` | AS3×4, AE1, AR2, AST4, LP3 |
| 81 | CRITICAL | DO_NOT_INSTALL | 11 | `azure-kubernetes/azure-kubernetes-app-deploy` | TM4×4, TM1×2, TM2×2, PE2, PE3 |
| 81 | CRITICAL | DO_NOT_INSTALL | 4 | `codex` | AS1×2, AE1, EA5 |
| 81 | CRITICAL | DO_NOT_INSTALL | 12 | `consul` | PE2×4, PE3×4, TM2×3, E1 |
| 81 | CRITICAL | DO_NOT_INSTALL | 5 | `distributed-debugging-debug-trace` | AE1×2, AR3, P1, TM3 |
| 81 | CRITICAL | DO_NOT_INSTALL | 25 | `hunt-lfi` | PE3×24, YR2 |
| 81 | CRITICAL | DO_NOT_INSTALL | 12 | `platform-engineering` | AE1×8, PE3×2, E1, RP1 |
| 80 | HIGH | DO_NOT_INSTALL | 5 | `benchmark-models` | AS1×2, PE3×2, EA5 |
| 80 | HIGH | DO_NOT_INSTALL | 5 | `dask` | AE1×2, PE3×2, MP3 |
| 80 | HIGH | DO_NOT_INSTALL | 7 | `hunt-nextjs` | PE3×3, E1×2, SC2, SSRF1 |
| 80 | HIGH | DO_NOT_INSTALL | 5 | `skill-audit` | P1×2, PE3×2, YR4 |
| 79 | HIGH | DO_NOT_INSTALL | 85 | `e2e` | RP1×80, AE1×3, PE3×2 |
| 79 | HIGH | DO_NOT_INSTALL | 106 | `eas-simulator` | RP1×101, AS2×2, PE3×2, RA2 |
| 79 | HIGH | DO_NOT_INSTALL | 14 | `mobile-design` | PE3×10, LP3, MP2, MP3, RA2 |
| 79 | HIGH | DO_NOT_INSTALL | 14 | `ssh` | PE2×6, PE3×6, TM2×2 |
| 78 | HIGH | DO_NOT_INSTALL | 9 | `android-dev` | PE3×5, AE1×2, RP1×2 |
| 78 | HIGH | DO_NOT_INSTALL | 13 | `boring-marketing-start-here` | PE3×9, EA2×2, AE1, LP3 |
| 78 | HIGH | DO_NOT_INSTALL | 8 | `design-consultation` | E1×3, EA2×2, AE1, EA5, OH3 |
| 78 | HIGH | DO_NOT_INSTALL | 7 | `design-qa` | AE1×2, AR2×2, RP1×2, LP3 |
| 78 | HIGH | DO_NOT_INSTALL | 36 | `firmware-pentest` | PE2×29, TM2×4, YR4×3 |
| 78 | HIGH | DO_NOT_INSTALL | 4 | `prompt-engineering-outlines` | AE1×2, MP3, P6 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-audiobook-narration` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-headshot-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-image-generation-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-image-realism` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-logo-maker` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-multilingual-dubbing` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-photo-restyler` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-podcast-voiceover` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ai-storyboard-generator` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `beatra` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 6 | `cellprofiler` | AR2×2, RA1×2, AST4, LP3 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `ecommerce-listing-image-set` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 12 | `hunt-springboot` | SC2×8, E1×2, YR2×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `music-generation-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 12 | `onboard` | PE3×7, AE1×5 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `paper-research` | E1×5, AE1×2, LP3, PE3 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `poster-design-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `product-photo-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `suno-lyrics-to-song` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 5 | `systematic-debugging` | PE3×2, AE1, E4, EA4 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `talking-avatar-video` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `viral-video-teardown-remake` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `voice-cloning-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `voiceover-narration-studio` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `wechat-cover-maker` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `zhongcao-cover-maker` | PE3×4, RA1×3, E1×2 |
| 77 | HIGH | DO_NOT_INSTALL | 9 | `zhongcao-note-copywriter` | PE3×4, RA1×3, E1×2 |
| 76 | HIGH | DO_NOT_INSTALL | 5 | `agent-evaluation` | P1×2, AE4, P6, YR4 |
| 76 | HIGH | DO_NOT_INSTALL | 26 | `dokku` | PE2×20, PE3×4, TM2×2 |
| 76 | HIGH | DO_NOT_INSTALL | 8 | `generate-image` | PE3×5, LP1×2, E1 |
| 76 | HIGH | DO_NOT_INSTALL | 25 | `letsencrypt` | PE2×21, PE3, PE4, RA2, TM2 |
| 76 | HIGH | DO_NOT_INSTALL | 6 | `perl-security` | TM1×4, TM2, YR1 |
| 76 | HIGH | DO_NOT_INSTALL | 8 | `security-and-hardening` | PE3×5, EA1, SSRF1, YR4 |
| 76 | HIGH | DO_NOT_INSTALL | 18 | `taste-distillation` | AST4×7, SC1×4, SC4×3, AR2, AST3 |
| 75 | HIGH | DO_NOT_INSTALL | 10 | `hig-technologies` | EA2×6, P6×3, AE1 |
| 75 | HIGH | DO_NOT_INSTALL | 8 | `inference-serving-sglang` | RP1×3, E1×2, P6, SC10, SSRF2 |
| 75 | HIGH | DO_NOT_INSTALL | 5 | `liepin-jobs` | AS1×2, AS2×2, EA2 |
| 75 | HIGH | DO_NOT_INSTALL | 12 | `nomad` | PE2×5, PE3×4, TM2×3 |
| 75 | HIGH | DO_NOT_INSTALL | 16 | `open-webui` | E1×8, RP1×4, PE3×2, PE5, TM3 |
| 75 | HIGH | DO_NOT_INSTALL | 14 | `second-deposit-igaming` | AE4×6, RA2×2, TT2×2, AST7, E1 |
| 74 | HIGH | DO_NOT_INSTALL | 9 | `angular-developer` | RP1×3, AE1×2, EA2×2, P4, RA2 |
| 74 | HIGH | DO_NOT_INSTALL | 5 | `api-design-reviewer` | AE1×2, TM1×2, LP3 |
| 74 | HIGH | DO_NOT_INSTALL | 6 | `azure-diagnostics` | EA2, LP3, PE2, PE3, TM2 |
| 74 | HIGH | DO_NOT_INSTALL | 11 | `cloud-iam-deep` | SSRF1×9, PE3, YR4 |
| 74 | HIGH | DO_NOT_INSTALL | 3 | `prompt-engineer-toolkit` | AST4, LP3, TT5 |
| 73 | HIGH | DO_NOT_INSTALL | 5 | `agent-instructions` | AE1×2, EA2, LP3, MP3 |
| 73 | HIGH | DO_NOT_INSTALL | 41 | `crowdsec` | PE2×30, PE3×6, TM2×5 |
| 73 | HIGH | DO_NOT_INSTALL | 7 | `evaluation-nemo-evaluator` | PE2×3, PE3×2, E1, P1 |
| 73 | HIGH | DO_NOT_INSTALL | 3 | `post-quantum-cryptography-check` | E1, LP3, TT3 |
| 73 | HIGH | DO_NOT_INSTALL | 5 | `timesfm-forecasting` | AST4×2, EA4, LP1, TM1 |
| 72 | HIGH | DO_NOT_INSTALL | 10 | `aws-cli` | E5×5, PE2×2, E1, PE3, RA1 |
| 72 | HIGH | DO_NOT_INSTALL | 7 | `bifrost` | AS1×2, E1×2, PE3×2, TM3 |
| 72 | HIGH | DO_NOT_INSTALL | 10 | `dnanexus-integration` | AE1×3, AST7×3, E1, EA2, EA3 |
| 72 | HIGH | DO_NOT_INSTALL | 28 | `expo-brownfield` | RP1×21, TM1×3, PE2×2, RA2×2 |
| 72 | HIGH | DO_NOT_INSTALL | 4 | `hyperframes-cli` | AE1, EA2, PE3, TM1 |
| 72 | HIGH | DO_NOT_INSTALL | 8 | `marketing-plan` | AE4×4, AR1, AS3, EA2, RA1 |
| 72 | HIGH | DO_NOT_INSTALL | 6 | `tilda` | E1×4, YR1, YR4 |
| 71 | HIGH | DO_NOT_INSTALL | 5 | `datalad` | TM1×3, AR2, PE3 |
| 71 | HIGH | DO_NOT_INSTALL | 22 | `ui-diff` | SC1×10, RP1×5, PE3×4, AE4, EA2 |
| 70 | HIGH | DO_NOT_INSTALL | 4 | `arm-templates` | PE2, PE3, SC2, TM2 |
| 70 | HIGH | DO_NOT_INSTALL | 11 | `autoresearch-agent` | AST4×6, TM1×3, EA4, LP3 |
| 70 | HIGH | DO_NOT_INSTALL | 11 | `beatra-ai-video-studio` | RA1×8, PE3×3 |
| 70 | HIGH | DO_NOT_INSTALL | 6 | `hf-cli` | PE3×4, SC2, TM1 |
| 70 | HIGH | DO_NOT_INSTALL | 24 | `k6-load-testing` | E1×12, PE3×6, PE2×5, TM2 |
| 70 | HIGH | DO_NOT_INSTALL | 3 | `pentest-commands` | YR4×2, YR1 |
| 70 | HIGH | DO_NOT_INSTALL | 23 | `playwright-skill` | RP1×13, AE1×6, EA3, LP3, SC1 |
| 70 | HIGH | DO_NOT_INSTALL | 5 | `readme-polish` | AE1×3, LP3, YR4 |
| 70 | HIGH | DO_NOT_INSTALL | 26 | `senior-qa` | RP1×20, AE1×3, E1×2, LP3 |
| 70 | HIGH | DO_NOT_INSTALL | 5 | `wp-acf-to-blocks` | AE1×3, P2×2 |
| 69 | HIGH | DO_NOT_INSTALL | 5 | `boring-marketing-meta-ads` | AE1×2, EA2, LP3, PE3 |
| 69 | HIGH | DO_NOT_INSTALL | 19 | `drawio-diagrams` | AST4×6, TT2×6, AST7×5, AR2, LP3 |
| 69 | HIGH | DO_NOT_INSTALL | 28 | `hunt-ssrf` | SSRF1×25, PE3×2, E1 |
| 69 | HIGH | DO_NOT_INSTALL | 11 | `lab-hardware-cad` | AE1×7, AST3×2, AE4, AST7 |
| 69 | HIGH | DO_NOT_INSTALL | 32 | `mdm-device-management` | RA2×14, PE2×12, AE1×6 |
| 69 | HIGH | DO_NOT_INSTALL | 12 | `render-deploy` | EA2×8, AE1, AS2, RP1, SC2 |
| 69 | HIGH | DO_NOT_INSTALL | 4 | `senior-prompt-engineer` | AE1, AE4, EA5, LP3 |
| 68 | HIGH | DO_NOT_INSTALL | 4 | `ai-product` | EA2, P1, P6, YR4 |
| 68 | HIGH | DO_NOT_INSTALL | 5 | `auth-implementation-patterns` | PE3×3, AE1×2 |
| 68 | HIGH | DO_NOT_INSTALL | 25 | `azure-kubernetes/azure-kubernetes-automatic-readiness` | PE3×21, EA2×2, PE2, PE4 |
| 68 | HIGH | DO_NOT_INSTALL | 27 | `backup-recovery` | PE3×24, TM1×2, RA2 |
| 68 | HIGH | DO_NOT_INSTALL | 5 | `chatgpt-plugin` | AS2, EA1, LP3, PE3, RP1 |
| 68 | HIGH | DO_NOT_INSTALL | 5 | `comfyui` | E1×2, SC2×2, SC10 |
| 68 | HIGH | DO_NOT_INSTALL | 9 | `design-how-make-logo` | E1×4, AE1, AST4, LP3, RP1 |
| 68 | HIGH | DO_NOT_INSTALL | 9 | `epic-design` | AE1×7, LP3, P2 |
| 68 | HIGH | DO_NOT_INSTALL | 6 | `gemini-cli` | RP1×3, AS1×2, EA5 |
| 68 | HIGH | DO_NOT_INSTALL | 5 | `go-rod-master` | AE1×3, LP3, PE3 |
| 68 | HIGH | DO_NOT_INSTALL | 5 | `movie-coupon` | PE3×2, AE1, EA3, LP3 |
| 68 | HIGH | DO_NOT_INSTALL | 5 | `neon-functions` | AE1×3, PE3, RP1 |
| 68 | HIGH | DO_NOT_INSTALL | 14 | `react-dev` | AE1×12, E1, MP3 |
| 68 | HIGH | DO_NOT_INSTALL | 17 | `remotion-video-creation` | RP1×12, AE1×3, E1, EA4 |
| 67 | HIGH | DO_NOT_INSTALL | 21 | `dependency-auditor` | SC4×20, LP3 |
| 67 | HIGH | DO_NOT_INSTALL | 40 | `ebpf-observability` | PE2×36, PE3×2, E1, SSRF1 |
| 67 | HIGH | DO_NOT_INSTALL | 12 | `env-secrets-manager` | PE3×8, TM1×2, E1, LP3 |
| 67 | HIGH | DO_NOT_INSTALL | 24 | `hugging-face-jobs` | E5×11, E1×4, PE1×4, EA2×2, EA1 |
| 67 | HIGH | DO_NOT_INSTALL | 19 | `mcp-integration` | E1×13, EA1×2, PE3×2, P1, RP1 |
| 67 | HIGH | DO_NOT_INSTALL | 9 | `ollama-stack` | PE2×4, SC2×2, E1, RA2, TM1 |
| 67 | HIGH | DO_NOT_INSTALL | 9 | `pw` | RP1×6, AE1×2, PE3 |
| 66 | HIGH | DO_NOT_INSTALL | 6 | `goose` | PE3×2, RP1×2, EA2, EA5 |
| 66 | HIGH | DO_NOT_INSTALL | 6 | `improve-animations` | P2×4, P1, YR4 |
| 66 | HIGH | DO_NOT_INSTALL | 6 | `landing-report` | TM1×4, EA5, TR2 |
| 66 | HIGH | DO_NOT_INSTALL | 6 | `memory-engineering` | AE1×2, E1×2, LP3, MP2 |
| 66 | HIGH | DO_NOT_INSTALL | 47 | `monte-carlo-push-ingestion` | AST7×29, E1×13, PE3×2, LP3, SC2 |
| 66 | HIGH | DO_NOT_INSTALL | 5 | `port` | AE1×4, EA5 |
| 66 | HIGH | DO_NOT_INSTALL | 6 | `secrets-vault-manager` | PE3×4, AE1, LP3 |
| 66 | HIGH | DO_NOT_INSTALL | 10 | `senior-data-engineer` | AST6×3, E1×3, E5×2, AE1, LP3 |
| 65 | HIGH | DO_NOT_INSTALL | 2 | `boring-marketing-find-local-clients` | LP3, TT3 |
| 65 | HIGH | DO_NOT_INSTALL | 12 | `claude-api` | E1×6, E4×3, EA2×2, MP2 |
| 65 | HIGH | DO_NOT_INSTALL | 10 | `data-feeds` | AE1×6, E1×3, LP3 |
| 65 | HIGH | DO_NOT_INSTALL | 3 | `fable-safe-prompt` | AR3, P1, YR4 |
| 65 | HIGH | DO_NOT_INSTALL | 3 | `gcp-firestore` | P1, RA1, YR4 |
| 65 | HIGH | DO_NOT_INSTALL | 11 | `google-analytics` | PE3×4, SC1×3, SC4×2, AE1, LP3 |
| 65 | HIGH | DO_NOT_INSTALL | 12 | `label-studio` | PE3×8, E1×3, SC2 |
| 65 | HIGH | DO_NOT_INSTALL | 13 | `movekit` | RP1×8, AE1×2, E1×2, EA2 |
| 65 | HIGH | DO_NOT_INSTALL | 6 | `performance-profiler` | AE1×2, E1, EA4, LP3, RP1 |
| 65 | HIGH | DO_NOT_INSTALL | 27 | `perplexity-search` | PE3×23, RA2×2, LP3, YR1 |
| 65 | HIGH | DO_NOT_INSTALL | 8 | `post-training-openrlhf` | PE5×3, RP1×3, AE4, PE2 |
| 65 | HIGH | DO_NOT_INSTALL | 9 | `skill-creator` | AS3×3, E3×3, LP3, RA1, RA2 |
| 65 | HIGH | DO_NOT_INSTALL | 5 | `videodb` | LP1×2, PE3×2, RA2 |
| 64 | HIGH | DO_NOT_INSTALL | 9 | `anything-llm` | PE3×6, PE5×2, E1 |
| 64 | HIGH | DO_NOT_INSTALL | 8 | `claude-security` | EA2×3, P4×2, AS1, EA3, PE3 |
| 64 | HIGH | DO_NOT_INSTALL | 5 | `gemlatch-delegate` | AS1×3, AR3, RA2 |
| 64 | HIGH | DO_NOT_INSTALL | 8 | `linux-hardening` | PE3×4, PE2×2, TM3, YR4 |
| 64 | HIGH | DO_NOT_INSTALL | 7 | `mac-storage-cleaner` | TM1×3, RA2×2, LP3, RP1 |
| 64 | HIGH | DO_NOT_INSTALL | 7 | `pr-review-expert` | TM1×3, E1×2, PE3×2 |
| 64 | HIGH | DO_NOT_INSTALL | 4 | `rex-claude` | AS1×2, AE1, RA2 |
| 64 | HIGH | DO_NOT_INSTALL | 20 | `scanning-tools` | PE2×15, RP1×2, YR4×2, TM1 |
| 64 | HIGH | DO_NOT_INSTALL | 18 | `typescript-expert` | RP1×14, TM1×2, AST4, LP3 |
| 63 | HIGH | DO_NOT_INSTALL | 4 | `attribution` | AE1×3, PE3 |
| 63 | HIGH | DO_NOT_INSTALL | 8 | `devcontainers-nix` | TM1×4, RP1×2, SC2, TM2 |
| 63 | HIGH | DO_NOT_INSTALL | 7 | `sendblue/textme` | RA2×3, MP3, PE2, PE3, RP1 |
| 63 | HIGH | DO_NOT_INSTALL | 9 | `the-judge` | P9×3, TM3×3, AR2, AST4, LP3 |
| 63 | HIGH | DO_NOT_INSTALL | 7 | `ui-design` | AE1×3, RP1×3, EA2 |
| 63 | HIGH | DO_NOT_INSTALL | 5 | `ui-design-system` | AE1×4, YR4 |
| 62 | HIGH | DO_NOT_INSTALL | 9 | `agents-autogpt` | PE3×5, PE2×2, SSRF2, TM2 |
| 62 | HIGH | DO_NOT_INSTALL | 10 | `bifrost-gateway` | RP1×5, AS1×2, E1×2, TM3 |
| 62 | HIGH | DO_NOT_INSTALL | 81 | `bright-data-best-practices` | E1×74, AE1×6, EA2 |
| 62 | HIGH | DO_NOT_INSTALL | 5 | `ci-audit` | TM1×4, EA5 |
| 62 | HIGH | DO_NOT_INSTALL | 4 | `git-guardrails-claude-code` | AS1×2, TM1×2 |
| 62 | HIGH | DO_NOT_INSTALL | 7 | `home-assistant` | PE3×4, TM4×2, E1 |
| 62 | HIGH | DO_NOT_INSTALL | 10 | `ito-baskets` | AE1×7, EA2, EA3, LP3 |
| 62 | HIGH | DO_NOT_INSTALL | 10 | `linux-shell-scripting` | PE2×4, RA2×4, PE3, TM1 |
| 61 | HIGH | DO_NOT_INSTALL | 12 | `audio-transcriber` | AST4×6, PE2×2, AS3, EA2, LP3 |
| 61 | HIGH | DO_NOT_INSTALL | 3 | `git-pr-review` | P1, P6, YR4 |
| 61 | HIGH | DO_NOT_INSTALL | 5 | `hookify-rules` | TM1×3, PE3×2 |
| 61 | HIGH | DO_NOT_INSTALL | 17 | `identity-access-management` | E1×14, TM1×2, SC2 |
| 61 | HIGH | DO_NOT_INSTALL | 5 | `n8n-agents` | EA2×2, P6×2, AR1 |
| 61 | HIGH | DO_NOT_INSTALL | 11 | `nhost` | RP1×8, PE3×2, SC2 |
| 61 | HIGH | DO_NOT_INSTALL | 10 | `pptx` | AST4×5, PE2×2, AE1, AST7, LP3 |
| 61 | HIGH | DO_NOT_INSTALL | 9 | `rsync` | PE2×4, PE3×4, TM1 |
| 61 | HIGH | DO_NOT_INSTALL | 4 | `service-mesh` | SC2×2, TM1×2 |
| 61 | HIGH | DO_NOT_INSTALL | 10 | `social-engineer-toolkit` | PE2×7, YR4×2, TM2 |
| 60 | HIGH | DO_NOT_INSTALL | 14 | `3d-science-shorts` | AST4×10, LP3, OH3, SSRF2, TM1 |
| 60 | HIGH | DO_NOT_INSTALL | 5 | `api-security` | PE3×3, SSRF1×2 |
| 60 | HIGH | DO_NOT_INSTALL | 5 | `assess-observability-health` | PE3×2, EA2, LP3, P3 |
| 60 | HIGH | DO_NOT_INSTALL | 9 | `azure-ai` | PE3×5, E1×2, LP3, RA2 |
| 60 | HIGH | DO_NOT_INSTALL | 6 | `harness-eval` | AE1×2, EA3×2, AS3, LP3 |
| 60 | HIGH | DO_NOT_INSTALL | 5 | `hunt-cloud-misconfig` | SSRF1×2, E1, E5, PE3 |
| 60 | HIGH | DO_NOT_INSTALL | 8 | `hunt-source-leak` | PE3×6, SC2×2 |
| 60 | HIGH | DO_NOT_INSTALL | 4 | `lovable-cleanup` | PE3×2, P2, YR4 |
| 60 | HIGH | DO_NOT_INSTALL | 5 | `markitdown` | E1, EA2, LP3, P1, YR4 |
| 60 | HIGH | DO_NOT_INSTALL | 11 | `product-design-harness` | EA3×6, P6×2, EA2, LP3, MP1 |
| 60 | HIGH | DO_NOT_INSTALL | 4 | `pufferlib` | MP3×2, EA2, OH1 |
| 60 | HIGH | DO_NOT_INSTALL | 7 | `understand-dashboard` | PE3×4, E1, RA2, TM2 |
| 60 | HIGH | DO_NOT_INSTALL | 5 | `wellally-tech` | PE3×3, E1, P3 |
| 60 | HIGH | DO_NOT_INSTALL | 13 | `writing-skills` | RA1×8, AS3×3, RA2×2 |
| 59 | HIGH | DO_NOT_INSTALL | 5 | `activepieces` | P3×2, RP1×2, PE3 |
| 59 | HIGH | DO_NOT_INSTALL | 3 | `bioservices` | LP1×2, E4 |
| 59 | HIGH | DO_NOT_INSTALL | 18 | `cloudflare-email-service` | E1×9, RP1×7, AE1×2 |
| 59 | HIGH | DO_NOT_INSTALL | 5 | `gan-style-harness` | EA5×4, MP3 |
| 59 | HIGH | DO_NOT_INSTALL | 4 | `gepetto` | EA5×2, E4, RP1 |
| 59 | HIGH | DO_NOT_INSTALL | 64 | `m365-agent-evaluator` | RP1×61, P6×2, PE3 |
| 59 | HIGH | DO_NOT_INSTALL | 15 | `trtc-ai-oral-coach` | PE3×5, E1×4, RA2×4, EA2×2 |
| 59 | HIGH | DO_NOT_INSTALL | 5 | `writing-rules` | TM1×3, PE3×2 |
| 58 | HIGH | DO_NOT_INSTALL | 7 | `a11y-audit` | AE1×5, EA2, LP3 |
| 58 | HIGH | DO_NOT_INSTALL | 4 | `ads` | MP3×3, AR2 |
| 58 | HIGH | DO_NOT_INSTALL | 9 | `azure-cloud-migrate` | RP1×4, P4×2, PE3×2, EA2 |
| 58 | HIGH | DO_NOT_INSTALL | 13 | `cf-crawl` | E1×8, PE3×4, SC2 |
| 58 | HIGH | DO_NOT_INSTALL | 6 | `outreachgenie-list-audit` | AST4×3, E1, LP3, OH1 |
| 58 | HIGH | DO_NOT_INSTALL | 5 | `redis-cli` | PE2×2, AE1, PE3, RP1 |
| 58 | HIGH | DO_NOT_INSTALL | 6 | `slideshow` | RP1×4, AE1, P6 |
| 58 | HIGH | DO_NOT_INSTALL | 9 | `tastegate` | EA3×5, AE1×2, EA2, LP3 |
| 57 | HIGH | DO_NOT_INSTALL | 20 | `3proxy` | PE2×17, PE3×2, TM2 |
| 57 | HIGH | DO_NOT_INSTALL | 8 | `azure-app-onboard-prereq` | RP1×5, EA2, LP3, P6 |
| 57 | HIGH | DO_NOT_INSTALL | 3 | `carrier-relationship-management` | AE1×2, AR2 |
| 57 | HIGH | DO_NOT_INSTALL | 11 | `claimable-postgres` | RP1×4, EA2×3, PE3×3, E1 |
| 57 | HIGH | DO_NOT_INSTALL | 4 | `claude-ready` | AS2×2, EA2, PE3 |
| 57 | HIGH | DO_NOT_INSTALL | 7 | `codebase-aware-ui-prompts` | RP1×4, AE1×2, EA2 |
| 57 | HIGH | DO_NOT_INSTALL | 4 | `dotnet-reverse` | YR4×2, AS2, PE2 |
| 57 | HIGH | DO_NOT_INSTALL | 4 | `extract-taste` | AE1, AS3, LP3, P2 |
| 57 | HIGH | DO_NOT_INSTALL | 28 | `ios-redteam-pipeline` | RA2×18, PE3×6, SC2×2, E1, P4 |
| 57 | HIGH | DO_NOT_INSTALL | 6 | `lightweight-charts-react-components` | AE1×3, AS3×3 |
| 57 | HIGH | DO_NOT_INSTALL | 31 | `remotion-to-hyperframes` | RP1×13, SC1×9, SC4×6, AE1, E1 |
| 57 | HIGH | DO_NOT_INSTALL | 3 | `security-compliance-compliance-check` | AE1×2, YR4 |
| 57 | HIGH | DO_NOT_INSTALL | 10 | `spec-driven-workflow` | PE3×6, EA2×2, LP3, TT2 |
| 56 | HIGH | DO_NOT_INSTALL | 7 | `design-mirror` | E1×4, TM1×2, LP3 |
| 56 | HIGH | DO_NOT_INSTALL | 11 | `entra-agent-id` | E1×8, AE1×3 |
| 56 | HIGH | DO_NOT_INSTALL | 26 | `foundry-iq` | EA2×22, AR2×3, LP3 |
| 56 | HIGH | DO_NOT_INSTALL | 4 | `frontend-seo` | OH1×2, AE1, RP1 |
| 56 | HIGH | DO_NOT_INSTALL | 4 | `llm-app-security` | E1, MP3, P1, P7 |
| 56 | HIGH | DO_NOT_INSTALL | 12 | `m5-onboard` | PE2×9, EA2, TM1, TM2 |
| 56 | HIGH | DO_NOT_INSTALL | 33 | `mac-mini-llm-lab` | PE2×18, RA2×13, RP1, SC2 |
| 56 | HIGH | DO_NOT_INSTALL | 8 | `modal` | PE3×4, E1, EA1, EA4, RA2 |
| 56 | HIGH | DO_NOT_INSTALL | 8 | `node` | PE3×7, SC2 |
| 56 | HIGH | DO_NOT_INSTALL | 11 | `observability-phoenix` | E1×5, SSRF2×3, RP1×2, TM1 |
| 56 | HIGH | DO_NOT_INSTALL | 3 | `pysam` | AE1, EA2, LP1 |
| 56 | HIGH | DO_NOT_INSTALL | 4 | `vpn-setup` | PE2, RA2, SC2, TM1 |
| 55 | HIGH | DO_NOT_INSTALL | 14 | `evaluation-bigcode-evaluation-harness` | RP1×10, P6×2, PE2×2 |
| 55 | HIGH | DO_NOT_INSTALL | 3 | `hig-inputs` | AE1, EA2, P1 |
| 55 | HIGH | DO_NOT_INSTALL | 5 | `human-gate` | AST3×2, AE1, AST4, LP3 |
| 55 | HIGH | DO_NOT_INSTALL | 27 | `imaging-data-commons` | E1×21, E5×3, AR2, EA4, LP3 |
| 55 | HIGH | DO_NOT_INSTALL | 8 | `inventory-demand-planning` | AE4×4, AR2×2, EA2, EA3 |
| 55 | HIGH | DO_NOT_INSTALL | 9 | `linux-administration` | PE3×4, RA2×3, PE2×2 |
| 55 | HIGH | DO_NOT_INSTALL | 3 | `n8n-error-handling` | AE1×2, PE3 |
| 55 | HIGH | DO_NOT_INSTALL | 3 | `oceandive` | TM1×2, AS1 |
| 55 | HIGH | DO_NOT_INSTALL | 6 | `paperless-ngx` | E1×3, PE3×2, SC2 |
| 55 | HIGH | DO_NOT_INSTALL | 7 | `retool` | E1×3, PE3×2, PE2, RP1 |
| 55 | HIGH | DO_NOT_INSTALL | 20 | `trtc-voice-ai-starter` | PE3×15, EA2×2, RA2×2, TM3 |
| 55 | HIGH | DO_NOT_INSTALL | 7 | `web2-recon` | RA2×3, E1×2, PE3, YR1 |
| 55 | HIGH | DO_NOT_INSTALL | 9 | `windmill` | PE3×3, RP1×3, E1×2, EA1 |
| 54 | HIGH | DO_NOT_INSTALL | 3 | `autoplan` | AE1, EA5, TR2 |
| 54 | HIGH | DO_NOT_INSTALL | 4 | `azure-sql` | E1, PE2, SC2, TM2 |
| 54 | HIGH | DO_NOT_INSTALL | 4 | `bash-defensive-patterns` | EA2, RA2, TM1, TM2 |
| 54 | HIGH | DO_NOT_INSTALL | 5 | `codebase-cleanup-deps-audit` | AE1×2, E1×2, RP1 |
| 54 | HIGH | DO_NOT_INSTALL | 3 | `digital-twin` | AS1×2, EA5 |
| 54 | HIGH | DO_NOT_INSTALL | 6 | `docker-compose` | PE3×4, PE4, TM3 |
| 54 | HIGH | DO_NOT_INSTALL | 23 | `gemini` | EA5×18, EA2×5 |
| 54 | HIGH | DO_NOT_INSTALL | 13 | `homelab-pihole-dns` | PE2×10, PE3, RA2, TM2 |
| 54 | HIGH | DO_NOT_INSTALL | 4 | `hunt-auth-bypass` | PE3×2, AE3, E1 |
| 54 | HIGH | DO_NOT_INSTALL | 3 | `open-gstack-browser` | TM1×2, EA5 |
| 54 | HIGH | DO_NOT_INSTALL | 10 | `podman` | PE2×5, RA2×3, TM2×2 |
| 54 | HIGH | DO_NOT_INSTALL | 22 | `research-dataset-discovery` | AS3×13, E1×6, PE3×3 |
| 54 | HIGH | DO_NOT_INSTALL | 10 | `stability-ai` | PE3×5, E1×2, LP3, SC1, SC4 |
| 53 | HIGH | DO_NOT_INSTALL | 3 | `a7s-analytics` | AS2×2, YR4 |
| 53 | HIGH | DO_NOT_INSTALL | 7 | `apify-integration-development` | E1×4, AE1×2, OH3 |
| 53 | HIGH | DO_NOT_INSTALL | 16 | `cloudflare-r2` | RP1×9, E1×3, E5×3, TM1 |
| 53 | HIGH | DO_NOT_INSTALL | 9 | `dokploy` | E1×3, PE2×3, PE3×2, EA2 |
| 53 | HIGH | DO_NOT_INSTALL | 20 | `homelab-wireguard-vpn` | PE2×16, TM2×3, RA2 |
| 53 | HIGH | DO_NOT_INSTALL | 45 | `iptables` | PE2×40, TM2×4, RA2 |
| 53 | HIGH | DO_NOT_INSTALL | 5 | `kestra` | PE4×2, E1, EA2, RP1 |
| 53 | HIGH | DO_NOT_INSTALL | 4 | `md-slides` | P2×2, LP3, YR4 |
| 53 | HIGH | DO_NOT_INSTALL | 4 | `modernize` | TM1×3, EA5 |
| 53 | HIGH | DO_NOT_INSTALL | 6 | `primer-design` | AST7×2, AE1, AE4, AST4, LP3 |
| 53 | HIGH | DO_NOT_INSTALL | 7 | `prospecting` | EA2×5, AR2, AS2 |
| 53 | HIGH | DO_NOT_INSTALL | 4 | `skill-scanner` | E1, EA2, P3, PE3 |
| 53 | HIGH | DO_NOT_INSTALL | 28 | `supply-chain-guard` | PE3×21, RA2×6, LP3 |
| 53 | HIGH | DO_NOT_INSTALL | 7 | `turborepo-caching` | RP1×4, PE3×2, TM2 |
| 53 | HIGH | DO_NOT_INSTALL | 5 | `ultrafast` | AS1×2, RP1×2, OH3 |
| 52 | HIGH | DO_NOT_INSTALL | 4 | `aider` | PE3×2, RP1, SC2 |
| 52 | HIGH | DO_NOT_INSTALL | 4 | `claude-delegate` | EA2×2, EA5, PE3 |
| 52 | HIGH | DO_NOT_INSTALL | 13 | `commit-craft` | PE3×9, AST4×3, LP3 |
| 52 | HIGH | DO_NOT_INSTALL | 16 | `doppler` | PE3×13, EA1, PE2, RP1 |
| 52 | HIGH | DO_NOT_INSTALL | 6 | `gitnexus` | RP1×4, EA5, TM1 |
| 52 | HIGH | DO_NOT_INSTALL | 12 | `hf-cloud-serving-image-selection` | AST4×5, TT2×4, E1, LP3, RP1 |
| 52 | HIGH | DO_NOT_INSTALL | 5 | `multimodal-stable-diffusion` | TM1×2, P7, RA1, YR4 |
| 52 | HIGH | DO_NOT_INSTALL | 3 | `runaway-stopper` | EA5, LP1, OH3 |
| 52 | HIGH | DO_NOT_INSTALL | 17 | `sql-database-assistant` | RP1×14, AE1, EA4, LP3 |
| 52 | HIGH | DO_NOT_INSTALL | 5 | `tech-debt-tracker` | E1×2, E3, LP3, MP3 |
| 52 | HIGH | DO_NOT_INSTALL | 8 | `venue-templates` | EA2×3, AST4, LP3, OH3, P7 |
| 52 | HIGH | DO_NOT_INSTALL | 16 | `xray` | PE2×12, RA2×2, TM2×2 |
| 51 | HIGH | DO_NOT_INSTALL | 9 | `coding-agent` | EA5×6, RP1×3 |
| 51 | HIGH | DO_NOT_INSTALL | 5 | `dotlottie-bundle-validation` | AS3×3, AE1×2 |
| 51 | HIGH | DO_NOT_INSTALL | 8 | `geomaster` | E1×4, E5, EA2, LP3, RA1 |
| 51 | HIGH | DO_NOT_INSTALL | 5 | `http-range-response-testing` | AS3×3, AE1×2 |
| 51 | HIGH | DO_NOT_INSTALL | 8 | `npm-package-exports-audit` | AS3×6, AE1×2 |
| 51 | HIGH | DO_NOT_INSTALL | 5 | `pentagi` | PE3×2, TM1×2, E1 |
| 51 | HIGH | DO_NOT_INSTALL | 3 | `plugin-settings` | AS1×2, PE3 |
| 51 | HIGH | DO_NOT_INSTALL | 6 | `scenepond-media` | TM1×4, E1, EA2 |
| 51 | HIGH | DO_NOT_INSTALL | 6 | `sse-reconnect-replay-testing` | AS3×4, AE1×2 |
| 51 | HIGH | DO_NOT_INSTALL | 7 | `supply-chain-attack-response` | E1×2, PE3×2, RP1×2, E5 |
| 51 | HIGH | DO_NOT_INSTALL | 6 | `telegraf` | PE4×4, E1, PE2 |
| 51 | HIGH | DO_NOT_INSTALL | 3 | `ui-update` | AS1, AS3, RA1 |
| 50 | MEDIUM | CAUTION | 4 | `aws-solution-architect` | AE1×3, LP3 |
| 50 | MEDIUM | CAUTION | 6 | `build-mcp-app` | AE1×5, RP1 |
| 50 | MEDIUM | CAUTION | 5 | `chief-customer-officer-advisor` | AE1×4, LP3 |
| 50 | MEDIUM | CAUTION | 3 | `claude-code-guide` | MP3×2, P1 |
| 50 | MEDIUM | CAUTION | 3 | `deep-work` | MP3×2, LP3 |
| 50 | MEDIUM | CAUTION | 5 | `design-how-migrate-design-system` | AE1×4, LP3 |
| 50 | MEDIUM | CAUTION | 4 | `error-debugging-error-analysis` | AE1×2, E1, EA2 |
| 50 | MEDIUM | CAUTION | 4 | `gcp-cloud-storage` | E1, E5, PE3, TM1 |
| 50 | MEDIUM | CAUTION | 8 | `hugging-face-paper-publisher` | PE3×5, AE4, E5, LP3 |
| 50 | MEDIUM | CAUTION | 3 | `hunt-tls-network` | YR4×2, SC2 |
| 50 | MEDIUM | CAUTION | 25 | `junta-leiloeiros` | TM3×8, SC1×7, SC4×6, E1×2, AST4 |
| 50 | MEDIUM | CAUTION | 7 | `nestjs-modular-monolith` | AE1×6, P4 |
| 50 | MEDIUM | CAUTION | 17 | `roundhouse-x402` | E1×14, AS2×2, RP1 |
| 50 | MEDIUM | DO_NOT_INSTALL | 2 | `security-scanning-security-hardening` | EA2, YR1 |
| 50 | MEDIUM | CAUTION | 5 | `senior-devops` | AST4×3, LP3, RA1 |
| 50 | MEDIUM | CAUTION | 6 | `sglang` | E1×2, PE5×2, RP1×2 |
| 50 | MEDIUM | CAUTION | 4 | `syllabus` | AE1×3, LP3 |
| 50 | MEDIUM | CAUTION | 12 | `terminal-skills` | RP1×6, E1×4, AS1, AS3 |
| 50 | MEDIUM | DO_NOT_INSTALL | 2 | `vmware-vcenter-attack` | EA2, YR1 |
| 50 | MEDIUM | CAUTION | 4 | `wp-site-health-auditor` | AE1×3, PE2 |
| 49 | MEDIUM | CAUTION | 6 | `apify-actor-development` | E1×3, SC2×2, RP1 |
| 49 | MEDIUM | CAUTION | 7 | `clickup` | E1×5, PE3, SC2 |
| 49 | MEDIUM | CAUTION | 4 | `container-hardening` | TM1×2, PE2, RP1 |
| 49 | MEDIUM | CAUTION | 4 | `continuous-learning` | AS1×2, EA2×2 |
| 49 | MEDIUM | CAUTION | 65 | `fda-database` | E1×62, PE3×2, LP3 |
| 49 | MEDIUM | CAUTION | 5 | `frontend-lighthouse` | RP1×3, AE1×2 |
| 49 | MEDIUM | CAUTION | 10 | `gemini-deep-research` | PE3×4, SC1×2, SC4×2, EA4, LP3 |
| 49 | MEDIUM | CAUTION | 9 | `genomic-intelligence` | E1×7, AE1×2 |
| 49 | MEDIUM | CAUTION | 3 | `github-ops` | RP1, SC2, YR4 |
| 49 | MEDIUM | CAUTION | 6 | `hyperframes` | P2×3, RP1×2, LP3 |
| 49 | MEDIUM | CAUTION | 3 | `incident-commander` | AR2, LP3, SC2 |
| 49 | MEDIUM | CAUTION | 6 | `next-ai-draw-io` | RP1×4, AS1, PE3 |
| 49 | MEDIUM | CAUTION | 6 | `react-modernization` | RP1×4, AE1×2 |
| 49 | MEDIUM | CAUTION | 14 | `vikunja` | E1×10, PE2×2, TM2×2 |
| 49 | MEDIUM | CAUTION | 4 | `webapp-testing` | AST4×2, LP3, TM1 |
| 48 | MEDIUM | CAUTION | 4 | `accessibility-compliance-accessibility-audit` | AE1×2, RP1×2 |
| 48 | MEDIUM | CAUTION | 4 | `agent-self-scheduling` | EA5×2, EA2, RA2 |
| 48 | MEDIUM | CAUTION | 4 | `ai-md` | EA2×2, AS1, PE3 |
| 48 | MEDIUM | CAUTION | 17 | `aircrack-ng` | PE2×15, TM2, YR4 |
| 48 | MEDIUM | CAUTION | 11 | `anubis` | PE2×7, RA2×2, E1, TM2 |
| 48 | MEDIUM | CAUTION | 3 | `azure-aks` | PE2, SC2, TM2 |
| 48 | MEDIUM | CAUTION | 3 | `azure-functions-devsec` | PE2, SC2, TM2 |
| 48 | MEDIUM | CAUTION | 3 | `azure-networking` | PE2, SC2, TM2 |
| 48 | MEDIUM | CAUTION | 4 | `building-blog` | AE1×2, EA2×2 |
| 48 | MEDIUM | CAUTION | 3 | `bulk-rnaseq` | TM1×2, LP3 |
| 48 | MEDIUM | CAUTION | 5 | `delivery-gate` | RA2×2, AS1, EA4, LP3 |
| 48 | MEDIUM | CAUTION | 4 | `design-token-contrast` | AE1×2, EA2×2 |
| 48 | MEDIUM | CAUTION | 3 | `effective-agent-skills` | EA1, P1, YR4 |
| 48 | MEDIUM | CAUTION | 7 | `environments` | PE3×4, RP1×2, TM3 |
| 48 | MEDIUM | CAUTION | 4 | `hugging-face-cli` | PE3×3, TM1 |
| 48 | MEDIUM | CAUTION | 8 | `hunt-host-header` | SSRF1×6, E1×2 |
| 48 | MEDIUM | CAUTION | 5 | `hunt-idor` | EA2×2, E1, EA1, SC2 |
| 48 | MEDIUM | CAUTION | 6 | `inference-serving-tensorrt-llm` | E1×2, RP1×2, AE4, MP3 |
| 48 | MEDIUM | CAUTION | 7 | `jenkins-pipelines` | PE3×5, E1, TM4 |
| 48 | MEDIUM | CAUTION | 9 | `labarchive-integration` | E1×5, PE3×2, LP3, TM3 |
| 48 | MEDIUM | CAUTION | 4 | `matchms` | AE1×2, AST7, EA1 |
| 48 | MEDIUM | CAUTION | 12 | `memos` | PE3×6, E1×5, RP1 |
| 48 | MEDIUM | CAUTION | 6 | `monorepo-management` | RP1×4, PE3, TM2 |
| 48 | MEDIUM | CAUTION | 9 | `omero-integration` | AST7×2, EA2×2, PE1×2, EA3, LP3 |
| 48 | MEDIUM | CAUTION | 6 | `platform-oauth-linked-billing` | E1×3, AE1, EA2, LP3 |
| 48 | MEDIUM | CAUTION | 9 | `pymatgen` | E1×6, AE4, EA2, LP1 |
| 47 | MEDIUM | CAUTION | 7 | `agentflow` | EA5×6, RA2 |
| 47 | MEDIUM | CAUTION | 5 | `aws-sst-development` | RP1×3, P2, YR4 |
| 47 | MEDIUM | CAUTION | 3 | `browser-testing-with-devtools` | P1, RP1, YR4 |
| 47 | MEDIUM | CAUTION | 3 | `claude-coach` | AR2, E4, LP3 |
| 47 | MEDIUM | CAUTION | 9 | `distributed-training-deepspeed` | EA3×4, EA2×2, PE2×2, YR1 |
| 47 | MEDIUM | CAUTION | 6 | `glycoengineering` | AE4×2, E1×2, LP3, MP3 |
| 47 | MEDIUM | CAUTION | 7 | `javascript-testing-patterns` | E1×5, AE1×2 |
| 47 | MEDIUM | CAUTION | 7 | `neon-postgres` | RP1×5, PE3, TM1 |
| 47 | MEDIUM | CAUTION | 3 | `supabase` | AS2, EA2, PE3 |
| 47 | MEDIUM | CAUTION | 3 | `windows-privilege-escalation` | YR4×2, YR1 |
| 47 | MEDIUM | CAUTION | 2 | `write-skill` | AE1, EA5 |
| 46 | MEDIUM | CAUTION | 7 | `aider-delegate` | EA2×4, TM1×2, EA3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-audience-analysis` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-brand-reputation-monitoring` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-competitor-intelligence` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-content-analytics` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-ecommerce` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-influencer-discovery` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-lead-generation` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-market-research` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 16 | `apify-trend-analysis` | PE3×11, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 17 | `apify-ultimate-scraper` | PE3×12, E1×4, LP3 |
| 46 | MEDIUM | CAUTION | 2 | `flowio` | AE1, RA1 |
| 46 | MEDIUM | CAUTION | 5 | `mcp-oauth-triage` | E1×2, AST4, LP3, SC2 |
| 46 | MEDIUM | CAUTION | 10 | `mongodb` | PE2×7, PE3×2, RA2 |
| 46 | MEDIUM | CAUTION | 5 | `os-scripting` | P1×3, PE2, RA2 |
| 46 | MEDIUM | CAUTION | 16 | `ssh-configuration` | PE3×15, PE2 |
| 45 | MEDIUM | CAUTION | 2 | `agent-development` | AE1, MP3 |
| 45 | MEDIUM | CAUTION | 7 | `agy-auto` | AS1×6, RA2 |
| 45 | MEDIUM | CAUTION | 7 | `aws-mcp-setup` | RP1×5, AS2×2 |
| 45 | MEDIUM | CAUTION | 3 | `aws-serverless` | E1, MP3, TM1 |
| 45 | MEDIUM | CAUTION | 10 | `dify` | E1×6, PE3×3, RP1 |
| 45 | MEDIUM | CAUTION | 2 | `doordash-spend-guard` | AS1, LP1 |
| 45 | MEDIUM | CAUTION | 3 | `error-handling-patterns` | AE1×2, OH3 |
| 45 | MEDIUM | CAUTION | 12 | `git-hooks-automation` | RP1×9, TM1×3 |
| 45 | MEDIUM | CAUTION | 6 | `huggingface-lora-space-builder` | E5×2, PE3×2, EA2, EA3 |
| 45 | MEDIUM | CAUTION | 9 | `load-balancing` | PE2×5, TM2×4 |
| 45 | MEDIUM | CAUTION | 4 | `loki` | PE4×3, E1 |
| 45 | MEDIUM | CAUTION | 6 | `osint-methodology` | E1×3, P3, TM3, YR4 |
| 45 | MEDIUM | CAUTION | 13 | `saas-scaffolder` | PE3×11, LP3, TM3 |
| 45 | MEDIUM | CAUTION | 4 | `skill-creation-guide` | RA1×3, LP3 |
| 45 | MEDIUM | CAUTION | 4 | `skill-development` | RA1×3, AS3 |
| 45 | MEDIUM | CAUTION | 14 | `systemd` | PE2×10, RA2×3, TM2 |
| 45 | MEDIUM | CAUTION | 5 | `train-sentence-transformers` | RA2×3, AE1, LP3 |
| 45 | MEDIUM | CAUTION | 4 | `unslop-ui` | RP1×2, AE1, LP3 |
| 45 | MEDIUM | CAUTION | 3 | `windows-ad` | YR4×2, YR1 |
| 44 | MEDIUM | CAUTION | 3 | `block-storage` | PE2, PE5, TM1 |
| 44 | MEDIUM | CAUTION | 4 | `capa-officer` | AR2×2, EA2, LP3 |
| 44 | MEDIUM | CAUTION | 13 | `code-server` | RA2×5, PE2×4, E1×2, RP1×2 |
| 44 | MEDIUM | CAUTION | 7 | `db-backup` | E5×5, TM1×2 |
| 44 | MEDIUM | CAUTION | 8 | `hf-cloud-sagemaker-production-defaults` | AST4×3, E5×2, TT2×2, LP3 |
| 44 | MEDIUM | CAUTION | 7 | `hunt-oauth` | E1×3, PE3×2, EA2, SC2 |
| 44 | MEDIUM | CAUTION | 7 | `obsidian` | RP1×3, TM1×3, E1 |
| 44 | MEDIUM | CAUTION | 4 | `prompt-engineering-patterns` | P6×3, LP3 |
| 44 | MEDIUM | CAUTION | 7 | `safety-guard` | TM1×5, PE2, TR2 |
| 44 | MEDIUM | CAUTION | 6 | `sendblue/sendblue-cli` | PE3×4, PE2, RP1 |
| 44 | MEDIUM | CAUTION | 4 | `skill-creator-ms` | RA1×3, RP1 |
| 44 | MEDIUM | CAUTION | 5 | `taskade-automation` | PE3×3, E1, EA2 |
| 44 | MEDIUM | CAUTION | 9 | `threat-model` | PE3×8, EA2 |
| 44 | MEDIUM | CAUTION | 5 | `ubicloud` | EA4×2, PE2×2, EA5 |
| 44 | MEDIUM | CAUTION | 4 | `weaviate` | AE1, AST7, LP3, PE2 |
| 44 | MEDIUM | CAUTION | 11 | `wxt` | RP1×6, E1×3, PE3×2 |
| 44 | MEDIUM | CAUTION | 30 | `zeabur` | RP1×25, E1×3, PE3×2 |
| 43 | MEDIUM | CAUTION | 4 | `agents-sdk` | RP1×2, AE1, EA2 |
| 43 | MEDIUM | CAUTION | 13 | `canva` | E1×10, PE3×2, RP1 |
| 43 | MEDIUM | CAUTION | 10 | `cinematic-ui-ux` | AE1×10 |
| 43 | MEDIUM | CAUTION | 2 | `claude-settings-audit` | AS1, AS2 |
| 43 | MEDIUM | CAUTION | 5 | `clean-code-guard` | AE1×5 |
| 43 | MEDIUM | CAUTION | 3 | `clinvar-database` | AE1×3 |
| 43 | MEDIUM | CAUTION | 12 | `config-gc` | AS1×11, RA2 |
| 43 | MEDIUM | CAUTION | 3 | `evolutionary-modular-architecture` | AE1×3 |
| 43 | MEDIUM | CAUTION | 3 | `explain-interface` | AE1×3 |
| 43 | MEDIUM | CAUTION | 4 | `feature-flags-architect` | AR2, AST4, EA2, LP3 |
| 43 | MEDIUM | CAUTION | 3 | `huggingface-gradio` | AE1×3 |
| 43 | MEDIUM | CAUTION | 4 | `linkedin-content-generator` | MP3×3, LP3 |
| 43 | MEDIUM | CAUTION | 3 | `loki-logging` | TM4×2, PE4 |
| 43 | MEDIUM | CAUTION | 7 | `mobile-reverse` | RA2×4, PE3×3 |
| 43 | MEDIUM | CAUTION | 2 | `plan-tune` | AS1, EA5 |
| 43 | MEDIUM | CAUTION | 7 | `plausible` | PE3×4, E1×2, EA2 |
| 43 | MEDIUM | CAUTION | 5 | `ppt-master` | MP2, PE2, PE3, RA2, RP1 |
| 43 | MEDIUM | CAUTION | 3 | `review-animations` | AE1×3 |
| 43 | MEDIUM | CAUTION | 14 | `security-scan` | RP1×12, AS2, EA1 |
| 43 | MEDIUM | CAUTION | 6 | `statistical-analyst` | AE4×2, AST7×2, AR1, EA2 |
| 43 | MEDIUM | CAUTION | 6 | `strapi` | RP1×3, PE3×2, E1 |
| 43 | MEDIUM | CAUTION | 5 | `tauri` | PE2×2, E1, RP1, YR4 |
| 43 | MEDIUM | CAUTION | 7 | `transformers-js` | AE1×7 |
| 43 | MEDIUM | CAUTION | 3 | `trtc-chat-android` | AE1×3 |
| 43 | MEDIUM | CAUTION | 11 | `v0-dev` | PE3×5, RP1×5, E1 |
| 43 | MEDIUM | CAUTION | 7 | `worldmonitor` | RP1×3, E1×2, PE3×2 |
| 43 | MEDIUM | CAUTION | 9 | `zabbix` | PE2×6, E1×2, PE4 |
| 43 | MEDIUM | CAUTION | 4 | `zapier-workflows` | RA1×3, E1 |
| 42 | MEDIUM | CAUTION | 7 | `ad-creative` | E1×3, RP1×3, AR2 |
| 42 | MEDIUM | CAUTION | 9 | `ai-coding-agent-guardrails` | PE3×4, RP1×2, TM1×2, TM2 |
| 42 | MEDIUM | CAUTION | 9 | `andreessen` | AR2×8, LP3 |
| 42 | MEDIUM | CAUTION | 4 | `autonomous-agent-harness` | EA5×2, RA2×2 |
| 42 | MEDIUM | CAUTION | 2 | `beautiful-prose` | AR2, P6 |
| 42 | MEDIUM | CAUTION | 10 | `build-mcp-server` | RP1×7, EA2×2, PE3 |
| 42 | MEDIUM | CAUTION | 12 | `context7` | RP1×10, AS1, EA2 |
| 42 | MEDIUM | DO_NOT_INSTALL | 2 | `council` | P5, P7 |
| 42 | MEDIUM | CAUTION | 8 | `direnv` | PE3×5, PE2×2, TM3 |
| 42 | MEDIUM | CAUTION | 3 | `documentation-generation-doc-generate` | AE1×2, E1 |
| 42 | MEDIUM | CAUTION | 6 | `evaluation-lm-evaluation-harness` | E1×3, OH1, RA2, RP1 |
| 42 | MEDIUM | CAUTION | 4 | `executing-marketing-campaigns` | EA2, LP3, P7, RA1 |
| 42 | MEDIUM | CAUTION | 3 | `footballbin-predictions` | AS2, E1, LP3 |
| 42 | MEDIUM | CAUTION | 3 | `hunt-dispatch` | E1, PE3, TM1 |
| 42 | MEDIUM | CAUTION | 3 | `inbox-triage` | LP3, RA1, RA2 |
| 42 | MEDIUM | CAUTION | 7 | `leanrea` | RP1×4, RA2×2, TM2 |
| 42 | MEDIUM | CAUTION | 2 | `maintain-codex-wiki` | AR3, YR4 |
| 42 | MEDIUM | CAUTION | 3 | `nextjs-app-router-patterns` | AE1×2, E1 |
| 42 | MEDIUM | CAUTION | 4 | `pwn-chain` | PE2×2, YR4×2 |
| 42 | MEDIUM | CAUTION | 3 | `sales-engineer` | LP3, P2, PE3 |
| 42 | MEDIUM | CAUTION | 8 | `spec-to-repo` | PE3×6, E3, LP3 |
| 42 | MEDIUM | CAUTION | 3 | `strategic-compact` | AS1×2, MP2 |
| 42 | MEDIUM | CAUTION | 3 | `team-collaboration-issue` | AE1×2, E1 |
| 42 | MEDIUM | CAUTION | 3 | `temporal-python-testing` | AE1×2, E1 |
| 42 | MEDIUM | CAUTION | 4 | `the-fool` | AR2, EA2, P7, TR2 |
| 42 | MEDIUM | CAUTION | 4 | `tinystruct-patterns` | EA2×2, AE1, OH3 |
| 42 | MEDIUM | CAUTION | 4 | `vllm` | PE5×3, RP1 |
| 42 | MEDIUM | CAUTION | 9 | `weknora` | E1×5, PE3×3, RA2 |
| 41 | MEDIUM | CAUTION | 16 | `ai-studio-image` | PE3×10, SC1×3, SC4×2, LP3 |
| 41 | MEDIUM | CAUTION | 2 | `api-analyzer` | P6, TM1 |
| 41 | MEDIUM | CAUTION | 6 | `bright-data-mcp` | P4×4, AS1, RP1 |
| 41 | MEDIUM | CAUTION | 3 | `codex-delegate` | EA5×2, EA2 |
| 41 | MEDIUM | CAUTION | 7 | `compilative-thesis-supreme` | E1×2, OH3×2, EA2, LP3, PE1 |
| 41 | MEDIUM | CAUTION | 7 | `design-motion` | E1×4, PE2×2, EA5 |
| 41 | MEDIUM | CAUTION | 7 | `experimental-thesis-supreme` | AE4×2, E1×2, OH3×2, LP3 |
| 41 | MEDIUM | CAUTION | 8 | `langflow` | E1×5, PE3×2, RP1 |
| 41 | MEDIUM | CAUTION | 3 | `mermaid-diagrams` | AE1, EA2, RP1 |
| 41 | MEDIUM | CAUTION | 7 | `paypal-integration` | E1×4, EA2×2, PE3 |
| 41 | MEDIUM | CAUTION | 13 | `pb-deploy` | PE2×11, RA2, TM1 |
| 41 | MEDIUM | CAUTION | 10 | `plane` | E1×6, PE3×4 |
| 41 | MEDIUM | CAUTION | 5 | `release-gate` | EA2×2, RP1×2, AR2 |
| 41 | MEDIUM | CAUTION | 6 | `weaviate-cookbooks` | RP1×3, PE3×2, PE2 |
| 41 | MEDIUM | CAUTION | 6 | `web-perimeter-owasp-2025-audit` | E1×3, PE3×3 |
| 40 | MEDIUM | CAUTION | 2 | `agents-crewai` | AE1, PE3 |
| 40 | MEDIUM | CAUTION | 2 | `ai-guardrails` | P1, YR4 |
| 40 | MEDIUM | CAUTION | 11 | `airtable` | E1×6, PE3×5 |
| 40 | MEDIUM | CAUTION | 2 | `break-ui` | P1, YR4 |
| 40 | MEDIUM | CAUTION | 5 | `container-scanning` | SC2×2, TM1×2, RP1 |
| 40 | MEDIUM | CAUTION | 4 | `database-designer` | AR3×2, EA3, LP3 |
| 40 | MEDIUM | CAUTION | 2 | `find-animation-opportunities` | P1, YR4 |
| 40 | MEDIUM | CAUTION | 5 | `fluidsim` | EA2×3, AST7, LP1 |
| 40 | MEDIUM | CAUTION | 2 | `gallery-dl` | RA1, YR1 |
| 40 | MEDIUM | CAUTION | 10 | `hubspot-integration` | PE3×6, E1×4 |
| 40 | MEDIUM | CAUTION | 7 | `huggingface-community-evals` | AST4×5, E2, LP3 |
| 40 | MEDIUM | CAUTION | 5 | `hunt-csrf` | E1×3, P3, RA2 |
| 40 | MEDIUM | CAUTION | 3 | `hypothesis-generation` | AR2, EA2, LP3 |
| 40 | MEDIUM | CAUTION | 2 | `linkerd-patterns` | SC2, TM2 |
| 40 | MEDIUM | CAUTION | 4 | `md-document` | AS3, LP3, P2, TT2 |
| 40 | MEDIUM | CAUTION | 89 | `netlify-deploy` | RP1×86, E1, EA2, PE3 |
| 40 | MEDIUM | CAUTION | 4 | `nikto` | YR4×2, PE2, RP1 |
| 40 | MEDIUM | CAUTION | 6 | `nitropack` | RP1×3, E1×2, AR2 |
| 40 | MEDIUM | CAUTION | 5 | `planetscale` | PE3×2, RP1×2, PE2 |
| 40 | MEDIUM | CAUTION | 2 | `remove-animations` | P1, YR4 |
| 40 | MEDIUM | CAUTION | 4 | `repo-native-refactor` | AR2, AS3, EA2, EA3 |
| 40 | MEDIUM | CAUTION | 3 | `skill-scout` | AS1×2, AS3 |
| 40 | MEDIUM | CAUTION | 4 | `sync-gbrain` | EA2×2, EA5, TR2 |
| 40 | MEDIUM | CAUTION | 4 | `using-lwc` | RP1×2, LP3, P1 |
| 40 | MEDIUM | CAUTION | 2 | `writing-clearly-and-concisely` | AE1, P2 |
| 39 | MEDIUM | CAUTION | 17 | `agirails-agent-payments` | RP1×11, E1×3, AS3×2, RA2 |
| 39 | MEDIUM | CAUTION | 8 | `ai-cli-doctor` | AS1×8 |
| 39 | MEDIUM | CAUTION | 5 | `ai-video-generator` | E1×3, OH1, PE2 |
| 39 | MEDIUM | CAUTION | 3 | `alphagenome` | LP1×2, AST7 |
| 39 | MEDIUM | CAUTION | 10 | `antigravity-transcript-audit` | AS1×10 |
| 39 | MEDIUM | CAUTION | 18 | `autonomous-loops` | EA5×18 |
| 39 | MEDIUM | CAUTION | 4 | `azure-advisor-cost-optimization` | EA2×3, AE1 |
| 39 | MEDIUM | CAUTION | 3 | `codex-subagent` | EA5×3 |
| 39 | MEDIUM | CAUTION | 6 | `container-registries` | RP1×4, PE3×2 |
| 39 | MEDIUM | CAUTION | 4 | `devex-review` | EA2×2, E1, EA5 |
| 39 | MEDIUM | CAUTION | 3 | `distribute-skill-to-all-agents` | AE1, AS3, E3 |
| 39 | MEDIUM | CAUTION | 4 | `eas-workflows` | RP1×2, E1, LP1 |
| 39 | MEDIUM | CAUTION | 4 | `emerging-techniques-long-context` | AE4×3, AE1 |
| 39 | MEDIUM | CAUTION | 11 | `find-complementary-founders` | AST3×8, AE4, EA2, LP3 |
| 39 | MEDIUM | CAUTION | 8 | `hoppscotch` | PE3×4, RP1×4 |
| 39 | MEDIUM | CAUTION | 4 | `inference-serving-llama-cpp` | E1×2, EA5, RP1 |
| 39 | MEDIUM | CAUTION | 7 | `localai` | RP1×4, E1×2, PE5 |
| 39 | MEDIUM | CAUTION | 12 | `nagios` | PE2×10, RA2, TM2 |
| 39 | MEDIUM | CAUTION | 11 | `object-storage` | E5×9, RP1, TM1 |
| 39 | MEDIUM | CAUTION | 6 | `polar` | PE3×4, E1×2 |
| 39 | MEDIUM | CAUTION | 2 | `risk-management-specialist` | AR2×2 |
| 39 | MEDIUM | CAUTION | 7 | `runware-media` | E1×5, EA2, TM1 |
| 39 | MEDIUM | CAUTION | 4 | `semgrep` | OH1×2, EA2, RP1 |
| 39 | MEDIUM | CAUTION | 21 | `senior-security` | PE3×20, LP3 |
| 39 | MEDIUM | CAUTION | 3 | `uptime-kuma` | PE4×3 |
| 39 | MEDIUM | CAUTION | 23 | `user-management` | PE2×21, PE3×2 |
| 39 | MEDIUM | CAUTION | 7 | `wireguard` | PE2×5, RA2, TM2 |
| 39 | MEDIUM | CAUTION | 3 | `yir-media` | TM1×2, EA2 |
| 38 | MEDIUM | CAUTION | 4 | `autonomous-agents` | EA2×2, AR3, OH3 |
| 38 | MEDIUM | CAUTION | 5 | `context-restore` | EA2×4, AE1 |
| 38 | MEDIUM | CAUTION | 3 | `cursor-ai` | AS2×2, E1 |
| 38 | MEDIUM | CAUTION | 71 | `datadog-cli` | RP1×69, PE3×2 |
| 38 | MEDIUM | CAUTION | 6 | `hunt-misc` | E1×3, EA2×2, PE3 |
| 38 | MEDIUM | CAUTION | 11 | `librechat` | PE3×9, E1, RP1 |
| 38 | MEDIUM | CAUTION | 5 | `mapbox` | PE3×3, E1×2 |
| 38 | MEDIUM | CAUTION | 3 | `multimodal-audiocraft` | YR1×2, PE2 |
| 38 | MEDIUM | CAUTION | 16 | `neon-instagres` | RP1×12, PE3×4 |
| 38 | MEDIUM | CAUTION | 4 | `odoo-backup-strategy` | E5×2, RA2, TM1 |
| 38 | MEDIUM | CAUTION | 7 | `pkpd-modeling` | AST7×5, AE4, LP1 |
| 38 | MEDIUM | CAUTION | 3 | `search-first` | AS1, AS3, EA2 |
| 38 | MEDIUM | CAUTION | 8 | `security-ownership-map` | TM3×4, AST4×3, LP3 |
| 38 | MEDIUM | CAUTION | 3 | `terraform-patterns` | EA2, LP3, MP3 |
| 37 | MEDIUM | CAUTION | 10 | `ad-creative-video` | RP1×9, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `agile-product-owner` | AE1×2 |
| 37 | MEDIUM | CAUTION | 8 | `animated-infographic` | RP1×7, AE1 |
| 37 | MEDIUM | CAUTION | 8 | `audiogram` | RP1×7, AE1 |
| 37 | MEDIUM | CAUTION | 3 | `azure-support` | EA2, LP3, P2 |
| 37 | MEDIUM | CAUTION | 6 | `break-ai-fix-loops` | AST4×3, AST3×2, LP3 |
| 37 | MEDIUM | CAUTION | 7 | `caption-animation` | RP1×6, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `cc-skill-continuous-learning` | AS1, EA2 |
| 37 | MEDIUM | CAUTION | 2 | `code-review-excellence` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `constraint-driven-development` | AE1×2 |
| 37 | MEDIUM | CAUTION | 22 | `convex` | RP1×17, E1×4, PE3 |
| 37 | MEDIUM | CAUTION | 7 | `countdown-video` | RP1×6, AE1 |
| 37 | MEDIUM | CAUTION | 8 | `dast-scanning` | RP1×6, E1, YR4 |
| 37 | MEDIUM | CAUTION | 2 | `debugging-strategies` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `deepeval` | EA5, PE3 |
| 37 | MEDIUM | CAUTION | 5 | `e2e-testing-patterns` | RP1×4, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `energy-procurement` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `error-debugging-error-trace` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `error-diagnostics-error-trace` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `eu-web-compliance` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `expo-mascot` | AE1×2 |
| 37 | MEDIUM | CAUTION | 8 | `figure-view` | TT2×4, AST4×3, LP3 |
| 37 | MEDIUM | CAUTION | 2 | `file-uploads` | AR3, PE3 |
| 37 | MEDIUM | CAUTION | 2 | `framework-migration-code-migrate` | AE1×2 |
| 37 | MEDIUM | CAUTION | 4 | `frontend-slides` | E1, EA2, LP3, P2 |
| 37 | MEDIUM | CAUTION | 5 | `gcp-cloud-architect` | PE3×4, LP3 |
| 37 | MEDIUM | CAUTION | 3 | `ghost` | OH1, PE3, TM3 |
| 37 | MEDIUM | CAUTION | 2 | `git-pr-workflows-pr-enhance` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `incident-response-smart-fix` | AE1×2 |
| 37 | MEDIUM | CAUTION | 7 | `infrastructure-skypilot` | PE3×6, E3 |
| 37 | MEDIUM | CAUTION | 8 | `map-animation` | RP1×7, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `modern-javascript-patterns` | AE1×2 |
| 37 | MEDIUM | CAUTION | 3 | `multimodal-segment-anything` | YR1×3 |
| 37 | MEDIUM | CAUTION | 2 | `nodejs-backend-patterns` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `obsidian-bases` | AE1×2 |
| 37 | MEDIUM | CAUTION | 4 | `offensive-osint` | PE3×2, EA2, PE2 |
| 37 | MEDIUM | CAUTION | 4 | `open-swe` | RP1×2, PE2, TM2 |
| 37 | MEDIUM | CAUTION | 3 | `openvpn` | PE2, RA2, TM1 |
| 37 | MEDIUM | CAUTION | 20 | `pacsomatic` | AST4×10, AST7×8, LP3, TT2 |
| 37 | MEDIUM | CAUTION | 2 | `playground` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `post` | AE1×2 |
| 37 | MEDIUM | CAUTION | 8 | `presentation-video` | RP1×7, AE1 |
| 37 | MEDIUM | CAUTION | 7 | `product-demo-video` | RP1×6, AE1 |
| 37 | MEDIUM | CAUTION | 8 | `promo-video` | RP1×7, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `qa-test-planner` | AE1×2 |
| 37 | MEDIUM | CAUTION | 5 | `ragflow` | PE2×3, E1, TM2 |
| 37 | MEDIUM | CAUTION | 2 | `react-native-expert` | AE1×2 |
| 37 | MEDIUM | CAUTION | 13 | `remotion-video` | RP1×12, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `rust-async-patterns` | AE1×2 |
| 37 | MEDIUM | CAUTION | 3 | `rust-clap-config-precedence` | AS3×2, AE1 |
| 37 | MEDIUM | CAUTION | 3 | `rust-tokio-child-timeout-cleanup` | AS3×2, AE1 |
| 37 | MEDIUM | CAUTION | 3 | `senior-secops` | PE3×2, LP3 |
| 37 | MEDIUM | CAUTION | 5 | `setup-deploy` | EA2×4, EA5 |
| 37 | MEDIUM | CAUTION | 7 | `short-form-video` | RP1×6, AE1 |
| 37 | MEDIUM | CAUTION | 3 | `skill-writer` | RA1×3 |
| 37 | MEDIUM | CAUTION | 4 | `spinning-up-deep-rl` | PE2×2, OH3, TM2 |
| 37 | MEDIUM | CAUTION | 2 | `spline-3d-integration` | AE1×2 |
| 37 | MEDIUM | CAUTION | 3 | `super-code/bash` | TM1×3 |
| 37 | MEDIUM | CAUTION | 2 | `tailwind-design-system` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `tenderline-uk-procurement` | PE3, YR4 |
| 37 | MEDIUM | CAUTION | 9 | `testimonial-video` | RP1×8, AE1 |
| 37 | MEDIUM | CAUTION | 7 | `text-message-animation` | RP1×6, AE1 |
| 37 | MEDIUM | CAUTION | 2 | `theme-factory` | AE1×2 |
| 37 | MEDIUM | CAUTION | 6 | `tooljet` | PE3×4, RP1×2 |
| 37 | MEDIUM | CAUTION | 2 | `transformers` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `trtc-chat-ohos` | AE1×2 |
| 37 | MEDIUM | CAUTION | 2 | `typescript-advanced-types` | AE1×2 |
| 37 | MEDIUM | CAUTION | 8 | `usage-engineer` | AST4×4, TT2×3, LP3 |
| 37 | MEDIUM | CAUTION | 3 | `uv-package-manager` | SC2, TM2, YR1 |
| 37 | MEDIUM | CAUTION | 9 | `wrapped-video` | RP1×8, AE1 |
| 36 | MEDIUM | CAUTION | 5 | `access-lifecycle` | PE5×5 |
| 36 | MEDIUM | CAUTION | 6 | `agentic-os` | RA2×5, AS2 |
| 36 | MEDIUM | CAUTION | 4 | `codebase-audit-pre-push` | PE3×3, EA4 |
| 36 | MEDIUM | CAUTION | 3 | `deploy-to-vercel` | PE3×2, LP3 |
| 36 | MEDIUM | CAUTION | 3 | `gcp-compute` | E1, RA2, SSRF1 |
| 36 | MEDIUM | CAUTION | 5 | `gcp-waf-security` | PE3×4, E1 |
| 36 | MEDIUM | CAUTION | 6 | `gke-basics` | PE3×5, EA2 |
| 36 | MEDIUM | CAUTION | 12 | `hf-cloud-python-env-setup` | AST4×7, SC1×2, LP3, SC4, TR2 |
| 36 | MEDIUM | CAUTION | 7 | `hunt-session` | E1×5, PE3×2 |
| 36 | MEDIUM | CAUTION | 10 | `immich` | E1×5, PE3×5 |
| 36 | MEDIUM | CAUTION | 11 | `karpathy-coder` | EA2×8, AST4, LP3, RP1 |
| 36 | MEDIUM | CAUTION | 16 | `linkedin-marketing` | E1×14, PE3×2 |
| 36 | MEDIUM | CAUTION | 2 | `marimo` | PE3, TM1 |
| 36 | MEDIUM | CAUTION | 10 | `native-data-fetching` | PE3×7, E1×3 |
| 36 | MEDIUM | CAUTION | 3 | `ontology-term-resolution` | E1, EA2, LP1 |
| 36 | MEDIUM | CAUTION | 3 | `pipecat-friday-agent` | PE3×2, LP3 |
| 36 | MEDIUM | CAUTION | 3 | `roblox-datastores` | AE1, EA3, RA2 |
| 36 | MEDIUM | CAUTION | 4 | `schemathesis` | RP1×2, E1, PE5 |
| 36 | MEDIUM | CAUTION | 5 | `skill-sentinel` | E1, LP3, PE3, SC1, SC4 |
| 36 | MEDIUM | CAUTION | 4 | `syncthing` | E1, PE3, RA2, RP1 |
| 36 | MEDIUM | CAUTION | 2 | `teardown` | LP3, OH1 |
| 36 | MEDIUM | CAUTION | 7 | `umami` | E1×4, PE3×3 |
| 36 | MEDIUM | CAUTION | 5 | `uncertainty-and-units` | AE4×2, AST7×2, AR2 |
| 36 | MEDIUM | CAUTION | 4 | `voltagent` | E1, EA2, PE3, RP1 |
| 36 | MEDIUM | CAUTION | 3 | `windows-agent-shell` | AR2, AST4, LP3 |
| 35 | MEDIUM | CAUTION | 3 | `60fps-animation` | RP1×2, AE1 |
| 35 | MEDIUM | CAUTION | 5 | `atlas-contract` | EA2×4, P1 |
| 35 | MEDIUM | CAUTION | 2 | `backend-dev-guidelines` | PE3, TM1 |
| 35 | MEDIUM | CAUTION | 9 | `chatwoot` | PE3×7, E1×2 |
| 35 | MEDIUM | CAUTION | 13 | `convex-backend` | RP1×10, E1×2, PE3 |
| 35 | MEDIUM | CAUTION | 3 | `coo-advisor` | AE1, EA3, LP3 |
| 35 | MEDIUM | CAUTION | 11 | `coolify` | PE3×9, E1×2 |
| 35 | MEDIUM | CAUTION | 3 | `custom-connector` | AR2×3 |
| 35 | MEDIUM | CAUTION | 3 | `daily-meeting-update` | EA2, LP3, RA1 |
| 35 | MEDIUM | CAUTION | 18 | `distributed-training-pytorch-fsdp` | EA1×12, EA4×5, OH3 |
| 35 | MEDIUM | CAUTION | 7 | `docx` | AST4×3, PE2×3, LP3 |
| 35 | MEDIUM | CAUTION | 5 | `enterprise-vpn-attack` | PE3×3, E1×2 |
| 35 | MEDIUM | CAUTION | 5 | `fabric` | PE3×3, RA2×2 |
| 35 | MEDIUM | CAUTION | 5 | `figma-to-code` | E1×3, PE3×2 |
| 35 | MEDIUM | CAUTION | 6 | `intercom` | E1×4, EA2, PE3 |
| 35 | MEDIUM | CAUTION | 3 | `jan` | E1, PE2, SC2 |
| 35 | MEDIUM | CAUTION | 5 | `lobehub` | RP1×2, E1, PE1, PE3 |
| 35 | MEDIUM | CAUTION | 4 | `make-com` | PE3×3, E1 |
| 35 | MEDIUM | CAUTION | 4 | `ms365-tenant-manager` | PE1×2, LP3, P3 |
| 35 | MEDIUM | CAUTION | 2 | `observability-langsmith` | MP3, PE3 |
| 35 | MEDIUM | CAUTION | 3 | `optimization-gguf` | EA5, PE2, RA2 |
| 35 | MEDIUM | CAUTION | 4 | `papers-skill` | E1×2, AR2, LP3 |
| 35 | MEDIUM | CAUTION | 3 | `perl-patterns` | AR2×3 |
| 35 | MEDIUM | CAUTION | 8 | `react-useeffect` | MP3×8 |
| 35 | MEDIUM | CAUTION | 3 | `scrape` | E1, EA5, TR2 |
| 35 | MEDIUM | CAUTION | 3 | `sdk-dx` | RP1×2, AE1 |
| 35 | MEDIUM | CAUTION | 4 | `shopify-jan1-audit` | PE3×3, E1 |
| 35 | MEDIUM | CAUTION | 3 | `threejs-materials-lighting` | AE1, EA3, RP1 |
| 35 | MEDIUM | CAUTION | 3 | `tlc-trace` | AST4, E2, LP3 |
| 35 | MEDIUM | CAUTION | 3 | `trtc-chat-ios` | AS3, PE2, YR4 |
| 34 | MEDIUM | CAUTION | 10 | `analytical-method-validation` | AST3×6, AST7×2, EA2×2 |
| 34 | MEDIUM | CAUTION | 6 | `automatic1111` | E1×5, SC2 |
| 34 | MEDIUM | CAUTION | 3 | `bids` | LP3, RP1, YR4 |
| 34 | MEDIUM | CAUTION | 19 | `checkly` | RP1×16, E1×2, PE3 |
| 34 | MEDIUM | CAUTION | 3 | `clinical-decision-support` | AR2, EA2, LP3 |
| 34 | MEDIUM | CAUTION | 4 | `config-health` | RP1×3, AS1 |
| 34 | MEDIUM | CAUTION | 6 | `docker-patterns` | PE3×5, TM3 |
| 34 | MEDIUM | CAUTION | 4 | `error-monitoring` | E1×2, EA2, PE3 |
| 34 | MEDIUM | CAUTION | 3 | `gcp-auth` | PE3×3 |
| 34 | MEDIUM | CAUTION | 3 | `hf-cloud-aws-context-discovery` | EA2×2, PE3 |
| 34 | MEDIUM | CAUTION | 2 | `jupyter-notebook` | LP3, RA1 |
| 34 | MEDIUM | CAUTION | 6 | `just` | RP1×4, PE2, PE3 |
| 34 | MEDIUM | CAUTION | 44 | `linear-claude-skill` | RP1×42, PE3×2 |
| 34 | MEDIUM | CAUTION | 6 | `mcp-dependency-drift-audit` | RP1×5, AS2 |
| 34 | MEDIUM | CAUTION | 3 | `minio` | E1, RP1, TM1 |
| 34 | MEDIUM | CAUTION | 4 | `neovim` | PE2×2, E1, YR1 |
| 34 | MEDIUM | CAUTION | 4 | `nfs-storage` | RA2×3, TM1 |
| 34 | MEDIUM | CAUTION | 3 | `pubchem-database` | E1, LP3, P6 |
| 34 | MEDIUM | CAUTION | 4 | `react-best-practices` | OH1×2, RP1×2 |
| 34 | MEDIUM | CAUTION | 9 | `react-bits` | RP1×8, SC2 |
| 34 | MEDIUM | CAUTION | 8 | `reverse-proxy` | PE2×7, PE4 |
| 34 | MEDIUM | CAUTION | 3 | `ship` | EA2×2, EA5 |
| 34 | MEDIUM | CAUTION | 7 | `vibe-code-cleanup` | RP1×5, PE3×2 |
| 33 | MEDIUM | CAUTION | 7 | `airunway-aks-setup` | PE3×6, E1 |
| 33 | MEDIUM | CAUTION | 5 | `apollo-client` | E1×3, PE3, RP1 |
| 33 | MEDIUM | CAUTION | 3 | `checkov` | TM1×2, RP1 |
| 33 | MEDIUM | CAUTION | 3 | `cicd-pipeline` | RP1×2, PE3 |
| 33 | MEDIUM | CAUTION | 2 | `cloud-k8s` | SSRF1×2 |
| 33 | MEDIUM | CAUTION | 8 | `cocoindex` | PE3×7, EA2 |
| 33 | MEDIUM | CAUTION | 2 | `code-to-prd` | LP3, YR4 |
| 33 | MEDIUM | CAUTION | 3 | `codegraph` | RP1×2, AS1 |
| 33 | MEDIUM | CAUTION | 4 | `context-engineering` | EA2×2, PE3, RP1 |
| 33 | MEDIUM | CAUTION | 8 | `cron` | RA2×7, YR1 |
| 33 | MEDIUM | CAUTION | 6 | `debugging-code` | E1×2, PE2×2, LP3, RA2 |
| 33 | MEDIUM | CAUTION | 2 | `discord-automation` | P3×2 |
| 33 | MEDIUM | CAUTION | 2 | `elk-stack` | PE4×2 |
| 33 | MEDIUM | CAUTION | 3 | `hetzner-cloud` | E1, PE3, RA2 |
| 33 | MEDIUM | CAUTION | 4 | `hunt-ldap` | E1×3, SC2 |
| 33 | MEDIUM | CAUTION | 4 | `hunt-nodejs` | E1×3, SC2 |
| 33 | MEDIUM | CAUTION | 2 | `hunt-open-redirect` | SSRF1×2 |
| 33 | MEDIUM | CAUTION | 3 | `hunt-xss` | PE3×2, EA2 |
| 33 | MEDIUM | CAUTION | 5 | `ios-build-and-test` | RA2×4, MP3 |
| 33 | MEDIUM | CAUTION | 4 | `jev-use` | RP1×3, TM1 |
| 33 | MEDIUM | CAUTION | 5 | `laravel-security` | PE3×4, TM3 |
| 33 | MEDIUM | CAUTION | 6 | `last30days-skill` | RP1×4, PE3, RA2 |
| 33 | MEDIUM | CAUTION | 3 | `maestro` | SC2×3 |
| 33 | MEDIUM | CAUTION | 24 | `migration-architect` | EA2×20, E1×3, LP3 |
| 33 | MEDIUM | CAUTION | 22 | `nx-workspace` | RP1×21, TM1 |
| 33 | MEDIUM | CAUTION | 3 | `oh-my-claudecode` | AS1, EA3, OH2 |
| 33 | MEDIUM | CAUTION | 4 | `opencode` | EA2×2, PE2, PE3 |
| 33 | MEDIUM | CAUTION | 2 | `optimize-for-gpu` | MP3×2 |
| 33 | MEDIUM | CAUTION | 3 | `policy-as-code` | TM1×2, PE2 |
| 33 | MEDIUM | CAUTION | 5 | `raycast` | E1×3, PE3, RP1 |
| 33 | MEDIUM | CAUTION | 2 | `rdkit` | AE1, EA1 |
| 33 | MEDIUM | CAUTION | 3 | `restic` | PE2×2, RA1 |
| 33 | MEDIUM | CAUTION | 4 | `sbom-supply-chain` | SC2×2, TM1×2 |
| 33 | MEDIUM | CAUTION | 3 | `typesense` | PE2, RP1, TM2 |
| 33 | MEDIUM | CAUTION | 22 | `usfiscaldata` | E1×21, AE1 |
| 33 | MEDIUM | CAUTION | 3 | `vllm-server` | E1, PE5, RP1 |
| 33 | MEDIUM | CAUTION | 5 | `vulnerability-scanning` | TM3×2, E1, EA1, RP1 |
| 33 | MEDIUM | CAUTION | 3 | `yao-meta-skill` | EA2×2, RA1 |
| 33 | MEDIUM | CAUTION | 5 | `youtube-notetaker` | AST4×2, TT2×2, LP3 |
| 32 | MEDIUM | CAUTION | 3 | `app-lifecycle` | EA2, PE3, RP1 |
| 32 | MEDIUM | CAUTION | 3 | `autonomous-agent-patterns` | EA2×2, TM1 |
| 32 | MEDIUM | CAUTION | 2 | `caveman` | AE1, LP3 |
| 32 | MEDIUM | CAUTION | 3 | `changelog-updates` | E1×2, AE1 |
| 32 | MEDIUM | CAUTION | 2 | `chro-advisor` | AE1, EA2 |
| 32 | MEDIUM | CAUTION | 4 | `client-secret-exposure-audit` | PE3×3, E1 |
| 32 | MEDIUM | CAUTION | 4 | `crawlee` | RP1×3, MP3 |
| 32 | MEDIUM | CAUTION | 4 | `dependency-scanning` | RP1×2, SC2, TM1 |
| 32 | MEDIUM | CAUTION | 2 | `design-research-check` | AE1, EA2 |
| 32 | MEDIUM | CAUTION | 3 | `developer-onboarding` | AR2, E1, RP1 |
| 32 | MEDIUM | CAUTION | 3 | `fine-tuning-llama-factory` | AE4, PE2, PE5 |
| 32 | MEDIUM | CAUTION | 7 | `hunt-graphql` | E1×6, SSRF1 |
| 32 | MEDIUM | CAUTION | 3 | `inherit-legacy-style` | EA2×2, AR2 |
| 32 | MEDIUM | CAUTION | 4 | `lightrag` | PE3×3, E1 |
| 32 | MEDIUM | CAUTION | 2 | `llm-wiki` | AE1, LP3 |
| 32 | MEDIUM | CAUTION | 11 | `markdown-html-orchestrator` | AS3×8, EA2×2, LP3 |
| 32 | MEDIUM | CAUTION | 2 | `motion-background` | AE1, RP1 |
| 32 | MEDIUM | CAUTION | 11 | `nuclei-scanner` | PE3×10, E1 |
| 32 | MEDIUM | CAUTION | 2 | `penetration-testing` | PE3, YR4 |
| 32 | MEDIUM | CAUTION | 2 | `process-mapper` | AE1, LP3 |
| 32 | MEDIUM | CAUTION | 2 | `pudu-task-telemetry` | AE1, LP3 |
| 32 | MEDIUM | CAUTION | 6 | `scientific-visualization` | AST3×4, AE4, EA2 |
| 32 | MEDIUM | CAUTION | 2 | `scikit-bio` | AE1, TM3 |
| 32 | MEDIUM | CAUTION | 5 | `security/aws-secrets-rotation` | E1×4, PE3 |
| 32 | MEDIUM | CAUTION | 2 | `sqlmap` | PE3, YR4 |
| 32 | MEDIUM | CAUTION | 2 | `sqlmap-database-pentesting` | PE3, YR4 |
| 32 | MEDIUM | CAUTION | 4 | `star-history-chart` | AST4, E1, LP3, TT2 |
| 32 | MEDIUM | CAUTION | 2 | `terminal-opener` | AE1, LP3 |
| 32 | MEDIUM | CAUTION | 2 | `tokenization-sentencepiece` | AE1, PE2 |
| 32 | MEDIUM | CAUTION | 6 | `trtc-sdk-log-analysis` | E4×6 |
| 32 | MEDIUM | CAUTION | 4 | `twenty-crm` | PE3×3, E1 |
| 32 | MEDIUM | CAUTION | 9 | `x-apikey` | E1×7, SC2×2 |
| 32 | MEDIUM | CAUTION | 4 | `xss-html-injection` | E1×2, EA3, YR4 |
| 31 | MEDIUM | CAUTION | 2 | `agent-observability` | P6×2 |
| 31 | MEDIUM | CAUTION | 6 | `audiowaveform` | PE2×5, TM2 |
| 31 | MEDIUM | CAUTION | 4 | `aws-s3` | E5×3, TM1 |
| 31 | MEDIUM | CAUTION | 26 | `capacitor` | RP1×23, RA2×2, AE4 |
| 31 | MEDIUM | CAUTION | 3 | `code-taste` | PE3×3 |
| 31 | MEDIUM | CAUTION | 8 | `commitlint` | RP1×7, TM1 |
| 31 | MEDIUM | CAUTION | 5 | `dbos-golang` | E1×4, P3 |
| 31 | MEDIUM | CAUTION | 4 | `dbos-typescript` | E1×3, P3 |
| 31 | MEDIUM | CAUTION | 2 | `decision-navigator` | AR2×2 |
| 31 | MEDIUM | CAUTION | 3 | `gh-prloop` | EA1, RA2, TM1 |
| 31 | MEDIUM | CAUTION | 9 | `gptzero` | E1×8, AR2 |
| 31 | MEDIUM | CAUTION | 4 | `grype` | PE2×3, TM2 |
| 31 | MEDIUM | CAUTION | 2 | `hosted` | PE3×2 |
| 31 | MEDIUM | CAUTION | 4 | `hunt-deserialization` | E1×2, PE2, PE3 |
| 31 | MEDIUM | CAUTION | 2 | `k8s-manifest-generator` | PE3, TM4 |
| 31 | MEDIUM | CAUTION | 11 | `lefthook` | RP1×10, TM1 |
| 31 | MEDIUM | CAUTION | 6 | `litreview` | E1×3, EA2, LP3, OH3 |
| 31 | MEDIUM | CAUTION | 5 | `memory-forensics` | PE2×4, YR1 |
| 31 | MEDIUM | CAUTION | 6 | `mobilebox-cloud-phones` | AS3×3, EA2×2, E1 |
| 31 | MEDIUM | CAUTION | 2 | `model-architecture-torchtitan` | YR1×2 |
| 31 | MEDIUM | CAUTION | 5 | `morning-plant-pulse` | P9×2, AST7, EA2, LP3 |
| 31 | MEDIUM | CAUTION | 4 | `openscreen` | PE2×3, TM2 |
| 31 | MEDIUM | CAUTION | 3 | `post-training-miles` | RP1×2, PE5 |
| 31 | MEDIUM | CAUTION | 3 | `post-training-slime` | RP1×2, PE5 |
| 31 | MEDIUM | CAUTION | 2 | `product-manager-toolkit` | E4, LP3 |
| 31 | MEDIUM | CAUTION | 8 | `screenshot` | AST4×6, LP3, TT2 |
| 31 | MEDIUM | CAUTION | 2 | `swedish-mentor` | AR2×2 |
| 31 | MEDIUM | CAUTION | 2 | `threat-detection` | LP3, YR1 |
| 31 | MEDIUM | CAUTION | 4 | `vercel-deployments` | PE3×3, E1 |
| 31 | MEDIUM | CAUTION | 5 | `video-animatic` | AST4×3, LP3, TT2 |
| 30 | MEDIUM | CAUTION | 4 | `api-security-best-practices` | PE3×4 |
| 30 | MEDIUM | CAUTION | 2 | `apify-actorization` | AE1, E1 |
| 30 | MEDIUM | CAUTION | 2 | `atlas-ledger` | EA2, P1 |
| 30 | MEDIUM | CAUTION | 2 | `auri-core` | AE3, AS3 |
| 30 | MEDIUM | CAUTION | 5 | `aws-cognito` | PE3×5 |
| 30 | MEDIUM | CAUTION | 7 | `azd-deployment` | PE3×7 |
| 30 | MEDIUM | CAUTION | 16 | `azure-enterprise-infra-planner` | PE3×16 |
| 30 | MEDIUM | CAUTION | 3 | `benchling-integration` | PE3×3 |
| 30 | MEDIUM | CAUTION | 2 | `caprover` | PE4, RP1 |
| 30 | MEDIUM | CAUTION | 3 | `censys` | PE3×3 |
| 30 | MEDIUM | CAUTION | 3 | `configure` | EA1, P1, RA2 |
| 30 | MEDIUM | CAUTION | 4 | `copilot-sdk` | E1, EA1, EA2, MP2 |
| 30 | MEDIUM | CAUTION | 2 | `datadog` | PE4, RA2 |
| 30 | MEDIUM | CAUTION | 3 | `dbos-python` | E1×2, P3 |
| 30 | MEDIUM | CAUTION | 29 | `eas-app-stores` | RA2×16, RP1×12, E1 |
| 30 | MEDIUM | CAUTION | 6 | `figma-api` | PE3×6 |
| 30 | MEDIUM | CAUTION | 5 | `harvey-specter` | AS3×3, EA2, P4 |
| 30 | MEDIUM | CAUTION | 3 | `helm-chart-scaffolding` | E5, LP3, PE3 |
| 30 | MEDIUM | CAUTION | 3 | `hermes-agent` | RA2×2, RA1 |
| 30 | MEDIUM | CAUTION | 3 | `htmx` | P2×3 |
| 30 | MEDIUM | CAUTION | 4 | `jira-integration` | E1×2, RP1, TM1 |
| 30 | MEDIUM | CAUTION | 6 | `jwt-handler` | PE3×6 |
| 30 | MEDIUM | CAUTION | 3 | `monorepo-navigator` | LP3, RP1, TM1 |
| 30 | MEDIUM | CAUTION | 6 | `oauth2-oidc` | PE3×6 |
| 30 | MEDIUM | CAUTION | 6 | `ollama` | E1×2, PE2×2, RP1×2 |
| 30 | MEDIUM | CAUTION | 7 | `onekgpd` | AST7×6, LP1 |
| 30 | MEDIUM | CAUTION | 2 | `opa` | RA1, RP1 |
| 30 | MEDIUM | CAUTION | 8 | `plaid-fintech` | PE3×8 |
| 30 | MEDIUM | CAUTION | 3 | `postiz` | E1, PE3, RP1 |
| 30 | MEDIUM | CAUTION | 2 | `project-state-governor` | MP3×2 |
| 30 | MEDIUM | CAUTION | 2 | `re-create` | AR1×2 |
| 30 | MEDIUM | CAUTION | 3 | `regression-tester` | RP1×2, TM1 |
| 30 | MEDIUM | CAUTION | 3 | `remotion` | RP1×2, AS2 |
| 30 | MEDIUM | CAUTION | 2 | `stitch-mcp` | AS1, EA1 |
| 30 | MEDIUM | CAUTION | 2 | `unfreeze` | MP3×2 |
| 30 | MEDIUM | CAUTION | 4 | `webrouter-browser` | PE3×4 |
| 29 | MEDIUM | CAUTION | 7 | `agent-payment-x402` | E1×4, AS3×2, EA2 |
| 29 | MEDIUM | CAUTION | 5 | `antislop-prose-supreme` | E1×2, OH3×2, LP3 |
| 29 | MEDIUM | CAUTION | 4 | `azure-microsoft-playwright-testing-ts` | RP1×3, PE3 |
| 29 | MEDIUM | CAUTION | 4 | `cal-com` | E1×2, PE3, RP1 |
| 29 | MEDIUM | CAUTION | 1 | `cc-skill-strategic-compact` | AS1 |
| 29 | MEDIUM | CAUTION | 7 | `changelog-generator` | E1×4, AST4×2, LP3 |
| 29 | MEDIUM | CAUTION | 2 | `chromatic` | AR3, RP1 |
| 29 | MEDIUM | CAUTION | 8 | `clerk-production` | RP1×7, PE3 |
| 29 | MEDIUM | CAUTION | 4 | `discord` | RP1×3, P1 |
| 29 | MEDIUM | CAUTION | 4 | `figma` | RP1×3, PE3 |
| 29 | MEDIUM | CAUTION | 6 | `git-advanced-workflows` | TM1×6 |
| 29 | MEDIUM | CAUTION | 5 | `kubernetes-crd-storage-version-audit` | AS3×4, PE3 |
| 29 | MEDIUM | CAUTION | 3 | `leaflow` | PE3×2, P4 |
| 29 | MEDIUM | CAUTION | 2 | `mcp-config-guard` | AS2, RP1 |
| 29 | MEDIUM | CAUTION | 2 | `n8n-validation-expert` | EA4, MP3 |
| 29 | MEDIUM | CAUTION | 3 | `nginx` | PE2×2, TM2 |
| 29 | MEDIUM | CAUTION | 8 | `nmap-recon` | PE2×7, YR4 |
| 29 | MEDIUM | CAUTION | 3 | `passive-deal-screener` | AST7×2, AE1 |
| 29 | MEDIUM | CAUTION | 16 | `pdb-database` | E1×15, YR4 |
| 29 | MEDIUM | CAUTION | 2 | `plan-eng-review` | EA5, TR2 |
| 29 | MEDIUM | CAUTION | 4 | `pytdc` | AST7×2, EA2, PE3 |
| 29 | MEDIUM | CAUTION | 2 | `rclone` | PE2, PE3 |
| 29 | MEDIUM | CAUTION | 2 | `rowan` | AE4, P6 |
| 29 | MEDIUM | CAUTION | 2 | `scribiz` | AS1, RP1 |
| 29 | MEDIUM | CAUTION | 2 | `skill-judge` | AS3, RA1 |
| 29 | MEDIUM | CAUTION | 2 | `skill-recommender` | AS1, LP3 |
| 29 | MEDIUM | CAUTION | 5 | `smtp-penetration-testing` | PE2×4, YR4 |
| 29 | MEDIUM | CAUTION | 3 | `starship` | RA2×2, YR1 |
| 29 | MEDIUM | CAUTION | 3 | `terraform-provider-lock-platform-audit` | AS3×2, E2 |
| 29 | MEDIUM | CAUTION | 5 | `xlsx-official` | AST4×3, LP3, P4 |
| 28 | MEDIUM | CAUTION | 8 | `api-documentation-generator` | E1×7, PE3 |
| 28 | MEDIUM | CAUTION | 3 | `api-fuzzing-bug-bounty` | PE3×2, E1 |
| 28 | MEDIUM | CAUTION | 2 | `architecture-decision-records` | E4×2 |
| 28 | MEDIUM | CAUTION | 2 | `benchmark` | E1, EA5 |
| 28 | MEDIUM | CAUTION | 2 | `blender-motion-state-inspection` | AR2, EA2 |
| 28 | MEDIUM | CAUTION | 2 | `canary` | E1, EA5 |
| 28 | MEDIUM | CAUTION | 2 | `create-adr` | E4×2 |
| 28 | MEDIUM | CAUTION | 2 | `daily-production-report` | AR1, EA2 |
| 28 | MEDIUM | CAUTION | 2 | `deployment-procedures` | AR2, EA2 |
| 28 | MEDIUM | CAUTION | 2 | `drizzle-migration-conflict` | LP3, P6 |
| 28 | MEDIUM | CAUTION | 2 | `events` | E4×2 |
| 28 | MEDIUM | CAUTION | 44 | `hasdata` | E1×43, TM1 |
| 28 | MEDIUM | CAUTION | 4 | `hf-cloud-sagemaker-iam-preflight` | AST4×2, EA2, LP3 |
| 28 | MEDIUM | CAUTION | 2 | `huggingface-local-models` | E1, EA5 |
| 28 | MEDIUM | CAUTION | 8 | `hunt-brute-force` | E1×7, YR4 |
| 28 | MEDIUM | CAUTION | 8 | `hunt-grpc` | E1×7, YR4 |
| 28 | MEDIUM | CAUTION | 2 | `hyperswitch` | E1, SC2 |
| 28 | MEDIUM | CAUTION | 16 | `infisical` | PE3×16 |
| 28 | MEDIUM | CAUTION | 6 | `lint-and-validate` | RP1×4, AST4, LP3 |
| 28 | MEDIUM | CAUTION | 3 | `litellm` | E1, PE3, RP1 |
| 28 | MEDIUM | CAUTION | 3 | `liveblocks` | RP1×2, PE3 |
| 28 | MEDIUM | CAUTION | 3 | `markdown-writer` | E1×2, TM1 |
| 28 | MEDIUM | CAUTION | 2 | `meilisearch` | E1, SC2 |
| 28 | MEDIUM | CAUTION | 2 | `microsoft-foundry/models/deploy-model` | AS2, EA2 |
| 28 | MEDIUM | CAUTION | 3 | `n8n` | E1, PE3, RP1 |
| 28 | MEDIUM | CAUTION | 2 | `notion-knowledge-capture` | E4×2 |
| 28 | MEDIUM | CAUTION | 3 | `pentest-checklist` | PE2×2, YR4 |
| 28 | MEDIUM | CAUTION | 4 | `phylogenetics` | AST4×2, EA2, LP3 |
| 28 | MEDIUM | CAUTION | 2 | `routerbase-gateway` | E1, SC2 |
| 28 | MEDIUM | CAUTION | 3 | `semantic-release` | RP1×2, PE3 |
| 28 | MEDIUM | CAUTION | 4 | `senior-computer-vision` | AST10×2, AE4, LP3 |
| 28 | MEDIUM | CAUTION | 2 | `source-audit` | AR2, LP3 |
| 28 | MEDIUM | CAUTION | 2 | `sync-lipsync` | AS2, E1 |
| 28 | MEDIUM | CAUTION | 2 | `telegram-channel-ads` | AR2, EA2 |
| 28 | MEDIUM | CAUTION | 2 | `treatment-plans` | LP3, RA1 |
| 28 | MEDIUM | CAUTION | 4 | `unified-ai-gateway` | RP1×3, PE3 |
| 28 | MEDIUM | CAUTION | 99 | `vercel-vgpu` | RP1×97, AE4, EA1 |
| 27 | MEDIUM | CAUTION | 12 | `app-builder` | RP1×11, PE3 |
| 27 | MEDIUM | CAUTION | 2 | `aws-sns` | E1, P3 |
| 27 | MEDIUM | CAUTION | 2 | `bash-linux` | E1, TM1 |
| 27 | MEDIUM | CAUTION | 2 | `bump-tools-mcp` | EA2, YR4 |
| 27 | MEDIUM | CAUTION | 8 | `ci-cd-and-automation` | RP1×7, PE3 |
| 27 | MEDIUM | CAUTION | 2 | `click` | EA2, YR1 |
| 27 | MEDIUM | CAUTION | 2 | `customer-success-manager` | AR2, LP3 |
| 27 | MEDIUM | CAUTION | 2 | `delegation` | AR2, EA2 |
| 27 | MEDIUM | CAUTION | 1 | `diagnosing-bugs` | P6 |
| 27 | MEDIUM | CAUTION | 2 | `gdpr-data-handling` | AR3, EA2 |
| 27 | MEDIUM | CAUTION | 3 | `glance` | E1, PE3, RP1 |
| 27 | MEDIUM | CAUTION | 2 | `golang` | PE2, PE3 |
| 27 | MEDIUM | CAUTION | 2 | `interview-system-designer` | AR2, LP3 |
| 27 | MEDIUM | CAUTION | 6 | `kling-ai` | AS3×3, EA2×3 |
| 27 | MEDIUM | CAUTION | 4 | `linear` | E1×3, PE3 |
| 27 | MEDIUM | CAUTION | 3 | `mcp-client` | RP1×2, P3 |
| 27 | MEDIUM | CAUTION | 2 | `ncats-arax` | AST7, LP1 |
| 27 | MEDIUM | CAUTION | 12 | `pagerduty` | E1×11, PE3 |
| 27 | MEDIUM | CAUTION | 2 | `patent` | AR2, LP3 |
| 27 | MEDIUM | CAUTION | 2 | `plugin-forge` | LP3, MP3 |
| 27 | MEDIUM | CAUTION | 1 | `post-training-grpo-rl-training` | AST1 |
| 27 | MEDIUM | CAUTION | 9 | `prisma-patterns` | RP1×8, PE3 |
| 27 | MEDIUM | CAUTION | 2 | `pulse` | AR2, LP3 |
| 27 | MEDIUM | CAUTION | 2 | `quarkus-verification` | AR2, RP1 |
| 27 | MEDIUM | CAUTION | 2 | `resend` | AR2, RP1 |
| 27 | MEDIUM | CAUTION | 2 | `salesforce` | E1, TM1 |
| 27 | MEDIUM | CAUTION | 3 | `scarf-single-cell` | EA3, PE3, RA2 |
| 27 | MEDIUM | CAUTION | 2 | `scrum-master` | AR2, LP3 |
| 27 | MEDIUM | CAUTION | 2 | `security-scanning-security-sast` | EA2, TM1 |
| 27 | MEDIUM | CAUTION | 2 | `shipping-and-launch` | AR2, RP1 |
| 27 | MEDIUM | CAUTION | 15 | `solidity` | RP1×14, PE3 |
| 27 | MEDIUM | CAUTION | 9 | `systemd-services` | RA2×7, OH3, PE2 |
| 27 | MEDIUM | CAUTION | 4 | `task-execution-engine` | TT2×2, EA2, LP3 |
| 27 | MEDIUM | CAUTION | 2 | `vibe-voice` | PE5, RP1 |
| 27 | MEDIUM | CAUTION | 2 | `worktree-cleaner` | AR2, EA2 |
| 27 | MEDIUM | CAUTION | 5 | `xero-accounting` | E1×4, PE3 |
| 26 | MEDIUM | CAUTION | 2 | `agent-skill-security-audit` | RP1, YR4 |
| 26 | MEDIUM | CAUTION | 2 | `ai-wrapper-product` | AR1×2 |
| 26 | MEDIUM | CAUTION | 2 | `azure-communication-common-java` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `azure-monitor-opentelemetry-exporter-java` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `azure-speech-to-text-rest-py` | PE3×2 |
| 26 | MEDIUM | CAUTION | 3 | `comment-to-dm-cta` | E1×2, PE3 |
| 26 | MEDIUM | CAUTION | 4 | `conductor-setup` | PE3×4 |
| 26 | MEDIUM | CAUTION | 9 | `cred-omega` | PE3×9 |
| 26 | MEDIUM | CAUTION | 170 | `database-lookup` | E1×169, PE3 |
| 26 | MEDIUM | CAUTION | 2 | `dealport-us-company-filings` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `diagnosing-superpowers` | AR2, E1 |
| 26 | MEDIUM | CAUTION | 5 | `discord-bot-architect` | PE3×5 |
| 26 | MEDIUM | CAUTION | 4 | `env-manager` | PE3×4 |
| 26 | MEDIUM | CAUTION | 2 | `explorable-labs` | AS2, E1 |
| 26 | MEDIUM | CAUTION | 2 | `facebook-marketing` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `famulor-skill` | PE3×2 |
| 26 | MEDIUM | CAUTION | 3 | `firebase-app-platform` | PE3×3 |
| 26 | MEDIUM | CAUTION | 24 | `firebase-basics` | RP1×14, AS3×10 |
| 26 | MEDIUM | CAUTION | 2 | `gcp-secret-manager` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `gdpr-dsgvo-expert` | LP3, PE3 |
| 26 | MEDIUM | CAUTION | 2 | `github-presence` | P2×2 |
| 26 | MEDIUM | CAUTION | 2 | `google-cloud-auth` | PE3×2 |
| 26 | MEDIUM | CAUTION | 4 | `graphql-yoga` | E1, RP1, SSRF2, TM3 |
| 26 | MEDIUM | CAUTION | 5 | `hugging-face-evaluation` | PE3×5 |
| 26 | MEDIUM | CAUTION | 3 | `huggingface-spaces` | AR2, E1, SC2 |
| 26 | MEDIUM | CAUTION | 3 | `hunt-ato` | E1×2, YR4 |
| 26 | MEDIUM | CAUTION | 3 | `hunt-saml` | PE3×3 |
| 26 | MEDIUM | CAUTION | 2 | `keycloak` | PE3×2 |
| 26 | MEDIUM | CAUTION | 5 | `kubestellar-console` | PE3×5 |
| 26 | MEDIUM | CAUTION | 20 | `longbridge-research` | P9×15, EA3×4, OH3 |
| 26 | MEDIUM | CAUTION | 2 | `mmx-cli` | EA2, PE3 |
| 26 | MEDIUM | CAUTION | 2 | `motherduck` | PE3×2 |
| 26 | MEDIUM | CAUTION | 8 | `protobuf` | RP1×6, OH3, PE2 |
| 26 | MEDIUM | CAUTION | 2 | `riglint` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `sops-encryption` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `tamarind` | E1, TM1 |
| 26 | MEDIUM | CAUTION | 9 | `universal-scraping-architect` | SC1×4, EA2×2, SC4×2, LP3 |
| 26 | MEDIUM | CAUTION | 2 | `vcrpy` | E1, TM1 |
| 26 | MEDIUM | CAUTION | 11 | `vercel-cli-with-tokens` | PE3×11 |
| 26 | MEDIUM | CAUTION | 2 | `vercel-deploy` | LP3, PE3 |
| 26 | MEDIUM | CAUTION | 2 | `voice-ai-engine-development` | PE3×2 |
| 26 | MEDIUM | CAUTION | 2 | `wizard` | LP3, PE3 |
| 26 | MEDIUM | CAUTION | 3 | `zoho` | E1×2, PE3 |
| 25 | MEDIUM | CAUTION | 2 | `agents-llamaindex` | E1, MP3 |
| 25 | MEDIUM | CAUTION | 1 | `algorithmic-art` | AE1 |
| 25 | MEDIUM | CAUTION | 1 | `api-test-suite-builder` | AE1 |
| 25 | MEDIUM | CAUTION | 3 | `authjs` | RP1×2, PE3 |
| 25 | MEDIUM | CAUTION | 2 | `azure-resource-visualizer` | EA2, PE3 |
| 25 | MEDIUM | CAUTION | 4 | `brightdata-local-search` | E1×3, PE3 |
| 25 | MEDIUM | CAUTION | 2 | `broken-authentication` | EA2, YR4 |
| 25 | MEDIUM | CAUTION | 2 | `burpsuite-project-parser` | MP2, YR4 |
| 25 | MEDIUM | CAUTION | 1 | `cellxgene-census` | AE1 |
| 25 | MEDIUM | CAUTION | 1 | `claude-md-improver` | AE1 |
| 25 | MEDIUM | CAUTION | 1 | `comprehensive-review-pr-enhance` | AE1 |
| 25 | MEDIUM | CAUTION | 2 | `conductor-revert` | TM1×2 |
| 25 | MEDIUM | CAUTION | 14 | `expo-app-clip` | RP1×9, RA2×5 |
| 25 | MEDIUM | CAUTION | 1 | `figmamcp` | AE1 |
| 25 | MEDIUM | CAUTION | 3 | `firmware-analyst` | PE2×2, PE3 |
| 25 | MEDIUM | CAUTION | 2 | `gdocs-agent-memory` | EA2, PE3 |
| 25 | MEDIUM | CAUTION | 2 | `git-archive-attribute-verification` | AS3, E2 |
| 25 | MEDIUM | CAUTION | 2 | `git-name-status-path-parsing` | AS3, E2 |
| 25 | MEDIUM | CAUTION | 1 | `google-cloud-networking-observability` | AE1 |
| 25 | MEDIUM | CAUTION | 2 | `hunt-jwt-crypto` | EA2, YR4 |
| 25 | MEDIUM | CAUTION | 2 | `istio` | PE2, TM2 |
| 25 | MEDIUM | CAUTION | 4 | `keystonejs` | RP1×2, E1, PE2 |
| 25 | MEDIUM | CAUTION | 2 | `livekit` | PE3, RP1 |
| 25 | MEDIUM | CAUTION | 1 | `logic-review` | AE1 |
| 25 | MEDIUM | CAUTION | 1 | `model-architecture-rwkv` | SC10 |
| 25 | MEDIUM | CAUTION | 3 | `model-authoring` | EA3×2, MP3 |
| 25 | MEDIUM | CAUTION | 1 | `modular-decomposition` | AE1 |
| 25 | MEDIUM | CAUTION | 2 | `northflank` | TM1, TM3 |
| 25 | MEDIUM | CAUTION | 2 | `opensource-pipeline` | EA2, PE3 |
| 25 | MEDIUM | CAUTION | 1 | `parallel-web` | AE1 |
| 25 | MEDIUM | CAUTION | 4 | `pdf-processing-pro` | PE2×2, LP3, OH3 |
| 25 | MEDIUM | CAUTION | 1 | `power-user-cultivation` | AE1 |
| 25 | MEDIUM | CAUTION | 2 | `red-team-tactics` | PE2, TM2 |
| 25 | MEDIUM | CAUTION | 1 | `scroll-film` | AE1 |
| 25 | MEDIUM | CAUTION | 1 | `session-report` | AE1 |
| 25 | MEDIUM | CAUTION | 2 | `shellcheck-configuration` | PE2, TM2 |
| 25 | MEDIUM | CAUTION | 2 | `software-factory` | PE3, RP1 |
| 25 | MEDIUM | CAUTION | 2 | `subfinder` | PE3, RP1 |
| 25 | MEDIUM | CAUTION | 1 | `tdd-workflows-tdd-green` | AE1 |
| 25 | MEDIUM | CAUTION | 1 | `textured-gradients` | AE1 |
| 25 | MEDIUM | CAUTION | 2 | `uptime-monitoring` | AR3, RP1 |
| 25 | MEDIUM | CAUTION | 2 | `usage-based-pricing` | AR2, E1 |
| 25 | MEDIUM | CAUTION | 6 | `wikivectors` | E1×4, EA2, RP1 |
| 24 | MEDIUM | CAUTION | 11 | `atlas-cloud-media` | E1×9, EA2, PE2 |
| 24 | MEDIUM | CAUTION | 2 | `burp-suite` | TR2, YR4 |
| 24 | MEDIUM | CAUTION | 3 | `clinical-research` | AE4, LP3, RA2 |
| 24 | MEDIUM | CAUTION | 2 | `contentful` | PE3, RP1 |
| 24 | MEDIUM | CAUTION | 1 | `deeptools` | LP1 |
| 24 | MEDIUM | CAUTION | 4 | `doc` | AST4, E2, LP3, PE2 |
| 24 | MEDIUM | CAUTION | 8 | `docker-helper` | TM1×5, PE3, RP1, TM2 |
| 24 | MEDIUM | CAUTION | 14 | `fail2ban` | PE2×12, RA2×2 |
| 24 | MEDIUM | CAUTION | 1 | `genomic-coordinates` | LP1 |
| 24 | MEDIUM | CAUTION | 2 | `git-workflow` | RP1, TM1 |
| 24 | MEDIUM | CAUTION | 2 | `gpu-kubernetes-operations` | TM4×2 |
| 24 | MEDIUM | CAUTION | 2 | `humanize-chinese` | P6, TR1 |
| 24 | MEDIUM | CAUTION | 4 | `inference-serving-vllm` | RP1×2, E1, PE2 |
| 24 | MEDIUM | CAUTION | 13 | `instagram` | SC1×5, SC4×4, E1×3, LP3 |
| 24 | MEDIUM | CAUTION | 1 | `iso-standards-readiness` | LP1 |
| 24 | MEDIUM | CAUTION | 3 | `kibana` | E1×2, PE3 |
| 24 | MEDIUM | CAUTION | 4 | `linkdigest-social-link-reader` | E1×2, EA2, EA4 |
| 24 | MEDIUM | CAUTION | 2 | `logic-fix-all` | EA2, TM1 |
| 24 | MEDIUM | CAUTION | 2 | `md-review` | LP3, P2 |
| 24 | MEDIUM | CAUTION | 1 | `pathogen-variant-surveillance` | LP1 |
| 24 | MEDIUM | CAUTION | 2 | `premium-web-design` | OH1×2 |
| 24 | MEDIUM | CAUTION | 1 | `shap` | LP1 |
| 24 | MEDIUM | CAUTION | 2 | `ste-writing` | LP3, PE3 |
| 24 | MEDIUM | CAUTION | 4 | `tensorflow` | E1×2, RP1, SSRF2 |
| 24 | MEDIUM | CAUTION | 9 | `tiktok-video-lower-thirds` | RP1×7, AS3×2 |
| 24 | MEDIUM | CAUTION | 2 | `web-accessibility` | P2, RP1 |
| 23 | MEDIUM | CAUTION | 2 | `adonisjs` | E1, PE3 |
| 23 | MEDIUM | CAUTION | 3 | `ci-cd-pipeline-builder` | EA2, LP3, TT2 |
| 23 | MEDIUM | CAUTION | 3 | `clearstream-sec-edgar-xbrl` | E1×2, TM1 |
| 23 | MEDIUM | CAUTION | 3 | `docs-as-marketing` | E1×2, PE3 |
| 23 | MEDIUM | CAUTION | 5 | `electron-development` | RA2×3, RP1×2 |
| 23 | MEDIUM | CAUTION | 10 | `expo-module` | RP1×8, RA2×2 |
| 23 | MEDIUM | CAUTION | 2 | `fastapi-templates` | PE3×2 |
| 23 | MEDIUM | CAUTION | 20 | `fedora-hyprland-installer` | PE2×16, RA2×4 |
| 23 | MEDIUM | CAUTION | 5 | `ffuf` | E1×3, OH3, PE2 |
| 23 | MEDIUM | CAUTION | 5 | `frontend-slides-frontend-slides` | RP1×3, EA2×2 |
| 23 | MEDIUM | CAUTION | 2 | `git-workflow-and-versioning` | RP1, TM1 |
| 23 | MEDIUM | CAUTION | 4 | `github-actions-creator` | RP1×2, EA2, PE1 |
| 23 | MEDIUM | CAUTION | 2 | `hydra` | E1, YR4 |
| 23 | MEDIUM | CAUTION | 2 | `landing-page-generator` | LP3, OH1 |
| 23 | MEDIUM | CAUTION | 2 | `llm-application-dev-prompt-optimize` | AR2, EA3 |
| 23 | MEDIUM | CAUTION | 5 | `makepad-deployment` | RA2×3, PE2×2 |
| 23 | MEDIUM | CAUTION | 2 | `new-api` | E1, PE3 |
| 23 | MEDIUM | CAUTION | 9 | `render` | EA2×5, E1×4 |
| 23 | MEDIUM | CAUTION | 5 | `seog` | E1×3, EA2, RP1 |
| 23 | MEDIUM | CAUTION | 4 | `taasky` | AS3×2, EA2×2 |
| 23 | MEDIUM | CAUTION | 2 | `youtube-seo` | OH1, RP1 |
| 22 | MEDIUM | CAUTION | 2 | `act` | PE3×2 |
| 22 | MEDIUM | CAUTION | 2 | `airflow` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `amqplib` | P3 |
| 22 | MEDIUM | CAUTION | 1 | `appwrite` | PE4 |
| 22 | MEDIUM | CAUTION | 2 | `azure-monitor-query-java` | E1, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `azure-search-nav` | PE3 |
| 22 | MEDIUM | CAUTION | 1 | `azure-servicebus-ts` | P3 |
| 22 | MEDIUM | CAUTION | 1 | `basecamp-automation` | P3 |
| 22 | MEDIUM | CAUTION | 1 | `bb-methodology` | SSRF1 |
| 22 | MEDIUM | CAUTION | 2 | `bitbucket` | E1, PE3 |
| 22 | MEDIUM | CAUTION | 2 | `bruno` | PE3×2 |
| 22 | MEDIUM | CAUTION | 2 | `burp-suite-testing` | PE3×2 |
| 22 | MEDIUM | CAUTION | 4 | `claude-monitor` | AST4×3, LP3 |
| 22 | MEDIUM | CAUTION | 7 | `cloudflare-ai` | E1×4, RP1×3 |
| 22 | MEDIUM | CAUTION | 1 | `code-review-gate` | MP3 |
| 22 | MEDIUM | CAUTION | 1 | `complexity-killer` | EA5 |
| 22 | MEDIUM | CAUTION | 8 | `database-backups` | E5×4, PE2×4 |
| 22 | MEDIUM | CAUTION | 1 | `deepapi` | RA1 |
| 22 | MEDIUM | CAUTION | 1 | `design-taste` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `diagram` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `distributed-training-ray-train` | PE3 |
| 22 | MEDIUM | CAUTION | 2 | `django-security` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `document-generate` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `document-release` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `doubt-driven-development` | EA5 |
| 22 | MEDIUM | CAUTION | 10 | `eas-hosting` | RP1×6, E1×4 |
| 22 | MEDIUM | CAUTION | 1 | `eval-plan` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `faf-expert` | EA5 |
| 22 | MEDIUM | CAUTION | 2 | `fastapi-patterns` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `fff-nvim` | SC2 |
| 22 | MEDIUM | CAUTION | 1 | `find-community` | SC2 |
| 22 | MEDIUM | CAUTION | 2 | `flutter` | E1, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `gemini-api-integration` | AR3 |
| 22 | MEDIUM | CAUTION | 4 | `gh-fix-ci` | AST4×3, LP3 |
| 22 | MEDIUM | CAUTION | 2 | `github-actions-templates` | PE3×2 |
| 22 | MEDIUM | CAUTION | 2 | `gobuster` | PE2, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `hasdata-cli` | RA1 |
| 22 | MEDIUM | CAUTION | 1 | `health` | EA5 |
| 22 | MEDIUM | CAUTION | 2 | `hugging-science` | LP3, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `hugo` | SC2 |
| 22 | MEDIUM | CAUTION | 1 | `hunt-ssti` | SSRF1 |
| 22 | MEDIUM | CAUTION | 1 | `ios-clean` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `ios-design-review` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `ios-fix` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `ios-sync` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `land-and-deploy` | EA5 |
| 22 | MEDIUM | CAUTION | 2 | `laravel-security-audit` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `lead-intelligence` | AR3 |
| 22 | MEDIUM | CAUTION | 4 | `lumify-odds` | EA2×2, RP1×2 |
| 22 | MEDIUM | CAUTION | 11 | `medusa` | RP1×8, E1×3 |
| 22 | MEDIUM | CAUTION | 1 | `merge-queue` | EA5 |
| 22 | MEDIUM | CAUTION | 2 | `mtls-configuration` | EA2, TM4 |
| 22 | MEDIUM | CAUTION | 1 | `n8n-mcp-tools-expert` | MP3 |
| 22 | MEDIUM | CAUTION | 2 | `n8n-self-host` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `n8n-workflow-patterns` | P3 |
| 22 | MEDIUM | CAUTION | 1 | `nextflow` | RA1 |
| 22 | MEDIUM | CAUTION | 6 | `nixpacks` | RP1×4, PE2×2 |
| 22 | MEDIUM | CAUTION | 2 | `odoo-docker-deployment` | PE3×2 |
| 22 | MEDIUM | CAUTION | 2 | `openshorts-local-clip-pipeline` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `ora` | P3 |
| 22 | MEDIUM | CAUTION | 1 | `pair-agent` | EA5 |
| 22 | MEDIUM | CAUTION | 2 | `paper-2-web` | PE2, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `polis-protocol` | EA5 |
| 22 | MEDIUM | CAUTION | 3 | `polis-protocol-a-self-optimizing-city-of-agents` | AS3, EA2, RP1 |
| 22 | MEDIUM | CAUTION | 2 | `porter` | PE3, RP1 |
| 22 | MEDIUM | CAUTION | 2 | `pydantic` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `rabbitmq` | P3 |
| 22 | MEDIUM | CAUTION | 2 | `readonly-sql-guard` | PE3×2 |
| 22 | MEDIUM | CAUTION | 1 | `report-writing` | SSRF1 |
| 22 | MEDIUM | CAUTION | 18 | `reverse-any-video` | RP1×16, RA2×2 |
| 22 | MEDIUM | CAUTION | 2 | `senior-architect` | LP3, PE3 |
| 22 | MEDIUM | CAUTION | 2 | `senior-fullstack` | LP3, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `seo-roast` | SC2 |
| 22 | MEDIUM | CAUTION | 1 | `signoz` | SC2 |
| 22 | MEDIUM | CAUTION | 1 | `skill-security-audit` | RA1 |
| 22 | MEDIUM | CAUTION | 1 | `skillify` | EA5 |
| 22 | MEDIUM | CAUTION | 1 | `slack-automation` | P3 |
| 22 | MEDIUM | CAUTION | 1 | `ssrf-detection` | SSRF1 |
| 22 | MEDIUM | CAUTION | 5 | `stage-launch` | E1×4, LP3 |
| 22 | MEDIUM | CAUTION | 1 | `test-audit` | EA5 |
| 22 | MEDIUM | CAUTION | 3 | `test-harness` | AS3, EA2, RP1 |
| 22 | MEDIUM | CAUTION | 2 | `tiledbvcf` | E1, PE3 |
| 22 | MEDIUM | CAUTION | 1 | `traefik` | PE4 |
| 22 | MEDIUM | CAUTION | 1 | `uiverify-triage-visual-changes` | AS2 |
| 22 | MEDIUM | CAUTION | 2 | `vibe-coding` | PE3, RP1 |
| 22 | MEDIUM | CAUTION | 5 | `video-conform` | AST4×4, LP3 |
| 22 | MEDIUM | CAUTION | 4 | `web-glassmorphism` | AS3×2, RP1×2 |
| 22 | MEDIUM | CAUTION | 1 | `worktable-mcp` | P3 |
| 21 | MEDIUM | CAUTION | 4 | `agent-regression-evals` | AE4×3, LP3 |
| 21 | MEDIUM | CAUTION | 4 | `agentic-test-audit` | EA2×2, RP1×2 |
| 21 | MEDIUM | CAUTION | 4 | `amass` | RP1×2, E1, EA3 |
| 21 | MEDIUM | CAUTION | 1 | `analyze-project` | AR2 |
| 21 | MEDIUM | CAUTION | 1 | `astra-edl-to-resolve-premiere` | RA1 |
| 21 | MEDIUM | CAUTION | 1 | `bats-testing-patterns` | TM1 |
| 21 | MEDIUM | CAUTION | 3 | `blender-supreme` | AS3, LP3, RP1 |
| 21 | MEDIUM | CAUTION | 1 | `blitz-copy` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `boring-marketing-content-atomizer` | AR2 |
| 21 | MEDIUM | CAUTION | 1 | `brooks-harness` | RA1 |
| 21 | MEDIUM | CAUTION | 1 | `brooks-review` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `browser-act` | RA1 |
| 21 | MEDIUM | CAUTION | 1 | `bulletmind` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `claude-win11-speckit-update-skill` | RA1 |
| 21 | MEDIUM | CAUTION | 11 | `cline` | EA2×10, RP1 |
| 21 | MEDIUM | CAUTION | 2 | `code-simplification` | EA3, RA1 |
| 21 | MEDIUM | CAUTION | 1 | `create-plugin` | RA1 |
| 21 | MEDIUM | CAUTION | 117 | `csv-manual-export` | AS3×116, EA2 |
| 21 | MEDIUM | CAUTION | 1 | `database-cloud-optimization-cost-optimize` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `design-md` | P6 |
| 21 | MEDIUM | CAUTION | 2 | `design-to-code` | PE3, SC1 |
| 21 | MEDIUM | CAUTION | 1 | `devil` | P6 |
| 21 | MEDIUM | CAUTION | 13 | `docker-management` | RP1×12, PE2 |
| 21 | MEDIUM | CAUTION | 5 | `editorial-academic-slides` | AS3×4, EA2 |
| 21 | MEDIUM | CAUTION | 1 | `emails` | AR2 |
| 21 | MEDIUM | CAUTION | 1 | `emil-ui-prototype` | AR2 |
| 21 | MEDIUM | CAUTION | 2 | `fastlane` | EA3, PE3 |
| 21 | MEDIUM | CAUTION | 2 | `formbricks` | E1, PE3 |
| 21 | MEDIUM | CAUTION | 1 | `function-calling` | E4 |
| 21 | MEDIUM | CAUTION | 1 | `gdb-cli` | YR1 |
| 21 | MEDIUM | CAUTION | 4 | `gridpin-offline-geocoding` | AS3×3, EA2 |
| 21 | MEDIUM | CAUTION | 1 | `growth-log` | RA1 |
| 21 | MEDIUM | CAUTION | 2 | `hasura` | E1, PE3 |
| 21 | MEDIUM | CAUTION | 1 | `hig-components-menus` | P6 |
| 21 | MEDIUM | CAUTION | 2 | `hig-foundations` | OH3, P2 |
| 21 | MEDIUM | CAUTION | 1 | `ida-reverse` | YR1 |
| 21 | MEDIUM | CAUTION | 2 | `javascript-typescript-typescript-scaffold` | PE3, TM3 |
| 21 | MEDIUM | CAUTION | 117 | `json-schema-manual` | AS3×116, EA2 |
| 21 | MEDIUM | CAUTION | 1 | `keyword-extractor` | P6 |
| 21 | MEDIUM | CAUTION | 4 | `kling-ai-generate-audio` | EA2×3, AS3 |
| 21 | MEDIUM | CAUTION | 4 | `kling-ai-generate-image` | EA2×3, AS3 |
| 21 | MEDIUM | CAUTION | 7 | `kling-ai-generate-video` | EA2×6, AS3 |
| 21 | MEDIUM | CAUTION | 1 | `lemmaly` | RA1 |
| 21 | MEDIUM | CAUTION | 1 | `manifest` | AS1 |
| 21 | MEDIUM | CAUTION | 1 | `mechanistic-interpretability-transformer-lens` | YR1 |
| 21 | MEDIUM | CAUTION | 2 | `metabase` | E1, PE3 |
| 21 | MEDIUM | CAUTION | 1 | `microsoft-teams-automation` | E4 |
| 21 | MEDIUM | CAUTION | 1 | `multimodal-clip` | YR1 |
| 21 | MEDIUM | CAUTION | 1 | `n8n-binary-and-data` | E4 |
| 21 | MEDIUM | CAUTION | 117 | `notion-manual-import` | AS3×116, EA2 |
| 21 | MEDIUM | CAUTION | 1 | `obs-studio` | AR2 |
| 21 | MEDIUM | CAUTION | 5 | `oci-image-platform-audit` | AS3×4, RP1 |
| 21 | MEDIUM | CAUTION | 6 | `offline-ai-toolkit` | E1×4, SSRF2×2 |
| 21 | MEDIUM | CAUTION | 1 | `openspec` | RA1 |
| 21 | MEDIUM | CAUTION | 1 | `paywall-upgrade-cro` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `paywalls` | P6 |
| 21 | MEDIUM | CAUTION | 4 | `playwright` | RP1×3, AS3 |
| 21 | MEDIUM | CAUTION | 1 | `pre-release-review` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `pricewin-travel-search` | P6 |
| 21 | MEDIUM | CAUTION | 3 | `product-decision-agent` | AST3×2, LP3 |
| 21 | MEDIUM | CAUTION | 1 | `professional-proofreader` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `prompt-engineering-dspy` | YR1 |
| 21 | MEDIUM | CAUTION | 1 | `quit-sponsor` | AR2 |
| 21 | MEDIUM | CAUTION | 1 | `render-reel` | AR2 |
| 21 | MEDIUM | CAUTION | 1 | `resume-version-manager` | RA1 |
| 21 | MEDIUM | CAUTION | 1 | `security-guidance` | AS1 |
| 21 | MEDIUM | CAUTION | 1 | `siege` | AR2 |
| 21 | MEDIUM | CAUTION | 3 | `skill-porter` | AST3×2, LP3 |
| 21 | MEDIUM | CAUTION | 2 | `smart-voice` | AR2, EA2 |
| 21 | MEDIUM | CAUTION | 4 | `spec-driven-development` | AS3×3, EA2 |
| 21 | MEDIUM | CAUTION | 117 | `spreadsheet-manual-build` | AS3×116, EA2 |
| 21 | MEDIUM | CAUTION | 1 | `startup-design` | P6 |
| 21 | MEDIUM | CAUTION | 1 | `the-jury` | AR2 |
| 21 | MEDIUM | CAUTION | 1 | `time-ledger` | AR2 |
| 21 | MEDIUM | CAUTION | 4 | `upstash-qstash` | E1×2, RA2, SSRF2 |
| 21 | MEDIUM | CAUTION | 5 | `watch-igaming` | AE4×4, PE2 |
| 21 | MEDIUM | CAUTION | 3 | `windsurf-rules` | EA2, MP1, RA2 |
| 20 | LOW | SAFE | 1 | `access-review` | MP3 |
| 20 | LOW | SAFE | 4 | `agent-orchestrator` | AST4, LP3, SC1, SC4 |
| 20 | LOW | SAFE | 1 | `agenttrace-session-audit` | MP3 |
| 20 | LOW | SAFE | 1 | `architecture` | MP3 |
| 20 | LOW | SAFE | 1 | `ask-matt` | MP3 |
| 20 | LOW | SAFE | 1 | `audit-context-building` | MP3 |
| 20 | LOW | SAFE | 1 | `azure-resource-lookup` | OH1 |
| 20 | LOW | SAFE | 1 | `bebee-jobs-salaries` | YR4 |
| 20 | LOW | SAFE | 5 | `boring-marketing-ai-search` | E1×2, EA3×2, EA2 |
| 20 | LOW | SAFE | 1 | `boring-marketing-direct-response-copy` | AR2 |
| 20 | LOW | SAFE | 1 | `boring-marketing-positioning-angles` | AR2 |
| 20 | LOW | SAFE | 1 | `c-pro` | MP3 |
| 20 | LOW | SAFE | 3 | `capacity-planner` | AE4×2, LP3 |
| 20 | LOW | SAFE | 5 | `capture` | EA2×4, LP3 |
| 20 | LOW | CAUTION | 1 | `click-path-audit` | MP3 |
| 20 | LOW | SAFE | 1 | `cloud-run-basics` | YR4 |
| 20 | LOW | SAFE | 11 | `cloudflare-pages` | RP1×9, E1×2 |
| 20 | LOW | CAUTION | 24 | `cloudflare-workers` | RP1×22, E1×2 |
| 20 | LOW | SAFE | 3 | `create-canvas` | EA2×2, MP2 |
| 20 | LOW | SAFE | 2 | `cro-advisor` | AR2, LP3 |
| 20 | LOW | SAFE | 1 | `curviate-profile` | AR2 |
| 20 | LOW | SAFE | 1 | `curviate-search` | AR2 |
| 20 | LOW | SAFE | 1 | `docs-writer` | MP3 |
| 20 | LOW | SAFE | 2 | `e2b` | E1, PE3 |
| 20 | LOW | CAUTION | 3 | `firecrawl` | E1, RP1, TM3 |
| 20 | LOW | SAFE | 1 | `founder-coach` | MP3 |
| 20 | LOW | SAFE | 1 | `free-tier-strategy` | AR2 |
| 20 | LOW | CAUTION | 4 | `ghost-record` | RP1×3, LP3 |
| 20 | LOW | SAFE | 1 | `guest-post-price-check` | AR2 |
| 20 | LOW | SAFE | 4 | `hindsight` | RP1×3, OH3 |
| 20 | LOW | SAFE | 2 | `huggingface-zerogpu` | AR2, SC2 |
| 20 | LOW | SAFE | 3 | `hunt-race-condition` | E1, EA2, PE2 |
| 20 | LOW | SAFE | 1 | `hyperframes-registry` | AR2 |
| 20 | LOW | SAFE | 1 | `incident-response-incident-response` | MP3 |
| 20 | LOW | SAFE | 5 | `latchbio-integration` | AST7×3, EA2, EA4 |
| 20 | LOW | SAFE | 1 | `linkedin-profile-optimizer` | MP3 |
| 20 | LOW | SAFE | 4 | `llamafile` | E1×2, SSRF2×2 |
| 20 | LOW | SAFE | 1 | `ma-playbook` | AR2 |
| 20 | LOW | SAFE | 3 | `mageck` | AST4×2, LP3 |
| 20 | LOW | SAFE | 1 | `merge` | MP3 |
| 20 | LOW | SAFE | 18 | `mobile-release` | RA2×17, LP3 |
| 20 | LOW | SAFE | 16 | `mysql` | PE2×15, RA2 |
| 20 | LOW | SAFE | 1 | `naming-analyzer` | MP3 |
| 20 | LOW | SAFE | 1 | `neon-postgres-branches` | MP3 |
| 20 | LOW | SAFE | 4 | `nextjs-on-cloudflare` | RP1×3, AS3 |
| 20 | LOW | SAFE | 1 | `noosphere` | YR4 |
| 20 | LOW | SAFE | 1 | `notification-system` | YR4 |
| 20 | LOW | SAFE | 4 | `nx-ci-monitor` | EA2×3, RP1 |
| 20 | LOW | CAUTION | 1 | `personal-tool-builder` | MP3 |
| 20 | LOW | CAUTION | 6 | `playwright-e2e-builder` | RP1×5, OH3 |
| 20 | LOW | SAFE | 20 | `postgresql-devsec` | PE2×19, RA2 |
| 20 | LOW | SAFE | 1 | `posttab-mcp` | AR2 |
| 20 | LOW | SAFE | 1 | `prd-writing` | AR3 |
| 20 | LOW | SAFE | 1 | `privacy-mask` | AR2 |
| 20 | LOW | SAFE | 1 | `public-relations` | AR2 |
| 20 | LOW | SAFE | 3 | `qiime2-amplicon` | AST4×2, LP3 |
| 20 | LOW | SAFE | 4 | `qutip` | EA4×3, LP3 |
| 20 | LOW | SAFE | 1 | `react-composition-patterns` | MP3 |
| 20 | LOW | SAFE | 7 | `redis` | PE2×6, RA2 |
| 20 | LOW | SAFE | 3 | `relion` | AST4×2, LP3 |
| 20 | LOW | SAFE | 1 | `relsa-severity-assessment` | AR2 |
| 20 | LOW | SAFE | 6 | `reverse-engineer-anything` | RA2×5, EA2 |
| 20 | LOW | SAFE | 3 | `revops` | RA2×2, EA2 |
| 20 | LOW | SAFE | 5 | `ruflo` | RP1×4, EA2 |
| 20 | LOW | SAFE | 1 | `rust-cli-builder` | AR2 |
| 20 | LOW | SAFE | 3 | `rust-rayon-par-bridge-order` | AS3×2, EA4 |
| 20 | LOW | SAFE | 1 | `santa-method` | MP3 |
| 20 | LOW | SAFE | 3 | `search` | E1×2, LP3 |
| 20 | LOW | SAFE | 1 | `soc2-audit-prep` | YR4 |
| 20 | LOW | SAFE | 1 | `social-media-osint` | YR4 |
| 20 | LOW | SAFE | 1 | `sql-pro` | AR3 |
| 20 | LOW | SAFE | 1 | `suzhe-ui` | MP3 |
| 20 | LOW | SAFE | 4 | `testdriver-e2e-testing` | RP1×3, EA2 |
| 20 | LOW | SAFE | 3 | `the-ai-panel` | AS3×2, EA2 |
| 20 | LOW | SAFE | 8 | `torch-geometric` | E1×5, AST7×2, LP3 |
| 20 | LOW | SAFE | 1 | `valtio` | MP3 |
| 20 | LOW | SAFE | 6 | `video` | RP1×5, EA2 |
| 20 | LOW | SAFE | 1 | `voice-agents` | MP3 |
| 20 | LOW | SAFE | 1 | `wp-guard` | AR2 |
| 20 | LOW | SAFE | 4 | `xano` | RP1×3, EA4 |
| 19 | LOW | SAFE | 5 | `ai-film-production` | RP1×4, EA2 |
| 19 | LOW | SAFE | 8 | `airbyte` | E1×7, EA2 |
| 19 | LOW | CAUTION | 3 | `biome-toolchain` | AS3×2, TR2 |
| 19 | LOW | SAFE | 3 | `blender-qa-review` | AS3×2, EA2 |
| 19 | LOW | SAFE | 3 | `blender-scene-assembly` | AS3×2, TR2 |
| 19 | LOW | SAFE | 6 | `boring-marketing-first-screen-check` | RP1×5, LP3 |
| 19 | LOW | SAFE | 5 | `byagent` | RP1×4, EA2 |
| 19 | LOW | SAFE | 3 | `deep-learning-book` | EA2×2, AE4 |
| 19 | LOW | CAUTION | 9 | `expo-native-ui` | RP1×8, P4 |
| 19 | LOW | SAFE | 3 | `godot` | E1, PE2, RA2 |
| 19 | LOW | CAUTION | 3 | `issue-review` | AS3×2, EA2 |
| 19 | LOW | SAFE | 3 | `jira-expert` | EA2×2, LP3 |
| 19 | LOW | CAUTION | 3 | `matematico-tao` | AE4×2, LP3 |
| 19 | LOW | CAUTION | 9 | `mermaid-studio` | RP1×8, LP3 |
| 19 | LOW | SAFE | 3 | `monthly-closing-statements` | AS3×2, EA2 |
| 19 | LOW | SAFE | 22 | `move-my-stack-to-cloudflare` | RP1×21, LP3 |
| 19 | LOW | SAFE | 5 | `msw` | RP1×3, E1×2 |
| 19 | LOW | SAFE | 4 | `nocodb` | RP1×3, E1 |
| 19 | LOW | CAUTION | 7 | `openapi-spec` | RP1×5, E1×2 |
| 19 | LOW | SAFE | 3 | `performance-tuning` | RA2×2, PE2 |
| 19 | LOW | SAFE | 3 | `python-multiprocessing-queue-drain` | AS3×2, EA4 |
| 19 | LOW | SAFE | 3 | `python-subprocess-pipe-capture` | EA4×2, AS3 |
| 19 | LOW | SAFE | 3 | `quality-nonconformance` | AE4×2, EA2 |
| 19 | LOW | SAFE | 3 | `railway-deploy` | RP1×2, EA2 |
| 19 | LOW | SAFE | 3 | `safari-extension-expert` | AS3×2, RA2 |
| 19 | LOW | SAFE | 11 | `smartui-skill` | RP1×10, EA2 |
| 19 | LOW | SAFE | 4 | `vector-database-ops` | RP1×3, E1 |
| 19 | LOW | SAFE | 7 | `vinxi` | RP1×6, EA2 |
| 19 | LOW | SAFE | 5 | `web-performance-optimization` | RP1×3, E1×2 |
| 19 | LOW | SAFE | 3 | `webgl-animation-threejs-animation` | AS3×2, RP1 |
| 18 | LOW | SAFE | 5 | `affine` | E1×4, RA2 |
| 18 | LOW | SAFE | 1 | `anti-reversing-techniques` | YR1 |
| 18 | LOW | SAFE | 1 | `appinsights-instrumentation` | E4 |
| 18 | LOW | SAFE | 1 | `apscheduler` | YR1 |
| 18 | LOW | SAFE | 1 | `azure-local` | E4 |
| 18 | LOW | SAFE | 1 | `backend-to-frontend-handoff-docs` | E4 |
| 18 | LOW | SAFE | 1 | `collab-proof` | E4 |
| 18 | LOW | SAFE | 3 | `compliance-os` | EA2, EA3, LP3 |
| 18 | LOW | SAFE | 1 | `context-management-context-save` | E4 |
| 18 | LOW | SAFE | 10 | `d1-database` | RP1×9, E1 |
| 18 | LOW | SAFE | 1 | `ddd-strategic-design` | E4 |
| 18 | LOW | SAFE | 7 | `dependency-upgrade` | RP1×6, E1 |
| 18 | LOW | SAFE | 1 | `edr-bypass-re` | YR1 |
| 18 | LOW | SAFE | 5 | `entropy-box` | E1×4, EA2 |
| 18 | LOW | SAFE | 1 | `figma-implement-design` | E4 |
| 18 | LOW | SAFE | 3 | `frontend-architecture` | RP1×2, EA2 |
| 18 | LOW | SAFE | 1 | `go-playwright` | AR3 |
| 18 | LOW | SAFE | 2 | `grafana` | EA3, PE3 |
| 18 | LOW | SAFE | 8 | `incident-runbook-templates` | E1×7, EA2 |
| 18 | LOW | SAFE | 26 | `martllm-media` | E1×25, EA2 |
| 18 | LOW | SAFE | 11 | `mockoon` | RP1×10, E1 |
| 18 | LOW | SAFE | 12 | `nitro` | RP1×11, E1 |
| 18 | LOW | SAFE | 3 | `obtain-coupons-all-in-one` | AE4, EA3, LP3 |
| 18 | LOW | SAFE | 4 | `patch-diff-exploit` | E1×2, PE2×2 |
| 18 | LOW | SAFE | 3 | `pathml` | AST7, EA2, PE2 |
| 18 | LOW | CAUTION | 2 | `procurement-optimizer` | EA2, LP3 |
| 18 | LOW | SAFE | 3 | `product-analytics` | EA2×2, RP1 |
| 18 | LOW | SAFE | 3 | `pydicom` | EA2, EA3, LP3 |
| 18 | LOW | SAFE | 1 | `red-team` | YR1 |
| 18 | LOW | SAFE | 3 | `reflect` | EA2×2, LP3 |
| 18 | LOW | SAFE | 4 | `report` | RP1×3, E1 |
| 18 | LOW | SAFE | 3 | `security-scanning-security-dependencies` | EA2×2, RP1 |
| 18 | LOW | SAFE | 1 | `semgrep-rule-creator` | YR2 |
| 18 | LOW | SAFE | 7 | `specstream-browser-sessions` | E1×6, EA2 |
| 18 | LOW | SAFE | 3 | `takeout-coupon` | AE4, EA3, LP3 |
| 18 | LOW | SAFE | 1 | `team-collaboration-standup-notes` | E4 |
| 18 | LOW | SAFE | 3 | `using-agent-skills` | EA2×2, TR2 |
| 17 | LOW | SAFE | 1 | `ai-native-cli` | PE3 |
| 17 | LOW | SAFE | 1 | `auth-system-setup` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-ai-agents-persistent-java` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-appconfiguration-java` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-communication-chat-java` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-compute-batch-java` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-cosmos-java` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-messaging-webpubsub-java` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-messaging-webpubsubservice-py` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-monitor-ingestion-java` | PE3 |
| 17 | LOW | CAUTION | 1 | `azure-postgres-ts` | PE3 |
| 17 | LOW | SAFE | 1 | `azure-resource-manager-playwright-dotnet` | PE3 |
| 17 | LOW | CAUTION | 1 | `azure-web-pubsub-ts` | PE3 |
| 17 | LOW | SAFE | 7 | `battle-training-compete` | E1×6, EA2 |
| 17 | LOW | SAFE | 1 | `boring-marketing-google-ads-tracking` | PE3 |
| 17 | LOW | SAFE | 3 | `bumblebee` | PE2×2, LP3 |
| 17 | LOW | SAFE | 1 | `c4-architecture` | PE3 |
| 17 | LOW | SAFE | 1 | `cold-email` | AR1 |
| 17 | LOW | SAFE | 1 | `competitor-tracking` | AR1 |
| 17 | LOW | SAFE | 1 | `content-strategy` | PE3 |
| 17 | LOW | SAFE | 1 | `cost-analysis` | PE3 |
| 17 | LOW | SAFE | 1 | `cost-estimation` | PE3 |
| 17 | LOW | SAFE | 1 | `cost-governance` | PE3 |
| 17 | LOW | SAFE | 5 | `decision-logger` | RA2×4, LP3 |
| 17 | LOW | SAFE | 1 | `delegate-setup` | PE3 |
| 17 | LOW | SAFE | 1 | `deno` | PE3 |
| 17 | LOW | SAFE | 16 | `detox` | RP1×15, E1 |
| 17 | LOW | SAFE | 1 | `discernment-nudge` | AR1 |
| 17 | LOW | SAFE | 2 | `ensembl-database` | E1, LP3 |
| 17 | LOW | SAFE | 5 | `expo-api-routes` | E1×4, RP1 |
| 17 | LOW | SAFE | 1 | `faber-language` | PE3 |
| 17 | LOW | SAFE | 1 | `fedramp-compliance` | PE3 |
| 17 | LOW | CAUTION | 3 | `fig` | RP1×2, PE2 |
| 17 | LOW | SAFE | 1 | `git-pr-workflows-git-workflow` | TM1 |
| 17 | LOW | SAFE | 1 | `github-copilot` | PE3 |
| 17 | LOW | CAUTION | 1 | `github-workflow-automation` | TM1 |
| 17 | LOW | SAFE | 3 | `goal-instruction-writer` | EA2×2, OH3 |
| 17 | LOW | SAFE | 1 | `google-docs-automation` | PE3 |
| 17 | LOW | SAFE | 1 | `hashcat` | YR4 |
| 17 | LOW | SAFE | 1 | `hashicorp-vault` | PE3 |
| 17 | LOW | SAFE | 1 | `helm-charts` | PE3 |
| 17 | LOW | SAFE | 1 | `hipaa-compliance` | PE3 |
| 17 | LOW | SAFE | 1 | `hugging-face-datasets` | PE3 |
| 17 | LOW | CAUTION | 1 | `hunt-sqli` | YR4 |
| 17 | LOW | SAFE | 1 | `hunt-websocket` | YR4 |
| 17 | LOW | SAFE | 1 | `jenkins` | TM4 |
| 17 | LOW | SAFE | 1 | `kryptera-preflight-guard` | TM1 |
| 17 | LOW | CAUTION | 1 | `kubernetes-patterns` | PE3 |
| 17 | LOW | SAFE | 1 | `libsql` | PE3 |
| 17 | LOW | SAFE | 1 | `mechanistic-interpretability-nnsight` | PE3 |
| 17 | LOW | SAFE | 1 | `microsoft-word` | PE3 |
| 17 | LOW | SAFE | 10 | `muapi-media` | E1×9, EA2 |
| 17 | LOW | SAFE | 1 | `multi-platform-launch` | AR1 |
| 17 | LOW | SAFE | 2 | `neuropixels-analysis` | AE4, LP3 |
| 17 | LOW | CAUTION | 5 | `novu` | RP1×4, E1 |
| 17 | LOW | SAFE | 1 | `odoo-performance-tuner` | P1 |
| 17 | LOW | CAUTION | 1 | `onedrive` | TM2 |
| 17 | LOW | SAFE | 1 | `onyx-ai` | PE3 |
| 17 | LOW | SAFE | 3 | `openagentforum-coordination` | RP1×2, LP3 |
| 17 | LOW | SAFE | 1 | `openhook` | PE3 |
| 17 | LOW | CAUTION | 5 | `outreachagent` | E1×4, EA2 |
| 17 | LOW | CAUTION | 1 | `plan-canvas` | AR1 |
| 17 | LOW | SAFE | 1 | `planning-with-files` | P2 |
| 17 | LOW | SAFE | 1 | `production-scheduling` | AR1 |
| 17 | LOW | SAFE | 1 | `pyhealth` | PE3 |
| 17 | LOW | SAFE | 1 | `quickbooks-online` | PE3 |
| 17 | LOW | SAFE | 1 | `rails` | PE3 |
| 17 | LOW | SAFE | 1 | `react-native-patterns` | PE3 |
| 17 | LOW | SAFE | 7 | `reactome-database` | E1×6, LP3 |
| 17 | LOW | CAUTION | 1 | `salesforce-development` | PE3 |
| 17 | LOW | CAUTION | 2 | `scikit-survival` | AST3, EA2 |
| 17 | LOW | SAFE | 3 | `sqlite-versioned-write-conflicts` | AS3×2, RA2 |
| 17 | LOW | SAFE | 1 | `square` | PE3 |
| 17 | LOW | SAFE | 1 | `tart` | PE3 |
| 17 | LOW | SAFE | 1 | `thick-client` | PE3 |
| 17 | LOW | SAFE | 1 | `threat-modeling` | PE3 |
| 17 | LOW | SAFE | 1 | `to-questionnaire` | AR1 |
| 17 | LOW | SAFE | 1 | `to-tickets` | TM2 |
| 17 | LOW | SAFE | 1 | `trtc-docs` | AR1 |
| 17 | LOW | CAUTION | 1 | `verification-loop` | PE3 |
| 17 | LOW | CAUTION | 1 | `whatsapp-bot-builder` | PE3 |
| 17 | LOW | SAFE | 1 | `whisper` | PE3 |
| 17 | LOW | SAFE | 3 | `wiremock` | RP1×2, E1 |
| 16 | LOW | SAFE | 2 | `agent-run-forensics` | LP3, PE2 |
| 16 | LOW | SAFE | 2 | `api-integration-architect` | EA5, TM3 |
| 16 | LOW | SAFE | 3 | `api-onboarding` | E1×2, EA2 |
| 16 | LOW | SAFE | 3 | `budibase` | E1×2, RP1 |
| 16 | LOW | SAFE | 1 | `cc-skill-security-review` | OH1 |
| 16 | LOW | SAFE | 2 | `chief-data-officer-advisor` | EA2, LP3 |
| 16 | LOW | CAUTION | 3 | `cube` | TM3×2, RP1 |
| 16 | LOW | SAFE | 3 | `directus` | E1, EA3, RP1 |
| 16 | LOW | SAFE | 2 | `docs-governance` | AST4, LP3 |
| 16 | LOW | SAFE | 3 | `earendil-pi` | RA2×2, RP1 |
| 16 | LOW | SAFE | 1 | `frontend-mobile-security-xss-scan` | OH1 |
| 16 | LOW | SAFE | 7 | `gene-database` | E1×6, LP3 |
| 16 | LOW | SAFE | 2 | `get-available-resources` | AST4, LP3 |
| 16 | LOW | SAFE | 2 | `gh-address-comments` | AST4, LP3 |
| 16 | LOW | SAFE | 9 | `grants` | E1×8, LP3 |
| 16 | LOW | SAFE | 2 | `ingest-youtube` | AST4, LP3 |
| 16 | LOW | SAFE | 3 | `jaeger` | E1×2, RP1 |
| 16 | LOW | SAFE | 6 | `k6` | E1×5, RP1 |
| 16 | LOW | SAFE | 4 | `looot` | E1×3, EA2 |
| 16 | LOW | SAFE | 4 | `lurkapi-ad-research` | E1×3, AS3 |
| 16 | LOW | SAFE | 3 | `malware-analysis` | PE2×2, E1 |
| 16 | LOW | SAFE | 2 | `monte-carlo-validation-notebook` | AST4, LP3 |
| 16 | LOW | SAFE | 2 | `omentir-linkedin-outreach` | AS3, EA2 |
| 16 | LOW | SAFE | 3 | `open-notebook` | E1×2, LP3 |
| 16 | LOW | SAFE | 9 | `opentargets-database` | E1×8, LP3 |
| 16 | LOW | SAFE | 2 | `opentofu-migration` | EA2, RP1 |
| 16 | LOW | SAFE | 2 | `oss-hunter` | AST4, LP3 |
| 16 | LOW | SAFE | 2 | `performance-profiling` | AST4, LP3 |
| 16 | LOW | SAFE | 5 | `pptx-deck-creation` | E1×4, EA2 |
| 16 | LOW | SAFE | 4 | `pyzotero` | E1×3, EA2 |
| 16 | LOW | SAFE | 2 | `roadmap-communicator` | AST4, LP3 |
| 16 | LOW | SAFE | 2 | `run-without-you` | E1, LP3 |
| 16 | LOW | SAFE | 1 | `schema` | OH1 |
| 16 | LOW | SAFE | 1 | `schema-markup-generator` | OH1 |
| 16 | LOW | SAFE | 6 | `scientific-db-openalex-database` | E1×5, EA2 |
| 16 | LOW | SAFE | 4 | `scrapingrabbit` | E1×3, EA2 |
| 16 | LOW | CAUTION | 1 | `security-review` | OH1 |
| 16 | LOW | CAUTION | 3 | `seo-blog-images` | RP1×2, E1 |
| 16 | LOW | SAFE | 2 | `spec-driven-eval` | AE4, P9 |
| 16 | LOW | SAFE | 2 | `string-database` | E1, LP3 |
| 16 | LOW | SAFE | 2 | `tc-tracker` | LP3, OH3 |
| 16 | LOW | CAUTION | 2 | `telegram-bot-messaging` | EA4, LP3 |
| 16 | LOW | SAFE | 3 | `tinyfish-web-agent` | E1×2, EA2 |
| 16 | LOW | SAFE | 3 | `video-editing` | E1×2, RP1 |
| 16 | LOW | CAUTION | 5 | `webly` | E1×4, EA2 |
| 16 | LOW | SAFE | 5 | `xvary-stock-research` | E1×4, LP3 |
| 16 | LOW | SAFE | 4 | `youtube-sponsor-discovery` | E1×3, EA2 |
| 15 | LOW | SAFE | 1 | `aegisops-ai` | PE3 |
| 15 | LOW | SAFE | 2 | `agentschat-bots` | EA2, RA2 |
| 15 | LOW | SAFE | 2 | `ai-blog-intro-writer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-competitor-title-rewriter` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-content-detector` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-content-improver` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-content-outline-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-faq-creator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-keyword-explainer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-meta-tag-writer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-schema-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-schema-markup-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ai-snippet-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `anchor-text-analyzer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `app-store-optimization` | AS3, LP3 |
| 15 | LOW | SAFE | 2 | `backlink-idea-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `backlink-tracking-template-generator` | AS3, EA2 |
| 15 | LOW | CAUTION | 6 | `biorxiv-database` | E1×5, LP3 |
| 15 | LOW | SAFE | 2 | `blog-title-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `boring-marketing-speed-to-lead` | AST7, E1, LP3 |
| 15 | LOW | SAFE | 2 | `bounce-rate-estimator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `broken-link-finder` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `bun-runtime` | PE3 |
| 15 | LOW | SAFE | 2 | `canonical-tag-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `canonical-url-builder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `clinicaltrials-database` | LP3, TT2 |
| 15 | LOW | SAFE | 68 | `clinpgx-database` | E1×67, LP3 |
| 15 | LOW | CAUTION | 2 | `commander` | EA2, RP1 |
| 15 | LOW | SAFE | 2 | `competitor-backlink-idea-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `competitor-gap-analyzer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `competitor-keyword-overlap-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `competitor-summary-report-creator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `content-freshness-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `content-gap-finder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `content-length-comparator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `copilotkit` | RA2, RP1 |
| 15 | LOW | SAFE | 2 | `cosmic-database` | LP3, TT2 |
| 15 | LOW | SAFE | 2 | `cost-tracking` | EA1, EA2 |
| 15 | LOW | SAFE | 2 | `ctr-predictor` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `depmap` | EA2, LP3 |
| 15 | LOW | SAFE | 2 | `design-spatial` | AE4, RP1 |
| 15 | LOW | SAFE | 2 | `domain-authority-simulator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `domain-comparison-report-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `duplicate-content-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `engineering-advanced-skills` | AS3, RP1 |
| 15 | LOW | SAFE | 2 | `engineering-skills` | AS3, RP1 |
| 15 | LOW | SAFE | 2 | `faq-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `featured-snippet-optimizer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `featured-tool-schema-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `flutter-dart-code-review` | EA2, RA2 |
| 15 | LOW | SAFE | 3 | `gatus` | E1×2, RP1 |
| 15 | LOW | SAFE | 1 | `geminiignore-finops` | PE3 |
| 15 | LOW | SAFE | 2 | `general-counsel-advisor` | AS3, LP3 |
| 15 | LOW | SAFE | 2 | `geo-keyword-expansion-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `gitdiagram` | PE3 |
| 15 | LOW | SAFE | 2 | `gmb-optimization-helper` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `godogen-asset-gen` | AS3×2, EA3 |
| 15 | LOW | SAFE | 3 | `godogen-engine-guide` | AS3×2, EA3 |
| 15 | LOW | SAFE | 2 | `guest-posting-opportunity-finder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `heading-analyzer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `headline-analyzer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `hreflang-tag-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `http-status-code-tester` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `hunt-api-misconfig` | PE3 |
| 15 | LOW | SAFE | 2 | `image-alt-tag-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `impression-to-click-ratio-calculator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `internal-link-suggestion-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `internal-linking-planner` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `keenable-search-mcp` | E1×2, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-clustering-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-comparison-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-density-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-difficulty-estimator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-expansion-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-gap-finder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-intent-identifier` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-placement-highlighter` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-roi-calculator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-share-estimator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `keyword-suggestion-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `kilo-code` | EA2, RP1 |
| 15 | LOW | SAFE | 3 | `krexa` | E1×2, EA2 |
| 15 | LOW | SAFE | 1 | `langtrace` | PE3 |
| 15 | LOW | SAFE | 2 | `link-relevance-evaluator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `link-source-categorizer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `link-toxicity-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `local-citation-finder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `local-keyword-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `local-schema-builder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `local-seo-audit-checklist` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `location-based-content-idea-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `long-tail-keyword-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 60 | `meme-factory` | E1×59, LP3 |
| 15 | LOW | SAFE | 2 | `meta-description-optimizer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `meta-description-writer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `meta-tag-comparison-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `meta-tag-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `microsoft-agent-framework` | EA2, EA4 |
| 15 | LOW | SAFE | 2 | `mobile-friendly-test` | AS3, EA2 |
| 15 | LOW | CAUTION | 3 | `n8n-workflow-sdk` | RP1×2, E1 |
| 15 | LOW | SAFE | 2 | `nap-consistency-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `neon` | PE3 |
| 15 | LOW | SAFE | 1 | `neon-object-storage` | PE3 |
| 15 | LOW | SAFE | 1 | `nestjs-expert` | PE3 |
| 15 | LOW | SAFE | 1 | `news-sentiment-engine` | PE3 |
| 15 | LOW | SAFE | 2 | `og-tag-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `on-page-seo-audit-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `oneroster-csv-validator` | P2 |
| 15 | LOW | SAFE | 23 | `openalex-database` | E1×22, LP3 |
| 15 | LOW | SAFE | 2 | `opentofu` | EA2, PE2 |
| 15 | LOW | CAUTION | 2 | `orama` | AE4, RP1 |
| 15 | LOW | SAFE | 2 | `organic-growth-forecast-tool` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `outreach-email-template-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `paddle` | PE3 |
| 15 | LOW | SAFE | 2 | `page-speed-score-simulator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `paragraph-keyword-optimizer` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `pathway-enrichment` | AST7, E1, LP3 |
| 15 | LOW | SAFE | 2 | `petty-cash-management` | AS3, EA2 |
| 15 | LOW | CAUTION | 1 | `posix-shell-pro` | PE3 |
| 15 | LOW | SAFE | 2 | `pro-motion` | EA2, EA4 |
| 15 | LOW | SAFE | 2 | `product-description-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `project-brief` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `prompt-optimizer` | EA2, RA2 |
| 15 | LOW | SAFE | 3 | `python-testing-patterns` | E1×2, RA2 |
| 15 | LOW | SAFE | 2 | `quality-manager-qmr` | AE4, LP3 |
| 15 | LOW | SAFE | 3 | `rails-dev` | P9×2, E1 |
| 15 | LOW | SAFE | 2 | `ranking-opportunity-finder` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `ranking-progress-tracker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `readability-enhancer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `readability-score-calculator` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `recon-scope-triage` | PE3 |
| 15 | LOW | SAFE | 2 | `redirect-301-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `redirect-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `research-grants` | EA2×2, EA3 |
| 15 | LOW | SAFE | 2 | `reverse-image-search` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `review-response-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `robots-txt-creator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `robots-txt-validator` | AS3, EA2 |
| 15 | LOW | CAUTION | 1 | `saas-mvp-launcher` | PE3 |
| 15 | LOW | SAFE | 2 | `sales-accounting` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `sast-configuration` | EA2, RP1 |
| 15 | LOW | SAFE | 1 | `screenshot-to-code` | PE3 |
| 15 | LOW | SAFE | 4 | `sculta` | EA3×2, RP1×2 |
| 15 | LOW | SAFE | 2 | `search-preview-simulator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `sentry` | EA2, LP3 |
| 15 | LOW | SAFE | 2 | `seo-checklist-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `seo-content-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `seo-directory-backlinks` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `seo-health-score-calculator` | AS3, EA2 |
| 15 | LOW | SAFE | 4 | `shodan-reconnaissance` | E1×3, PE2 |
| 15 | LOW | SAFE | 2 | `site-comparison-report-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `sitemap-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `social-media-setup` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `social-publisher` | TM1 |
| 15 | LOW | SAFE | 2 | `source-document-filing` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `squad-agents` | EA1, EA2 |
| 15 | LOW | SAFE | 2 | `ssl-tls-management` | PE2, RA2 |
| 15 | LOW | SAFE | 2 | `structured-data-validator` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `supermemory` | RP1×2, E1 |
| 15 | LOW | SAFE | 1 | `task-intelligence` | PE3 |
| 15 | LOW | CAUTION | 2 | `tdd-guide` | AS3, RP1 |
| 15 | LOW | SAFE | 1 | `technical-tutorials` | PE3 |
| 15 | LOW | CAUTION | 1 | `telegram-bot-builder` | PE3 |
| 15 | LOW | SAFE | 2 | `text-to-html-converter` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `text-translator` | AS3, EA2 |
| 15 | LOW | SAFE | 7 | `threejs-gltf-loading` | RP1×6, EA3 |
| 15 | LOW | SAFE | 2 | `title-meta-length-counter` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `tone-of-voice-analyzer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `traffic-potential-calculator` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `transcribe` | EA2, LP3 |
| 15 | LOW | SAFE | 3 | `treg` | E1, EA3, PE2 |
| 15 | LOW | SAFE | 2 | `trending-keyword-visualizer` | AS3, EA2 |
| 15 | LOW | SAFE | 2 | `url-slug-generator` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `user-thoughts` | PE3 |
| 15 | LOW | SAFE | 1 | `vercel` | PE3 |
| 15 | LOW | SAFE | 3 | `vidnavigator-watch` | E1×2, LP3 |
| 15 | LOW | SAFE | 2 | `visibility-index-calculator` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `windows-desktop-e2e` | E2 |
| 15 | LOW | SAFE | 2 | `word-count-structure-checker` | AS3, EA2 |
| 15 | LOW | SAFE | 1 | `x402-express-wrapper` | PE3 |
| 15 | LOW | SAFE | 2 | `xml-sitemap-visualizer` | AS3, EA2 |
| 15 | LOW | SAFE | 3 | `yield-intelligence` | E1×2, EA2 |
| 14 | LOW | SAFE | 22 | `accounting-audit-system-builder` | AS3×22 |
| 14 | LOW | SAFE | 4 | `agy-delegate` | EA2×4 |
| 14 | LOW | CAUTION | 2 | `ai-content-monetization` | E1, EA2 |
| 14 | LOW | SAFE | 2 | `arize` | RP1, TM3 |
| 14 | LOW | SAFE | 5 | `avro-schema-evolution-audit` | AS3×5 |
| 14 | LOW | SAFE | 3 | `axum-development` | AS3×3 |
| 14 | LOW | SAFE | 3 | `benchmark-optimization-loop` | AS3×3 |
| 14 | LOW | SAFE | 13 | `brand-growth-system-builder` | AS3×13 |
| 14 | LOW | SAFE | 3 | `city2graph` | EA4×2, EA3 |
| 14 | LOW | SAFE | 2 | `claude-computer-use` | PE2, RP1 |
| 14 | LOW | SAFE | 23 | `cline-delegate` | EA2×23 |
| 14 | LOW | SAFE | 2 | `cloud-security` | EA2, LP3 |
| 14 | LOW | SAFE | 2 | `cmux` | PE2, RP1 |
| 14 | LOW | SAFE | 5 | `compare-ai-chats` | EA3×4, EA2 |
| 14 | LOW | SAFE | 2 | `connection-auth-rules` | E1, LP3 |
| 14 | LOW | SAFE | 4 | `context-compression` | MP2×4 |
| 14 | LOW | SAFE | 3 | `create-technical-design-doc` | E1×2, RA2 |
| 14 | LOW | SAFE | 2 | `cursor-subagent-creator` | MP2, RA2 |
| 14 | LOW | SAFE | 5 | `deal-desk` | EA2×5 |
| 14 | LOW | SAFE | 3 | `deployment` | EA2×3 |
| 14 | LOW | SAFE | 2 | `deployment-patterns` | RP1, SSRF2 |
| 14 | LOW | CAUTION | 5 | `design-token-alias-validation` | AS3×5 |
| 14 | LOW | SAFE | 3 | `duckdb-analytics` | AS3×3 |
| 14 | LOW | SAFE | 4 | `email-crm-contact-scorer` | AS3×4 |
| 14 | LOW | SAFE | 4 | `email-deliverability-gate` | AS3×4 |
| 14 | LOW | SAFE | 3 | `epub-accessibility-audit` | AS3×3 |
| 14 | LOW | CAUTION | 2 | `full-page-screenshot` | EA2, LP3 |
| 14 | LOW | SAFE | 2 | `gcloud` | EA2, PE2 |
| 14 | LOW | SAFE | 3 | `geopackage-contents-table-link-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-extension-registration-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-feature-geometry-registration-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-geometry-envelope-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-header-conformance-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-related-tables-mapping-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-rtree-id-envelope-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-srs-catalog-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-tile-coordinate-range-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `geopackage-tile-matrix-set-extent-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `http-304-cache-freshening-testing` | AS3×3 |
| 14 | LOW | SAFE | 3 | `http-precondition-order-testing` | AS3×3 |
| 14 | LOW | SAFE | 3 | `icalendar-recurrence-audit` | AS3×3 |
| 14 | LOW | SAFE | 3 | `iceberg-snapshot-maintenance-review` | AS3×3 |
| 14 | LOW | SAFE | 2 | `ignav-flight-search` | E1, EA2 |
| 14 | LOW | CAUTION | 2 | `inbox-setup` | EA2, LP3 |
| 14 | LOW | CAUTION | 2 | `ionic` | P4, RA2 |
| 14 | LOW | SAFE | 2 | `ios-icon-gen` | EA2, LP3 |
| 14 | LOW | CAUTION | 3 | `ipfs` | E1×2, SSRF3 |
| 14 | LOW | SAFE | 2 | `isms-audit-expert` | EA2, LP3 |
| 14 | LOW | SAFE | 2 | `iso42001-specialist` | EA2, LP3 |
| 14 | LOW | SAFE | 3 | `linkdr` | EA2×3 |
| 14 | LOW | SAFE | 4 | `longbridge-quant` | AE4×4 |
| 14 | LOW | SAFE | 3 | `market-research-reports` | E1×2, LP3 |
| 14 | LOW | SAFE | 2 | `meetings` | EA2, LP3 |
| 14 | LOW | SAFE | 2 | `mlflow` | E1, TM3 |
| 14 | LOW | SAFE | 2 | `multi-layer-seo-governance` | E1, EA4 |
| 14 | LOW | SAFE | 4 | `netcdf-cf-time-audit` | AS3×4 |
| 14 | LOW | SAFE | 2 | `obsess` | LP3, RP1 |
| 14 | LOW | SAFE | 3 | `onnx-opset-compatibility-audit` | AS3×3 |
| 14 | LOW | SAFE | 4 | `opencode-delegate` | EA2×4 |
| 14 | LOW | SAFE | 2 | `opendataloader-pdf` | PE2, RP1 |
| 14 | LOW | SAFE | 3 | `openhands` | EA2×3 |
| 14 | LOW | SAFE | 2 | `optimization-gptq` | PE2, RP1 |
| 14 | LOW | SAFE | 3 | `performance` | E1×2, RP1 |
| 14 | LOW | SAFE | 3 | `phaser-core` | RP1×2, EA3 |
| 14 | LOW | SAFE | 2 | `pilot-protocol` | E1, EA2 |
| 14 | LOW | SAFE | 3 | `pixijs-rendering` | RP1×2, EA3 |
| 14 | LOW | SAFE | 3 | `portkey` | E1×2, RP1 |
| 14 | LOW | SAFE | 2 | `primekg` | EA2, LP3 |
| 14 | LOW | SAFE | 3 | `prometheus-alert-rule-testing` | AS3×3 |
| 14 | LOW | SAFE | 3 | `property-based-testing` | AS3×3 |
| 14 | LOW | SAFE | 2 | `pybamm` | EA2, LP3 |
| 14 | LOW | CAUTION | 2 | `rate-limiter` | E1, EA4 |
| 14 | LOW | CAUTION | 2 | `react-native-skills` | P4, RP1 |
| 14 | LOW | CAUTION | 3 | `refine` | E1×2, RP1 |
| 14 | LOW | CAUTION | 5 | `returns-reverse-logistics` | EA2×5 |
| 14 | LOW | SAFE | 3 | `rust-migration` | AS3×3 |
| 14 | LOW | CAUTION | 4 | `skill-stocktake` | AS3×4 |
| 14 | LOW | SAFE | 3 | `skill-suggester` | P7×3 |
| 14 | LOW | SAFE | 3 | `sku-claim-review` | AS3×3 |
| 14 | LOW | SAFE | 3 | `sqlalchemy-alembic` | AS3×3 |
| 14 | LOW | SAFE | 3 | `sqlite-development` | AS3×3 |
| 14 | LOW | SAFE | 4 | `stac-catalog-validation` | AS3×4 |
| 14 | LOW | SAFE | 3 | `statistical-analysis` | AE4×3 |
| 14 | LOW | SAFE | 3 | `terragrunt` | EA2×3 |
| 14 | LOW | SAFE | 3 | `threejs-scene-setup` | RP1×2, EA3 |
| 14 | LOW | SAFE | 6 | `tools-page-seo-optimizer` | AS3×6 |
| 14 | LOW | SAFE | 2 | `triage-issue` | EA2, RP1 |
| 14 | LOW | SAFE | 5 | `vibe-delegate` | EA2×5 |
| 14 | LOW | SAFE | 3 | `vidvibe` | E1×2, RP1 |
| 14 | LOW | SAFE | 4 | `warp-delegate` | EA2×4 |
| 13 | LOW | SAFE | 6 | `agent-self-evaluation` | EA2×6 |
| 13 | LOW | SAFE | 2 | `boring-marketing-keyword-research` | E1, LP3 |
| 13 | LOW | CAUTION | 2 | `centrifugo` | E1, SSRF2 |
| 13 | LOW | SAFE | 2 | `competitive-teardown` | LP3, YR4 |
| 13 | LOW | SAFE | 2 | `constant-time-analysis` | RA2×2 |
| 13 | LOW | SAFE | 1 | `cover-letter-generator` | AR2 |
| 13 | LOW | SAFE | 3 | `credit-cycle-analysis` | EA2×3 |
| 13 | LOW | SAFE | 1 | `difficult-workplace-conversations` | AR2 |
| 13 | LOW | SAFE | 2 | `docker-expert` | RP1, TM3 |
| 13 | LOW | SAFE | 2 | `evidence` | RA2, RP1 |
| 13 | LOW | CAUTION | 3 | `ffuf-web-fuzzing` | E1×2, RA2 |
| 13 | LOW | SAFE | 1 | `fluentd` | TM4 |
| 13 | LOW | SAFE | 2 | `hunt-aspnet` | E1, TM3 |
| 13 | LOW | SAFE | 2 | `influxdb` | E1, RP1 |
| 13 | LOW | SAFE | 7 | `ios-appstore-preflight` | RA2×7 |
| 13 | LOW | SAFE | 3 | `ldraw-cli-contracts` | EA3×2, AS3 |
| 13 | LOW | SAFE | 3 | `ldraw-fix-build-errors` | EA3×2, AS3 |
| 13 | LOW | SAFE | 3 | `ldraw-inspection-boards` | EA3×2, AS3 |
| 13 | LOW | SAFE | 3 | `ldraw-pivots-and-connections` | EA3×2, AS3 |
| 13 | LOW | SAFE | 3 | `ldraw-recipes-and-python` | EA3×2, AS3 |
| 13 | LOW | SAFE | 3 | `ldraw-render-views` | EA3×2, AS3 |
| 13 | LOW | SAFE | 3 | `ldraw-review-and-deliver` | EA3×2, AS3 |
| 13 | LOW | SAFE | 2 | `llm-gateway` | E1, RP1 |
| 13 | LOW | SAFE | 4 | `owasp-zap` | RP1×4 |
| 13 | LOW | SAFE | 2 | `postgres-readonly-queries` | LP3, RA2 |
| 13 | LOW | SAFE | 2 | `prometheus` | E1, RP1 |
| 13 | LOW | SAFE | 1 | `resume-section-builder` | AR2 |
| 13 | LOW | SAFE | 4 | `supply-chain-security` | RP1×4 |
| 13 | LOW | SAFE | 2 | `tweetapi` | E1, EA2 |
| 13 | LOW | SAFE | 3 | `verification-before-completion` | EA2×3 |
| 13 | LOW | SAFE | 2 | `youtube-summarizer` | PE2×2 |
| 12 | LOW | SAFE | 6 | `accesslint-diff` | RP1×6 |
| 12 | LOW | SAFE | 3 | `accesslint-scan` | RP1×3 |
| 12 | LOW | SAFE | 10 | `aceternity-ui` | RP1×10 |
| 12 | LOW | CAUTION | 4 | `ai-eval-ci` | RP1×4 |
| 12 | LOW | SAFE | 4 | `ai-pentesting` | RP1×4 |
| 12 | LOW | SAFE | 3 | `ai-slides` | RP1×3 |
| 12 | LOW | SAFE | 2 | `airflow-dag-patterns` | E1, EA2 |
| 12 | LOW | SAFE | 2 | `android-apk-split-signing-consistency-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `android-app-link-association-audit` | AS3×2 |
| 12 | LOW | SAFE | 4 | `android-cicd` | RP1×4 |
| 12 | LOW | SAFE | 2 | `android-split-install-coverage-audit` | AS3×2 |
| 12 | LOW | CAUTION | 8 | `ant-design` | RP1×8 |
| 12 | LOW | SAFE | 11 | `app-builder/templates` | RP1×11 |
| 12 | LOW | SAFE | 2 | `appstream-desktop-launchable-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `ask-human-expert` | E1, RA2 |
| 12 | LOW | SAFE | 2 | `ast-grep-codemods` | AS3×2 |
| 12 | LOW | CAUTION | 5 | `astro` | RP1×5 |
| 12 | LOW | SAFE | 2 | `asyncapi-v3-operation-contract-testing` | AS3×2 |
| 12 | LOW | SAFE | 3 | `awt-e2e-testing` | RP1×3 |
| 12 | LOW | SAFE | 2 | `azure-quotas` | EA2×2 |
| 12 | LOW | SAFE | 2 | `babylonjs` | RP1×2 |
| 12 | LOW | SAFE | 2 | `bagit-declaration-encoding-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `bagit-fetch-completeness-review` | AS3×2 |
| 12 | LOW | SAFE | 2 | `bagit-payload-fixity-verification` | AS3×2 |
| 12 | LOW | SAFE | 2 | `bagit-payload-manifest-coverage-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `bagit-payload-oxum-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `bagit-tagmanifest-coverage-audit` | AS3×2 |
| 12 | LOW | SAFE | 5 | `better-auth` | RP1×5 |
| 12 | LOW | SAFE | 15 | `biome` | RP1×15 |
| 12 | LOW | SAFE | 2 | `blender-analog-found-footage-horror` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-animation` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-anime-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-apocalypse-worlds` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-archviz` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-asset-optimization` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-biome-worlds` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-body-horror-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-brutalist-mood` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-camera-cinematography` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-cartoon-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-character-archetypes` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-character-artist` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-chibi-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-cloth-sim` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-collision-proxy` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-comic-book-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-compositing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-cosmic-eldritch-horror` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-cozy-wholesome-mood` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-creature-artist` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-dark-gritty-mood` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-dream-surreal-mood` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-dream-weirdcore-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-environment-artist` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-export-pipeline` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-fantasy-worlds` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-folk-horror-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-frutiger-aero-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-action-combat` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-card-party-idle` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-metroidvania-roguelike` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-narrative-vn` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-open-world-sandbox` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-puzzle-platformer` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-racing-sports` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-rpg` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-shooter` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-soulslike` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-stealth` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-strategy-sim` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-genre-survival` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-geometry-nodes` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-godot-export` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-hair-groom` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-hand-painted-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-hard-surface` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-hd-2d-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-historical-worlds` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-horror-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-indie-horror-aesthetics` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-isometric-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-lighting` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-liminal-space-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-lod-pipeline` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-lookdev` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-lowpoly-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-manga-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-mascot-puppet-horror` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-materials` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-meshy-3d` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-minimalist-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-neon-retrofuturism` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-noir-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-painterly-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-physics-sim` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-pixel-art-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-procedural-modeling` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-prop-artist` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-psx-horror-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-realistic-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-rendering` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-retopology` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-retro-16bit-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-retro-8bit-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-rigging` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-sci-fi-punk-worlds` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-sculpting` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-set-dressing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-stop-motion-craft-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-stylized-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-texture-workflow` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-unity-export` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-unreal-export` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-uv-workflow` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-vector-style` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-vegetation-artist` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-vehicle-artist` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-vfx-fx` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-visual-console-eras` | AS3×2 |
| 12 | LOW | SAFE | 2 | `blender-voxel-style` | AS3×2 |
| 12 | LOW | SAFE | 13 | `braintrust` | RP1×13 |
| 12 | LOW | CAUTION | 4 | `browser-automation` | RP1×4 |
| 12 | LOW | SAFE | 3 | `building-native-ui` | RP1×3 |
| 12 | LOW | SAFE | 2 | `business-operations-skills` | EA2×2 |
| 12 | LOW | SAFE | 3 | `changelog-automation` | RP1×3 |
| 12 | LOW | SAFE | 8 | `changesets` | RP1×8 |
| 12 | LOW | SAFE | 8 | `chart-animation` | RP1×8 |
| 12 | LOW | SAFE | 16 | `claude-mem` | RP1×16 |
| 12 | LOW | SAFE | 3 | `clearml` | PE2×3 |
| 12 | LOW | CAUTION | 2 | `clone-website` | RP1×2 |
| 12 | LOW | SAFE | 10 | `cloudflare-vectorize` | RP1×10 |
| 12 | LOW | SAFE | 2 | `cmake-install-relocatability-testing` | AS3×2 |
| 12 | LOW | SAFE | 3 | `code-migration` | RP1×3 |
| 12 | LOW | SAFE | 2 | `commercial-skills` | EA2×2 |
| 12 | LOW | SAFE | 6 | `configure-ecc` | RP1×6 |
| 12 | LOW | SAFE | 3 | `contextdev-release-search` | E1×2, EA3 |
| 12 | LOW | SAFE | 2 | `cron-doctor` | RA2×2 |
| 12 | LOW | SAFE | 2 | `csvw-metadata-contract-testing` | AS3×2 |
| 12 | LOW | CAUTION | 15 | `cucumber` | RP1×15 |
| 12 | LOW | SAFE | 7 | `cypress` | RP1×7 |
| 12 | LOW | SAFE | 8 | `cypress-skill` | RP1×8 |
| 12 | LOW | SAFE | 4 | `database-migration` | RP1×4 |
| 12 | LOW | CAUTION | 8 | `database-migrations` | RP1×8 |
| 12 | LOW | CAUTION | 3 | `database-migrations-migration-observability` | E1×3 |
| 12 | LOW | SAFE | 3 | `database-schema-designer` | RP1×3 |
| 12 | LOW | CAUTION | 4 | `design-an-interface` | RP1×4 |
| 12 | LOW | CAUTION | 8 | `dev-slides` | RP1×8 |
| 12 | LOW | SAFE | 8 | `difftorule` | RP1×8 |
| 12 | LOW | SAFE | 2 | `dossier` | E1, LP3 |
| 12 | LOW | SAFE | 8 | `drizzle-orm` | RP1×8 |
| 12 | LOW | SAFE | 5 | `drizzle-orm-expert` | RP1×5 |
| 12 | LOW | SAFE | 8 | `drizzle-studio` | RP1×8 |
| 12 | LOW | SAFE | 7 | `eas-observe` | RP1×7 |
| 12 | LOW | SAFE | 10 | `eas-update` | RP1×10 |
| 12 | LOW | SAFE | 2 | `elf-runpath-dependency-resolution-testing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `epistemic-claim-hygiene` | AS3×2 |
| 12 | LOW | SAFE | 10 | `eslint` | RP1×10 |
| 12 | LOW | SAFE | 3 | `etetoolkit` | AST7×2, EA2 |
| 12 | LOW | SAFE | 7 | `explainer-video` | RP1×7 |
| 12 | LOW | SAFE | 6 | `expo` | RP1×6 |
| 12 | LOW | SAFE | 5 | `expo-animation` | RP1×5 |
| 12 | LOW | SAFE | 4 | `expo-examples` | RP1×4 |
| 12 | LOW | SAFE | 5 | `expo-observe` | RP1×5 |
| 12 | LOW | SAFE | 11 | `expo-overview` | RP1×11 |
| 12 | LOW | CAUTION | 2 | `expo-ui` | RP1×2 |
| 12 | LOW | SAFE | 15 | `expo-upgrade` | RP1×15 |
| 12 | LOW | SAFE | 3 | `expo-web-to-native` | RP1×3 |
| 12 | LOW | SAFE | 36 | `fallow` | RP1×36 |
| 12 | LOW | SAFE | 2 | `filesystem-context` | AS3×2 |
| 12 | LOW | SAFE | 5 | `fix` | RP1×5 |
| 12 | LOW | SAFE | 2 | `flatpak-exported-desktop-artifact-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `flatpak-sandbox-permission-delta-review` | AS3×2 |
| 12 | LOW | SAFE | 2 | `foragent-call` | EA4×2 |
| 12 | LOW | SAFE | 8 | `foremost` | PE2×8 |
| 12 | LOW | SAFE | 3 | `framework-migration-deps-upgrade` | RP1×3 |
| 12 | LOW | CAUTION | 3 | `fzf` | PE2×3 |
| 12 | LOW | SAFE | 2 | `geoparquet-metadata-validation` | AS3×2 |
| 12 | LOW | SAFE | 2 | `geospatial-python` | AS3×2 |
| 12 | LOW | SAFE | 2 | `git-lfs-pointer-payload-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `git-submodule-release-archive-coverage` | AS3×2 |
| 12 | LOW | SAFE | 2 | `git-tree-path-portability-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-accessor-buffer-span-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-animation-sampler-timing-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-extension-consumer-compatibility-review` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-glb-chunk-layout-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-material-uv-binding-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-morph-target-order-compatibility` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-node-hierarchy-scene-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-primitive-topology-index-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-skin-inverse-bind-alignment-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `gltf-sparse-accessor-override-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `grok-build` | EA2×2 |
| 12 | LOW | SAFE | 2 | `grok-delegate` | EA2×2 |
| 12 | LOW | SAFE | 2 | `growth-hacking` | AE4×2 |
| 12 | LOW | SAFE | 17 | `hardhat` | RP1×17 |
| 12 | LOW | SAFE | 14 | `healthcare-eval-harness` | RP1×14 |
| 12 | LOW | SAFE | 2 | `hls-subtitle-rendition-group-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `hls-webvtt-timestamp-mapping-testing` | AS3×2 |
| 12 | LOW | SAFE | 19 | `hping3` | PE2×19 |
| 12 | LOW | SAFE | 2 | `html-dialog-confirmation-result` | AS3×2 |
| 12 | LOW | SAFE | 2 | `html-form-submit-intent` | AS3×2 |
| 12 | LOW | SAFE | 6 | `htop` | PE2×6 |
| 12 | LOW | SAFE | 2 | `http-cache-age-calculation-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `http-content-digest-verification` | AS3×2 |
| 12 | LOW | SAFE | 2 | `http-vary-variant-selection-testing` | AS3×2 |
| 12 | LOW | SAFE | 5 | `hugging-face-dataset-viewer` | RP1×5 |
| 12 | LOW | SAFE | 3 | `huggingface-datasets` | RP1×3 |
| 12 | LOW | SAFE | 2 | `hunt-subdomain` | E1, EA2 |
| 12 | LOW | CAUTION | 5 | `husky` | RP1×5 |
| 12 | LOW | SAFE | 7 | `ii-commons` | RP1×7 |
| 12 | LOW | SAFE | 2 | `ime-composition-form-testing` | AS3×2 |
| 12 | LOW | SAFE | 20 | `impeccable` | RP1×20 |
| 12 | LOW | SAFE | 5 | `install-atk` | RP1×5 |
| 12 | LOW | SAFE | 8 | `jest` | RP1×8 |
| 12 | LOW | SAFE | 5 | `jest-skill` | RP1×5 |
| 12 | LOW | SAFE | 3 | `jobgpt` | RP1×3 |
| 12 | LOW | SAFE | 12 | `knex` | RP1×12 |
| 12 | LOW | SAFE | 13 | `knip` | RP1×13 |
| 12 | LOW | SAFE | 2 | `kubernetes-endpointslice-readiness-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `kubernetes-node-drain-inventory-review` | AS3×2 |
| 12 | LOW | SAFE | 2 | `kubernetes-pdb-eviction-feasibility-review` | AS3×2 |
| 12 | LOW | CAUTION | 3 | `kysely` | RP1×3 |
| 12 | LOW | SAFE | 7 | `launch-video` | RP1×7 |
| 12 | LOW | SAFE | 3 | `ldraw-connectors-and-snapping` | EA3×2, TR2 |
| 12 | LOW | SAFE | 5 | `lighthouse-ci` | RP1×5 |
| 12 | LOW | SAFE | 6 | `llm-council` | E1×6 |
| 12 | LOW | SAFE | 2 | `mac-api-connection-diagnostics` | AS3×2 |
| 12 | LOW | SAFE | 10 | `magicui` | RP1×10 |
| 12 | LOW | SAFE | 5 | `material-ui` | RP1×5 |
| 12 | LOW | SAFE | 2 | `mcp-builder-ms` | E1, RP1 |
| 12 | LOW | SAFE | 2 | `messageformat2-variable-contract-testing` | AS3×2 |
| 12 | LOW | SAFE | 7 | `mikro-orm` | RP1×7 |
| 12 | LOW | SAFE | 2 | `monte-carlo-monitoring-advisor` | EA2×2 |
| 12 | LOW | SAFE | 10 | `moonrepo` | RP1×10 |
| 12 | LOW | SAFE | 2 | `mqtt5-session-recovery-testing` | AS3×2 |
| 12 | LOW | SAFE | 7 | `nativewind` | RP1×7 |
| 12 | LOW | CAUTION | 8 | `nextjs` | RP1×8 |
| 12 | LOW | SAFE | 4 | `nwb-conversion` | AST7×3, LP3 |
| 12 | LOW | SAFE | 17 | `nx` | RP1×17 |
| 12 | LOW | SAFE | 3 | `nx-generate` | RP1×3 |
| 12 | LOW | SAFE | 4 | `nx-workspace-patterns` | RP1×4 |
| 12 | LOW | SAFE | 2 | `ocfl-inventory-content-manifest-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `ocfl-inventory-sidecar-fixity-verification` | AS3×2 |
| 12 | LOW | SAFE | 2 | `ocfl-inventory-version-lineage-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `ocfl-object-root-declaration-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `offboarding-exit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `offer-appointment` | AS3×2 |
| 12 | LOW | SAFE | 2 | `okr-system` | AS3×2 |
| 12 | LOW | SAFE | 2 | `onboarding-playbook` | AS3×2 |
| 12 | LOW | SAFE | 3 | `openclaw-security-hardening` | PE2×3 |
| 12 | LOW | SAFE | 2 | `opentimelineio-edit-range-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-avar-segment-map-validation` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-composite-glyph-reference-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-fvar-axis-instance-validation` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-gvar-axis-coverage-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-hmtx-metric-coverage-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-loca-glyph-offset-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-name-platform-record-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-sfnt-table-checksum-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-sfnt-table-directory-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `opentype-stat-axis-label-coverage` | AS3×2 |
| 12 | LOW | CAUTION | 3 | `openui` | RP1×3 |
| 12 | LOW | SAFE | 2 | `organization-design` | AS3×2 |
| 12 | LOW | SAFE | 4 | `orpc` | RP1×4 |
| 12 | LOW | SAFE | 2 | `overleaf-collaboration` | AS3×2 |
| 12 | LOW | SAFE | 18 | `oxlint` | RP1×18 |
| 12 | LOW | SAFE | 4 | `pact` | RP1×4 |
| 12 | LOW | SAFE | 5 | `partykit` | RP1×5 |
| 12 | LOW | SAFE | 3 | `pascal-editor` | RP1×3 |
| 12 | LOW | SAFE | 7 | `percy` | RP1×7 |
| 12 | LOW | SAFE | 7 | `perf-web-optimization` | RP1×7 |
| 12 | LOW | SAFE | 7 | `photo-slideshow` | RP1×7 |
| 12 | LOW | SAFE | 2 | `photographing-software` | E1, EA2 |
| 12 | LOW | SAFE | 2 | `picoclaw` | E1, RP1 |
| 12 | LOW | SAFE | 2 | `pkg-config-static-link-closure-testing` | AS3×2 |
| 12 | LOW | SAFE | 3 | `plate` | RP1×3 |
| 12 | LOW | SAFE | 2 | `playwright-java` | P4, RA2 |
| 12 | LOW | SAFE | 5 | `playwright-mcp` | RP1×5 |
| 12 | LOW | SAFE | 11 | `playwright-testing` | RP1×11 |
| 12 | LOW | SAFE | 2 | `post-quantum-crypto-audit` | AS3×2 |
| 12 | LOW | SAFE | 12 | `prettier` | RP1×12 |
| 12 | LOW | SAFE | 14 | `prisma` | RP1×14 |
| 12 | LOW | CAUTION | 9 | `prisma-expert` | RP1×9 |
| 12 | LOW | SAFE | 2 | `production-audit` | E1, EA2 |
| 12 | LOW | SAFE | 11 | `protect-mcp-governance` | RP1×11 |
| 12 | LOW | SAFE | 5 | `pw-init` | RP1×5 |
| 12 | LOW | SAFE | 2 | `pyarrow-parquet-datasets` | AS3×2 |
| 12 | LOW | SAFE | 2 | `pylabrobot` | E1, EA2 |
| 12 | LOW | SAFE | 5 | `react` | RP1×5 |
| 12 | LOW | SAFE | 21 | `react-doctor` | RP1×21 |
| 12 | LOW | SAFE | 2 | `react-doctor-verified-cleanup` | AS3×2 |
| 12 | LOW | SAFE | 5 | `react-email` | RP1×5 |
| 12 | LOW | SAFE | 10 | `react-native` | RP1×10 |
| 12 | LOW | SAFE | 4 | `react-native-architecture` | RP1×4 |
| 12 | LOW | SAFE | 2 | `reel-breakdown` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-dan-koe` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-graph` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-kurzgesagt` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-low-poly` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-map-route` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-minecraft` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-minimalistic-graphics` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-stick-figure` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-zach-3d-films` | AS3×2 |
| 12 | LOW | SAFE | 2 | `reel-zach-d-films` | AS3×2 |
| 12 | LOW | SAFE | 3 | `remix` | RP1×3 |
| 12 | LOW | SAFE | 3 | `remotion-captions` | RP1×3 |
| 12 | LOW | SAFE | 4 | `remotion-create` | RP1×4 |
| 12 | LOW | SAFE | 4 | `remotion-render` | RP1×4 |
| 12 | LOW | CAUTION | 12 | `remotion-video-toolkit` | RP1×12 |
| 12 | LOW | SAFE | 6 | `renovate` | RP1×6 |
| 12 | LOW | SAFE | 3 | `requirements-writing` | EA3×2, EA2 |
| 12 | LOW | SAFE | 4 | `roier-seo` | SC1×2, LP3, SC4 |
| 12 | LOW | SAFE | 6 | `rolldown` | RP1×6 |
| 12 | LOW | SAFE | 3 | `rspack` | RP1×3 |
| 12 | LOW | SAFE | 2 | `rust-arc-swap-snapshot-reads` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-binary-record-byte-order` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-bufread-bounded-records` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-bufwriter-finalization` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-c-ffi-struct-layout-testing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-cargo-feature-unification` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-cargo-package-verification` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-cargo-patch-resolution` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-child-stdin-eof` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-criterion-fresh-inputs` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-csv-logical-records` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-dashmap-guard-scope` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-file-lock-lifetime` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-globset-path-separators` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-loom-atomic-publication` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-ndarray-row-major-output` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-roxmltree-expanded-names` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-semver-prerelease-selection` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-serde-field-alias-conflicts` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-sqlx-migration-checksums` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-sqlx-nullable-scalar-lookups` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tokio-broadcast-lag` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tokio-cancellation-safe-io` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tokio-interval-missed-ticks` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tokio-mpsc-send-cancellation` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tokio-notify-waiter-registration` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tokio-watch-updates` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tower-service-readiness` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tracing-async-spans` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-tree-sitter-queries` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-utf8-incremental-decoding` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-vectored-short-writes` | AS3×2 |
| 12 | LOW | SAFE | 2 | `rust-yrs-shared-map-identity` | AS3×2 |
| 12 | LOW | SAFE | 2 | `s3-multipart-checksum-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `s3-multipart-completion-manifest-audit` | AS3×2 |
| 12 | LOW | SAFE | 4 | `sanity` | RP1×4 |
| 12 | LOW | SAFE | 8 | `scalar` | RP1×8 |
| 12 | LOW | SAFE | 15 | `schema-versioning` | RP1×15 |
| 12 | LOW | CAUTION | 2 | `segment-cdp` | E1, EA2 |
| 12 | LOW | SAFE | 15 | `semantic-versioning` | RP1×15 |
| 12 | LOW | SAFE | 8 | `sendblue/sendblue-notify` | RP1×8 |
| 12 | LOW | SAFE | 7 | `sequelize` | RP1×7 |
| 12 | LOW | SAFE | 2 | `shacl-core-validation-regression-testing` | AS3×2 |
| 12 | LOW | SAFE | 18 | `shadcn-ui` | RP1×18 |
| 12 | LOW | SAFE | 3 | `shopify` | SSRF3×2, EA3 |
| 12 | LOW | SAFE | 2 | `skill-check` | AS3×2 |
| 12 | LOW | SAFE | 2 | `smart-git-automation` | EA2×2 |
| 12 | LOW | SAFE | 5 | `soloknuckle` | RP1×5 |
| 12 | LOW | SAFE | 2 | `sqlx-sqlite-transactions` | AS3×2 |
| 12 | LOW | SAFE | 5 | `sst` | RP1×5 |
| 12 | LOW | SAFE | 8 | `storybook` | RP1×8 |
| 12 | LOW | SAFE | 8 | `stryker-js` | RP1×8 |
| 12 | LOW | SAFE | 2 | `support-ops` | AE4×2 |
| 12 | LOW | CAUTION | 14 | `svgo` | RP1×14 |
| 12 | LOW | SAFE | 9 | `swc` | RP1×9 |
| 12 | LOW | CAUTION | 3 | `tailwindcss` | RP1×3 |
| 12 | LOW | SAFE | 2 | `tauri-development` | AS3×2 |
| 12 | LOW | SAFE | 2 | `temporal` | RP1×2 |
| 12 | LOW | SAFE | 7 | `test-detect` | RP1×7 |
| 12 | LOW | SAFE | 6 | `tinacms` | RP1×6 |
| 12 | LOW | CAUTION | 9 | `trigger-dev` | RP1×9 |
| 12 | LOW | SAFE | 4 | `turborepo` | RP1×4 |
| 12 | LOW | SAFE | 7 | `turso-drizzle` | RP1×7 |
| 12 | LOW | SAFE | 2 | `tus-upload-offset-recovery-testing` | AS3×2 |
| 12 | LOW | SAFE | 16 | `typeorm` | RP1×16 |
| 12 | LOW | CAUTION | 5 | `typescript-patterns` | RP1×5 |
| 12 | LOW | SAFE | 5 | `ui-skills-root` | RP1×5 |
| 12 | LOW | SAFE | 2 | `unicode-grapheme-limit-testing` | AS3×2 |
| 12 | LOW | SAFE | 5 | `upgrading-expo` | RP1×5 |
| 12 | LOW | SAFE | 2 | `val-town` | E1, EA2 |
| 12 | LOW | SAFE | 6 | `vitepress` | RP1×6 |
| 12 | LOW | SAFE | 14 | `vitest` | RP1×14 |
| 12 | LOW | SAFE | 6 | `vitest-skill` | RP1×6 |
| 12 | LOW | SAFE | 2 | `wasm-component-wit-compatibility` | AS3×2 |
| 12 | LOW | SAFE | 2 | `waypoint-bio` | EA2×2 |
| 12 | LOW | SAFE | 5 | `web3-testing` | RP1×5 |
| 12 | LOW | SAFE | 3 | `webdriverio-skill` | RP1×3 |
| 12 | LOW | SAFE | 11 | `webpack` | RP1×11 |
| 12 | LOW | SAFE | 6 | `wireshark` | PE2×6 |
| 12 | LOW | SAFE | 2 | `xata` | E1, RP1 |
| 12 | LOW | SAFE | 2 | `xdg-autostart-entry-selection-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `xdg-dbus-activation-identity-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `xdg-desktop-entry-exec-contract-audit` | AS3×2 |
| 12 | LOW | SAFE | 2 | `xdg-desktop-entry-localized-key-resolution-testing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `xdg-desktop-id-precedence-testing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `xdg-icon-theme-fallback-testing` | AS3×2 |
| 12 | LOW | SAFE | 2 | `xdg-mime-default-handler-resolution-testing` | AS3×2 |
| 12 | LOW | SAFE | 10 | `youtube-intro-outro` | RP1×10 |
| 12 | LOW | SAFE | 2 | `zcode-delegate` | E1, RP1 |
| 12 | LOW | SAFE | 2 | `zip-filename-encoding-audit` | AS3×2 |
| 11 | LOW | SAFE | 2 | `3dsmax-scripting` | EA2×2 |
| 11 | LOW | SAFE | 2 | `agent-designer` | EA3, LP3 |
| 11 | LOW | SAFE | 2 | `approved-job-receipt` | EA2×2 |
| 11 | LOW | SAFE | 2 | `azure-cosmos-db-py` | TM3×2 |
| 11 | LOW | SAFE | 2 | `boring-marketing-brand-voice` | EA2×2 |
| 11 | LOW | SAFE | 2 | `boring-marketing-reviews` | EA2×2 |
| 11 | LOW | SAFE | 2 | `card-game` | EA3, EA4 |
| 11 | LOW | SAFE | 2 | `ccpa-compliance` | EA2×2 |
| 11 | LOW | SAFE | 2 | `cocomem` | EA2, EA3 |
| 11 | LOW | SAFE | 2 | `command-creator` | EA2, EA3 |
| 11 | LOW | SAFE | 2 | `company-values` | EA2×2 |
| 11 | LOW | CAUTION | 2 | `cookie-consent` | EA2×2 |
| 11 | LOW | SAFE | 2 | `cursor-delegate` | EA2×2 |
| 11 | LOW | SAFE | 2 | `day-book` | EA2×2 |
| 11 | LOW | SAFE | 2 | `email-systems` | EA2×2 |
| 11 | LOW | SAFE | 2 | `figma-designer` | EA2, EA3 |
| 11 | LOW | SAFE | 2 | `finishing-a-development-branch` | EA2×2 |
| 11 | LOW | SAFE | 2 | `free-design-resources` | EA2×2 |
| 11 | LOW | SAFE | 9 | `hf-mem` | RP1×9 |
| 11 | LOW | SAFE | 6 | `jev` | E1×6 |
| 11 | LOW | SAFE | 2 | `kickinpon` | EA2×2 |
| 11 | LOW | SAFE | 2 | `linkedin-skills` | EA2, EA3 |
| 11 | LOW | SAFE | 2 | `linktree-link-hub` | EA2×2 |
| 11 | LOW | SAFE | 3 | `mlops-mlflow` | E1×3 |
| 11 | LOW | SAFE | 6 | `originality-ai` | E1×6 |
| 11 | LOW | CAUTION | 5 | `plunk` | E1×4, SC2 |
| 11 | LOW | SAFE | 2 | `privacy-by-design` | EA2×2 |
| 11 | LOW | SAFE | 2 | `production-code-audit` | EA2×2 |
| 11 | LOW | SAFE | 2 | `python-pptx-generator` | EA2×2 |
| 11 | LOW | SAFE | 2 | `saas-authorization` | EA2×2 |
| 11 | LOW | CAUTION | 2 | `three-session-setup` | EA2×2 |
| 11 | LOW | SAFE | 2 | `using-git-worktrees` | EA2×2 |
| 11 | LOW | SAFE | 3 | `uv` | RP1×3 |
| 11 | LOW | SAFE | 2 | `visa-doc-translate` | EA2×2 |
| 11 | LOW | SAFE | 2 | `work-humanizer` | EA2×2 |
| 11 | LOW | SAFE | 2 | `write-design-md` | EA2×2 |
| 10 | LOW | SAFE | 2 | `13c-metabolic-flux` | EA3, LP3 |
| 10 | LOW | SAFE | 2 | `accessible-animation` | RP1×2 |
| 10 | LOW | SAFE | 2 | `ag-ui` | RP1×2 |
| 10 | LOW | CAUTION | 51 | `agentphone` | E1×51 |
| 10 | LOW | CAUTION | 2 | `appium` | RP1×2 |
| 10 | LOW | SAFE | 2 | `asset-inventory` | E1×2 |
| 10 | LOW | SAFE | 3 | `azure-aigateway` | E1×3 |
| 10 | LOW | SAFE | 3 | `azure-blob-storage` | E5×3 |
| 10 | LOW | SAFE | 2 | `azure-devops` | PE2×2 |
| 10 | LOW | CAUTION | 4 | `betterstack` | E1×4 |
| 10 | LOW | SAFE | 2 | `bmad-method` | RP1×2 |
| 10 | LOW | SAFE | 3 | `board-meeting` | RA2×3 |
| 10 | LOW | SAFE | 2 | `boring-marketing-ads-incrementality-check` | AST7, LP3 |
| 10 | LOW | SAFE | 5 | `boring-marketing-email-sequences` | E1×5 |
| 10 | LOW | CAUTION | 2 | `browserstack` | RP1×2 |
| 10 | LOW | SAFE | 8 | `cdn-setup` | E1×8 |
| 10 | LOW | SAFE | 6 | `cloudish` | E1×6 |
| 10 | LOW | SAFE | 2 | `context-save` | TR2×2 |
| 10 | LOW | SAFE | 3 | `ecc` | RA2×3 |
| 10 | LOW | SAFE | 2 | `ejentum-reasoning-harness` | RP1×2 |
| 10 | LOW | SAFE | 2 | `ember` | RP1×2 |
| 10 | LOW | SAFE | 2 | `expo-dev-client` | RP1×2 |
| 10 | LOW | SAFE | 2 | `expo-ui-jetpack-compose` | RP1×2 |
| 10 | LOW | SAFE | 2 | `expo-ui-swift-ui` | RP1×2 |
| 10 | LOW | SAFE | 3 | `fal-ai-media` | E1×3 |
| 10 | LOW | CAUTION | 2 | `flox-environments` | PE2×2 |
| 10 | LOW | CAUTION | 4 | `generate-nanobanana` | E1×4 |
| 10 | LOW | CAUTION | 2 | `github-actions-advanced` | RP1×2 |
| 10 | LOW | CAUTION | 1 | `hono-rpc` | RP1 |
| 10 | LOW | SAFE | 5 | `hunt-cors` | E1×5 |
| 10 | LOW | SAFE | 3 | `hunt-sharepoint` | E1×3 |
| 10 | LOW | SAFE | 4 | `image-generator` | E1×4 |
| 10 | LOW | SAFE | 4 | `image-ocr` | E1×4 |
| 10 | LOW | SAFE | 2 | `ink-cli` | RP1×2 |
| 10 | LOW | SAFE | 2 | `jev-social` | RP1×2 |
| 10 | LOW | SAFE | 7 | `keenable-search` | E1×7 |
| 10 | LOW | SAFE | 2 | `knowledge-ops` | AST7, LP3 |
| 10 | LOW | CAUTION | 3 | `liuguang-banlan-ui` | SC4×2, LP3 |
| 10 | LOW | SAFE | 2 | `load-balancer` | PE2×2 |
| 10 | LOW | SAFE | 1 | `mantine` | RP1 |
| 10 | LOW | SAFE | 9 | `markdown-new` | E1×9 |
| 10 | LOW | SAFE | 2 | `mastra` | RP1×2 |
| 10 | LOW | SAFE | 2 | `mcp-dependency-review` | RP1×2 |
| 10 | LOW | SAFE | 2 | `microsoft-docs` | RP1×2 |
| 10 | LOW | SAFE | 11 | `opsgenie` | E1×11 |
| 10 | LOW | SAFE | 2 | `orca-replay` | RP1×2 |
| 10 | LOW | SAFE | 2 | `packshot` | RP1×2 |
| 10 | LOW | SAFE | 2 | `parcel-coupon` | EA3, LP3 |
| 10 | LOW | SAFE | 2 | `partspec` | RP1×2 |
| 10 | LOW | SAFE | 2 | `pdf-ocr` | PE2×2 |
| 10 | LOW | SAFE | 2 | `performance-optimization` | RP1×2 |
| 10 | LOW | SAFE | 2 | `phaser-arcade-physics` | EA3, RP1 |
| 10 | LOW | SAFE | 12 | `placecall` | E1×12 |
| 10 | LOW | SAFE | 2 | `promptfoo` | RP1×2 |
| 10 | LOW | SAFE | 2 | `radix-ui-design-system` | RP1×2 |
| 10 | LOW | SAFE | 2 | `rag-architect` | AST7, LP3 |
| 10 | LOW | SAFE | 2 | `rea-growth` | EA2, EA3 |
| 10 | LOW | CAUTION | 2 | `react-native-reanimated` | RP1×2 |
| 10 | LOW | SAFE | 2 | `react-three-fiber` | RP1×2 |
| 10 | LOW | SAFE | 2 | `reverse-browser-automation` | RP1×2 |
| 10 | LOW | SAFE | 3 | `runway-ml` | E1×3 |
| 10 | LOW | SAFE | 3 | `saas-security-posture` | E1×3 |
| 10 | LOW | SAFE | 2 | `snyk` | RP1×2 |
| 10 | LOW | SAFE | 10 | `statuspage` | E1×10 |
| 10 | LOW | SAFE | 2 | `tanstack-start` | RP1×2 |
| 10 | LOW | SAFE | 2 | `tesseract` | PE2×2 |
| 10 | LOW | SAFE | 1 | `thirdweb` | RP1 |
| 10 | LOW | CAUTION | 4 | `tiktok-marketing` | E1×4 |
| 10 | LOW | SAFE | 2 | `time-machine-recovery` | PE2×2 |
| 10 | LOW | SAFE | 2 | `trip-coupon` | EA3, LP3 |
| 10 | LOW | SAFE | 2 | `turbopack` | RP1×2 |
| 10 | LOW | SAFE | 2 | `vercel-deployment` | RP1×2 |
| 10 | LOW | SAFE | 2 | `vscode-extension-guide-en` | RP1×2 |
| 10 | LOW | SAFE | 2 | `wagmi` | RP1×2 |
| 10 | LOW | SAFE | 2 | `wasm` | RP1×2 |
| 10 | LOW | SAFE | 2 | `wcag-audit-patterns` | RP1×2 |
| 10 | LOW | CAUTION | 7 | `webflow` | E1×7 |
| 10 | LOW | SAFE | 12 | `workers-best-practices` | E1×12 |
| 10 | LOW | SAFE | 2 | `write-a-skill` | EA3, LP3 |
| 10 | LOW | SAFE | 2 | `yazi` | PE2×2 |
| 10 | LOW | SAFE | 2 | `zed` | PE2×2 |
| 9 | LOW | SAFE | 2 | `agentic-verify` | RP1×2 |
| 9 | LOW | SAFE | 8 | `agentmail` | E1×8 |
| 9 | LOW | SAFE | 3 | `api-tester` | E1×3 |
| 9 | LOW | SAFE | 3 | `apk-reverse` | E1×3 |
| 9 | LOW | SAFE | 5 | `azure-storage-blob-py` | E5×5 |
| 9 | LOW | SAFE | 4 | `azure-storage-file-share-py` | E5×4 |
| 9 | LOW | SAFE | 5 | `clay` | E1×5 |
| 9 | LOW | SAFE | 1 | `code-review-sensei` | EA5 |
| 9 | LOW | SAFE | 2 | `curlshot` | E1×2 |
| 9 | LOW | CAUTION | 2 | `data-scraper-agent` | E1×2 |
| 9 | LOW | SAFE | 3 | `dataforseo-serp` | E1×3 |
| 9 | LOW | CAUTION | 2 | `design-how-make-motion` | LP3, SC1 |
| 9 | LOW | SAFE | 1 | `develop-web-game` | MP2 |
| 9 | LOW | SAFE | 1 | `devops-pipeline-builder` | EA5 |
| 9 | LOW | SAFE | 6 | `dns-management` | E1×6 |
| 9 | LOW | SAFE | 2 | `flux-model` | E1×2 |
| 9 | LOW | SAFE | 6 | `folklore-variant-evidence` | E1×6 |
| 9 | LOW | SAFE | 2 | `humanizer` | RA2×2 |
| 9 | LOW | SAFE | 2 | `hunt-business-logic` | E1×2 |
| 9 | LOW | SAFE | 2 | `hunt-nosqli` | E1×2 |
| 9 | LOW | SAFE | 3 | `hunt-spa-api` | E1×3 |
| 9 | LOW | SAFE | 2 | `jellyfin` | E1×2 |
| 9 | LOW | SAFE | 1 | `meeting-distiller-pro` | EA5 |
| 9 | LOW | SAFE | 3 | `npm-supply-chain-check` | E1×3 |
| 9 | LOW | CAUTION | 3 | `openai-realtime` | E1×3 |
| 9 | LOW | SAFE | 2 | `prometheus-alertmanager` | E1×2 |
| 9 | LOW | SAFE | 2 | `qrx` | E1×2 |
| 9 | LOW | SAFE | 2 | `quote-build` | OH3×2 |
| 9 | LOW | SAFE | 2 | `red-team-tools` | E1×2 |
| 9 | LOW | CAUTION | 3 | `rizamo-social-publishing` | E1×3 |
| 9 | LOW | SAFE | 2 | `rote` | RP1×2 |
| 9 | LOW | SAFE | 1 | `saas-pricing-strategist` | EA5 |
| 9 | LOW | SAFE | 2 | `sankhya-dashboard-html-jsp-custom-best-pratices` | RA2×2 |
| 9 | LOW | SAFE | 2 | `scientific-db-uspto-database` | E1×2 |
| 9 | LOW | SAFE | 5 | `scrapely-scrape` | E1×5 |
| 9 | LOW | CAUTION | 2 | `staticbox` | E1×2 |
| 9 | LOW | SAFE | 1 | `subagent-orchestrator` | RP1 |
| 9 | LOW | SAFE | 2 | `superset` | E1×2 |
| 9 | LOW | SAFE | 5 | `twitter-x-marketing` | E1×5 |
| 9 | LOW | SAFE | 6 | `uptime-robot` | E1×6 |
| 9 | LOW | SAFE | 4 | `waf-setup` | E1×4 |
| 9 | LOW | CAUTION | 3 | `zapier` | E1×3 |
| 9 | LOW | CAUTION | 4 | `zero-trust` | E1×4 |
| 8 | LOW | SAFE | 1 | `a2a` | EA2 |
| 8 | LOW | SAFE | 1 | `ab-test-analysis` | AE4 |
| 8 | LOW | SAFE | 1 | `accessible-list-reordering` | AS3 |
| 8 | LOW | CAUTION | 1 | `adaptyv` | EA2 |
| 8 | LOW | SAFE | 1 | `agent-memory-systems` | MP2 |
| 8 | LOW | SAFE | 1 | `agent-skill-guard` | AS3 |
| 8 | LOW | SAFE | 1 | `agent-sort` | AS3 |
| 8 | LOW | SAFE | 1 | `agent-squad` | EA4 |
| 8 | LOW | SAFE | 1 | `agent-squad/luna` | EA4 |
| 8 | LOW | SAFE | 2 | `ai-text-check` | E1×2 |
| 8 | LOW | CAUTION | 4 | `api-design-principles` | E1×4 |
| 8 | LOW | SAFE | 1 | `apify-youtube-transcript-scraper` | MP2 |
| 8 | LOW | SAFE | 1 | `asana-automation` | RA2 |
| 8 | LOW | SAFE | 3 | `async-python-patterns` | E1×3 |
| 8 | LOW | SAFE | 1 | `ats-job-hunter` | MP2 |
| 8 | LOW | SAFE | 1 | `attack-surface-analysis` | EA2 |
| 8 | LOW | SAFE | 1 | `aws-agentic-ai` | EA2 |
| 8 | LOW | SAFE | 1 | `aws-ec2` | RA2 |
| 8 | LOW | CAUTION | 6 | `axios` | E1×6 |
| 8 | LOW | SAFE | 1 | `azure-reliability` | EA2 |
| 8 | LOW | SAFE | 2 | `azure-storage` | E5×2 |
| 8 | LOW | SAFE | 4 | `b2b-hiring-intent-radar` | E1×4 |
| 8 | LOW | SAFE | 1 | `bamboohr-automation` | EA2 |
| 8 | LOW | SAFE | 1 | `better-colors` | AE4 |
| 8 | LOW | SAFE | 1 | `bgpt-paper-search` | EA4 |
| 8 | LOW | SAFE | 3 | `binary-diff` | E1×3 |
| 8 | LOW | SAFE | 3 | `boring-marketing-performance-review` | E1×3 |
| 8 | LOW | SAFE | 1 | `browser-bridge` | MP2 |
| 8 | LOW | CAUTION | 1 | `bull-mq` | RA2 |
| 8 | LOW | SAFE | 1 | `business-growth-skills` | AS3 |
| 8 | LOW | SAFE | 5 | `calendly-automation` | E1×5 |
| 8 | LOW | SAFE | 1 | `celery` | RA2 |
| 8 | LOW | SAFE | 1 | `ceo-advisor` | EA2 |
| 8 | LOW | SAFE | 3 | `cerebras` | E1×3 |
| 8 | LOW | SAFE | 5 | `chatcut-video-editor` | E1×5 |
| 8 | LOW | SAFE | 3 | `chord-market-calendar` | E1×3 |
| 8 | LOW | SAFE | 4 | `chord-onchain-trading` | E1×4 |
| 8 | LOW | SAFE | 5 | `chord-token-holders` | E1×5 |
| 8 | LOW | SAFE | 3 | `chord-token-safety-check` | E1×3 |
| 8 | LOW | SAFE | 1 | `ckw-design` | AE4 |
| 8 | LOW | SAFE | 1 | `cli-for-agents` | EA2 |
| 8 | LOW | SAFE | 1 | `commit` | EA2 |
| 8 | LOW | SAFE | 1 | `conductor-implement` | EA2 |
| 8 | LOW | SAFE | 1 | `context-fundamentals` | MP2 |
| 8 | LOW | SAFE | 1 | `css-custom-property-invalid-values` | AS3 |
| 8 | LOW | SAFE | 1 | `darkmoon-pentest` | EA2 |
| 8 | LOW | SAFE | 1 | `datawebot` | EA2 |
| 8 | LOW | SAFE | 1 | `date-input-calendar-values` | AS3 |
| 8 | LOW | SAFE | 3 | `defend-and-log` | E1×3 |
| 8 | LOW | SAFE | 1 | `design-taste-frontend` | EA2 |
| 8 | LOW | SAFE | 1 | `dev-team` | EA1 |
| 8 | LOW | SAFE | 1 | `developer-growth-analysis` | EA2 |
| 8 | LOW | SAFE | 1 | `devlog-poster` | EA2 |
| 8 | LOW | SAFE | 2 | `disaster-recovery` | E1×2 |
| 8 | LOW | SAFE | 4 | `doi-bibtex-retraction-audit` | E1×4 |
| 8 | LOW | SAFE | 1 | `duckdb-timestamptz-day-bounds` | AS3 |
| 8 | LOW | SAFE | 4 | `efficient-web-research` | E1×4 |
| 8 | LOW | SAFE | 1 | `elon-musk` | AE4 |
| 8 | LOW | SAFE | 1 | `emerging-techniques-model-merging` | AE4 |
| 8 | LOW | SAFE | 10 | `equibles` | E1×10 |
| 8 | LOW | SAFE | 1 | `executing-plans` | EA2 |
| 8 | LOW | SAFE | 1 | `executive-mentor` | AS3 |
| 8 | LOW | SAFE | 1 | `exploratory-data-analysis` | EA2 |
| 8 | LOW | SAFE | 2 | `expo-cicd-workflows` | E1, TR1 |
| 8 | LOW | CAUTION | 2 | `fal-ai` | E5×2 |
| 8 | LOW | SAFE | 1 | `file-write-crash-testing` | AS3 |
| 8 | LOW | SAFE | 1 | `finance-skills` | AS3 |
| 8 | LOW | SAFE | 3 | `fireworks-ai` | E1×3 |
| 8 | LOW | SAFE | 1 | `food-database-query` | AE4 |
| 8 | LOW | SAFE | 13 | `fxmacrodata` | E1×13 |
| 8 | LOW | SAFE | 1 | `gemini-api-cli` | EA2 |
| 8 | LOW | SAFE | 1 | `git-brief` | EA2 |
| 8 | LOW | SAFE | 1 | `git-sync-push` | EA2 |
| 8 | LOW | SAFE | 1 | `gitlab-ci-patterns` | EA2 |
| 8 | LOW | SAFE | 1 | `glasser` | EA2 |
| 8 | LOW | CAUTION | 3 | `groq` | E1×3 |
| 8 | LOW | SAFE | 2 | `groundsocial-subreddit-research` | E1×2 |
| 8 | LOW | SAFE | 2 | `helicone` | E1×2 |
| 8 | LOW | SAFE | 1 | `hermes-rubric-assessment-gate` | AS3 |
| 8 | LOW | SAFE | 1 | `hf-cloud-sagemaker-deployment-planner` | EA2 |
| 8 | LOW | SAFE | 1 | `hf-mcp` | RA2 |
| 8 | LOW | SAFE | 1 | `hig-components-layout` | MP2 |
| 8 | LOW | SAFE | 1 | `hmdb-database` | AE4 |
| 8 | LOW | SAFE | 1 | `inline-svg-fragment-ids` | AS3 |
| 8 | LOW | CAUTION | 1 | `inquirer` | EA2 |
| 8 | LOW | SAFE | 1 | `invariant-guard` | AE4 |
| 8 | LOW | SAFE | 1 | `jira-assistant` | RA2 |
| 8 | LOW | SAFE | 1 | `learn` | EA1 |
| 8 | LOW | SAFE | 2 | `limecrawl-tiktok-creator-vetting` | E1, EA3 |
| 8 | LOW | SAFE | 1 | `longbridge-derivatives` | AE4 |
| 8 | LOW | SAFE | 1 | `lookdev` | EA2 |
| 8 | LOW | SAFE | 1 | `lusor-phone` | AS3 |
| 8 | LOW | SAFE | 4 | `makepad-2-0-events` | E1×4 |
| 8 | LOW | CAUTION | 1 | `makepad-2-0-layout` | MP2 |
| 8 | LOW | SAFE | 1 | `makepad-platform` | MP2 |
| 8 | LOW | SAFE | 1 | `marketing-demand-acquisition` | RA2 |
| 8 | LOW | SAFE | 1 | `math-olympiad` | AE4 |
| 8 | LOW | SAFE | 1 | `mathguard` | AE4 |
| 8 | LOW | SAFE | 1 | `mcpmails-physical` | AS3 |
| 8 | LOW | SAFE | 1 | `memory-review` | MP1 |
| 8 | LOW | SAFE | 1 | `microsoft-foundry/models/deploy-model/customize` | EA2 |
| 8 | LOW | SAFE | 1 | `mimikflow-hot-leads-rundown` | AS3 |
| 8 | LOW | SAFE | 3 | `mobbin` | E1×3 |
| 8 | LOW | SAFE | 1 | `model-architecture-mamba` | AE4 |
| 8 | LOW | SAFE | 3 | `moltnode-chain-reader` | E1×3 |
| 8 | LOW | CAUTION | 1 | `monte-carlo-prevent` | AS3 |
| 8 | LOW | SAFE | 5 | `n8n-node-configuration` | E1×5 |
| 8 | LOW | CAUTION | 1 | `nanostores` | EA4 |
| 8 | LOW | SAFE | 1 | `networkx` | EA2 |
| 8 | LOW | SAFE | 1 | `notification-reminder-hub` | AS3 |
| 8 | LOW | SAFE | 4 | `notion` | E1×4 |
| 8 | LOW | SAFE | 8 | `nullclear-firewall` | E1×8 |
| 8 | LOW | SAFE | 12 | `nutrient-document-processing` | E1×12 |
| 8 | LOW | SAFE | 1 | `nutrition-analyzer` | AE4 |
| 8 | LOW | SAFE | 1 | `odoo-shopify-integration` | EA2 |
| 8 | LOW | SAFE | 1 | `omnipdf` | AS3 |
| 8 | LOW | SAFE | 1 | `openai-docs` | EA2 |
| 8 | LOW | SAFE | 3 | `openapi-spec-generation` | E1×3 |
| 8 | LOW | SAFE | 4 | `passive-recon` | E1×4 |
| 8 | LOW | SAFE | 1 | `payments-received` | AS3 |
| 8 | LOW | SAFE | 1 | `payroll-finance` | AS3 |
| 8 | LOW | SAFE | 1 | `performance-management` | AS3 |
| 8 | LOW | SAFE | 1 | `performance-reviewer` | EA4 |
| 8 | LOW | SAFE | 1 | `plugin-dev-agent-creator` | RA2 |
| 8 | LOW | SAFE | 1 | `policy-acknowledgement` | AS3 |
| 8 | LOW | SAFE | 1 | `policy-library` | AS3 |
| 8 | LOW | SAFE | 1 | `post-quantum-crypto-research` | AS3 |
| 8 | LOW | SAFE | 1 | `post-training-simpo` | AE4 |
| 8 | LOW | SAFE | 1 | `powershell-json-timestamp-roundtrip` | AS3 |
| 8 | LOW | SAFE | 1 | `powershell-native-exit-propagation` | AS3 |
| 8 | LOW | SAFE | 1 | `powershell-process-argument-list` | AS3 |
| 8 | LOW | SAFE | 1 | `powershell-whatif-child-process` | AS3 |
| 8 | LOW | SAFE | 1 | `pr` | AS3 |
| 8 | LOW | SAFE | 1 | `pre-boarding` | AS3 |
| 8 | LOW | SAFE | 1 | `project-artifact` | EA2 |
| 8 | LOW | SAFE | 1 | `puppeteer` | OH3 |
| 8 | LOW | SAFE | 1 | `pyiceberg-schema-field-identity` | AS3 |
| 8 | LOW | SAFE | 1 | `python-argparse-forwarded-options` | AS3 |
| 8 | LOW | SAFE | 1 | `python-csv-newline-preservation` | AS3 |
| 8 | LOW | SAFE | 1 | `python-sqlite-batch-returning` | AS3 |
| 8 | LOW | SAFE | 1 | `python-sqlite-transaction-control` | AS3 |
| 8 | LOW | SAFE | 1 | `python-testing` | EA2 |
| 8 | LOW | SAFE | 1 | `python-zip-resource-lifetimes` | AS3 |
| 8 | LOW | SAFE | 1 | `pytorch` | EA1 |
| 8 | LOW | SAFE | 1 | `ra-qm-skills` | AS3 |
| 8 | LOW | SAFE | 1 | `radare2` | TM3 |
| 8 | LOW | SAFE | 1 | `rag-engineer` | MP2 |
| 8 | LOW | SAFE | 1 | `react-testing` | AS3 |
| 8 | LOW | SAFE | 1 | `recursive-decision-ledger` | EA2 |
| 8 | LOW | SAFE | 1 | `regulatory-threat-model` | AS3 |
| 8 | LOW | SAFE | 1 | `responsive-table-scroll-boundaries` | AS3 |
| 8 | LOW | SAFE | 3 | `restosignals` | E1×3 |
| 8 | LOW | SAFE | 1 | `rust-flate2-gzip-members` | AS3 |
| 8 | LOW | SAFE | 1 | `rust-petgraph-node-index-lifetimes` | AS3 |
| 8 | LOW | SAFE | 1 | `rust-reqwest-etag-revalidation` | AS3 |
| 8 | LOW | SAFE | 1 | `rust-serde-partial-updates` | AS3 |
| 8 | LOW | SAFE | 1 | `rust-slice-duplicate-key-ranges` | AS3 |
| 8 | LOW | SAFE | 1 | `sales-profit-health-audit` | EA2 |
| 8 | LOW | SAFE | 1 | `scientific-writing` | AE4 |
| 8 | LOW | SAFE | 1 | `sea-legal-citation-research` | EA2 |
| 8 | LOW | SAFE | 1 | `seaborn` | AE4 |
| 8 | LOW | SAFE | 1 | `self-improving-agent` | MP1 |
| 8 | LOW | SAFE | 2 | `sendblue/sendblue-api` | E1×2 |
| 8 | LOW | SAFE | 1 | `seo-aeo-blog-writer` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-content-cluster` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-content-quality-auditor` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-internal-linking` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-keyword-research` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-landing-page-writer` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-meta-description-generator` | AS3 |
| 8 | LOW | SAFE | 1 | `seo-aeo-schema-generator` | AS3 |
| 8 | LOW | SAFE | 1 | `server-management` | PE2 |
| 8 | LOW | SAFE | 1 | `short-video-distribution` | EA2 |
| 8 | LOW | SAFE | 1 | `skill-share` | EA2 |
| 8 | LOW | SAFE | 1 | `soundtrack` | EA2 |
| 8 | LOW | SAFE | 7 | `sparkray` | E1×7 |
| 8 | LOW | SAFE | 1 | `sql-running-totals-tied-order` | AS3 |
| 8 | LOW | CAUTION | 3 | `ssr-migration` | E1×3 |
| 8 | LOW | SAFE | 1 | `statistical-power` | AE4 |
| 8 | LOW | CAUTION | 1 | `stripe-supabase-billing-guard` | EA2 |
| 8 | LOW | SAFE | 4 | `studiorouter` | E1×4 |
| 8 | LOW | SAFE | 1 | `supercov` | EA2 |
| 8 | LOW | SAFE | 1 | `talivia-agent-kit` | EA2 |
| 8 | LOW | CAUTION | 1 | `tanstack-query` | EA4 |
| 8 | LOW | SAFE | 6 | `tapline-search-api` | E1×6 |
| 8 | LOW | SAFE | 1 | `terraform-iac` | EA2 |
| 8 | LOW | SAFE | 1 | `testmu-embody` | EA2 |
| 8 | LOW | CAUTION | 1 | `tinybird` | EA4 |
| 8 | LOW | SAFE | 1 | `track-management` | RA2 |
| 8 | LOW | SAFE | 1 | `typescript-isolated-declaration-exports` | AS3 |
| 8 | LOW | SAFE | 1 | `unslop-review` | EA2 |
| 8 | LOW | SAFE | 6 | `unusual-whales-api` | E1×6 |
| 8 | LOW | SAFE | 1 | `wasp-add-feature` | AS3 |
| 8 | LOW | SAFE | 9 | `x-api` | E1×9 |
| 8 | LOW | SAFE | 1 | `xarray-coordinate-alignment` | AS3 |
| 8 | LOW | SAFE | 1 | `xlsx-formula-cache-verification` | AS3 |
| 7 | LOW | SAFE | 1 | `360-feedback-system` | EA2 |
| 7 | LOW | SAFE | 1 | `a2a-card-lint` | RP1 |
| 7 | LOW | SAFE | 1 | `a2ui` | RP1 |
| 7 | LOW | SAFE | 1 | `aas-compose-stack` | EA2 |
| 7 | LOW | SAFE | 1 | `aas-discover` | EA2 |
| 7 | LOW | SAFE | 1 | `aas-review-stack` | EA2 |
| 7 | LOW | SAFE | 1 | `accounting-software-selection` | EA2 |
| 7 | LOW | SAFE | 1 | `acp-feed-lint` | RP1 |
| 7 | LOW | SAFE | 1 | `ad-campaign-analyzer` | EA2 |
| 7 | LOW | SAFE | 1 | `adhx` | P4 |
| 7 | LOW | SAFE | 1 | `aeo` | LP3 |
| 7 | LOW | SAFE | 1 | `agent-decision-receipts` | LP3 |
| 7 | LOW | SAFE | 1 | `agent-launcher-orchestrator` | LP3 |
| 7 | LOW | SAFE | 1 | `agent-security-hardening` | TR2 |
| 7 | LOW | SAFE | 1 | `agent-storefront-lint` | RP1 |
| 7 | LOW | SAFE | 1 | `agent-workflow-designer` | LP3 |
| 7 | LOW | SAFE | 1 | `agents-langchain` | RP1 |
| 7 | LOW | SAFE | 1 | `agentscope` | RP1 |
| 7 | LOW | SAFE | 1 | `ai-engineer` | EA2 |
| 7 | LOW | CAUTION | 1 | `ai-sdk` | RP1 |
| 7 | LOW | SAFE | 1 | `aks-cost-optimization` | EA2 |
| 7 | LOW | SAFE | 1 | `ansible` | PE2 |
| 7 | LOW | SAFE | 1 | `anti-ui-slop` | RP1 |
| 7 | LOW | SAFE | 2 | `api-load-tester` | E1×2 |
| 7 | LOW | SAFE | 1 | `api-patterns` | LP3 |
| 7 | LOW | CAUTION | 2 | `api-sdk-generator` | E1×2 |
| 7 | LOW | SAFE | 1 | `api-testing-observability-api-mock` | SSRF2 |
| 7 | LOW | SAFE | 2 | `api-versioning` | E1×2 |
| 7 | LOW | SAFE | 1 | `apple-hig-expert` | LP3 |
| 7 | LOW | SAFE | 1 | `application-performance-performance-optimization` | EA2 |
| 7 | LOW | SAFE | 1 | `arcmira-find-quotes` | EA2 |
| 7 | LOW | CAUTION | 1 | `arquiteto-de-empresa` | LP3 |
| 7 | LOW | CAUTION | 1 | `ascii-animation` | RP1 |
| 7 | LOW | CAUTION | 1 | `atelier-ui` | EA4 |
| 7 | LOW | SAFE | 1 | `atlassian-admin` | LP3 |
| 7 | LOW | SAFE | 1 | `au-privacy-adm-compliance` | RP1 |
| 7 | LOW | SAFE | 1 | `audit-preparation` | EA2 |
| 7 | LOW | SAFE | 1 | `aws-advisor` | LP3 |
| 7 | LOW | SAFE | 1 | `aws-sqs` | EA2 |
| 7 | LOW | SAFE | 1 | `azure-cloud-architect` | LP3 |
| 7 | LOW | SAFE | 1 | `backend-development-feature-development` | EA2 |
| 7 | LOW | CAUTION | 1 | `bash-pro` | PE2 |
| 7 | LOW | SAFE | 1 | `batch-processor` | EA2 |
| 7 | LOW | SAFE | 1 | `behavioral-modes` | RA2 |
| 7 | LOW | SAFE | 1 | `better-interface` | EA2 |
| 7 | LOW | SAFE | 1 | `bevy` | PE2 |
| 7 | LOW | CAUTION | 2 | `bigcommerce` | E1×2 |
| 7 | LOW | SAFE | 2 | `boring-marketing-lead-magnet` | E1×2 |
| 7 | LOW | SAFE | 1 | `boring-marketing-long-form-article` | EA2 |
| 7 | LOW | SAFE | 2 | `boring-marketing-newsletter` | E1×2 |
| 7 | LOW | SAFE | 1 | `boring-marketing-pitch-the-fix` | EA2 |
| 7 | LOW | SAFE | 1 | `boring-marketing-service-area-pages` | LP3 |
| 7 | LOW | CAUTION | 1 | `brand-kit-print-collateral` | EA2 |
| 7 | LOW | SAFE | 1 | `brooks-lint` | RP1 |
| 7 | LOW | SAFE | 1 | `btai` | EA2 |
| 7 | LOW | SAFE | 1 | `build-ui` | EA2 |
| 7 | LOW | SAFE | 1 | `business-email-template` | EA2 |
| 7 | LOW | SAFE | 1 | `business-name-fit` | EA2 |
| 7 | LOW | SAFE | 1 | `business-website-setup` | EA2 |
| 7 | LOW | SAFE | 1 | `calibrate-first` | PE2 |
| 7 | LOW | SAFE | 1 | `campaign-analytics` | LP3 |
| 7 | LOW | SAFE | 1 | `cantera` | LP3 |
| 7 | LOW | SAFE | 1 | `chaos-engineering` | LP3 |
| 7 | LOW | SAFE | 1 | `chief-ai-officer-advisor` | LP3 |
| 7 | LOW | SAFE | 1 | `chisle` | RP1 |
| 7 | LOW | SAFE | 1 | `churn-prevention` | EA2 |
| 7 | LOW | SAFE | 1 | `cis-benchmarks` | RP1 |
| 7 | LOW | SAFE | 1 | `ciso-advisor` | LP3 |
| 7 | LOW | SAFE | 2 | `citation-management` | E1×2 |
| 7 | LOW | CAUTION | 1 | `clarity-gate` | EA2 |
| 7 | LOW | SAFE | 1 | `clinical-reports` | LP3 |
| 7 | LOW | SAFE | 1 | `cloud-finops` | LP3 |
| 7 | LOW | SAFE | 1 | `cloudflare-workers-expert` | RP1 |
| 7 | LOW | SAFE | 1 | `cma-orphaned-resources` | LP3 |
| 7 | LOW | SAFE | 1 | `cmmc-readiness` | EA2 |
| 7 | LOW | SAFE | 1 | `cmo-advisor` | EA2 |
| 7 | LOW | SAFE | 1 | `code-complexity-scanner` | RP1 |
| 7 | LOW | SAFE | 1 | `code-documenter` | RP1 |
| 7 | LOW | SAFE | 1 | `code-of-conduct` | EA2 |
| 7 | LOW | SAFE | 1 | `code-polish` | EA2 |
| 7 | LOW | SAFE | 1 | `code-review` | EA2 |
| 7 | LOW | SAFE | 1 | `codex-review` | RP1 |
| 7 | LOW | SAFE | 1 | `cohesivity` | EA2 |
| 7 | LOW | SAFE | 1 | `color-motion` | RP1 |
| 7 | LOW | SAFE | 1 | `commandcode-delegate` | EA2 |
| 7 | LOW | SAFE | 1 | `commercial-forecaster` | LP3 |
| 7 | LOW | SAFE | 1 | `commercial-policy` | LP3 |
| 7 | LOW | SAFE | 1 | `competitor-profiling` | EA2 |
| 7 | LOW | SAFE | 1 | `component-canvas` | EA2 |
| 7 | LOW | SAFE | 1 | `component-flattening-analysis` | P4 |
| 7 | LOW | SAFE | 1 | `compose-multiplatform-patterns` | RA2 |
| 7 | LOW | SAFE | 1 | `confluence-expert` | LP3 |
| 7 | LOW | SAFE | 1 | `content-coverage` | P4 |
| 7 | LOW | SAFE | 1 | `content-creator` | LP3 |
| 7 | LOW | SAFE | 1 | `content-humanizer` | LP3 |
| 7 | LOW | SAFE | 1 | `content-production` | LP3 |
| 7 | LOW | SAFE | 1 | `context-agent` | LP3 |
| 7 | LOW | SAFE | 1 | `context-guardian` | LP3 |
| 7 | LOW | SAFE | 1 | `context7-auto-research` | RP1 |
| 7 | LOW | SAFE | 1 | `core-web-vitals` | RP1 |
| 7 | LOW | CAUTION | 1 | `council-multi-model` | LP3 |
| 7 | LOW | SAFE | 1 | `court` | LP3 |
| 7 | LOW | SAFE | 1 | `cowork-to-code-bridge` | TM3 |
| 7 | LOW | SAFE | 1 | `cpo-advisor` | EA2 |
| 7 | LOW | SAFE | 1 | `cro` | EA2 |
| 7 | LOW | CAUTION | 1 | `cucumber-skill` | RP1 |
| 7 | LOW | SAFE | 1 | `culture-architect` | EA2 |
| 7 | LOW | SAFE | 1 | `customs-trade-compliance` | EA2 |
| 7 | LOW | SAFE | 1 | `cutline-drops` | EA2 |
| 7 | LOW | SAFE | 1 | `database-design` | LP3 |
| 7 | LOW | SAFE | 1 | `deer-flow` | RP1 |
| 7 | LOW | SAFE | 1 | `deja-reflect` | RP1 |
| 7 | LOW | SAFE | 1 | `dependency-updater` | RP1 |
| 7 | LOW | SAFE | 1 | `deployment-engineer` | EA2 |
| 7 | LOW | SAFE | 1 | `deprecation-and-migration` | RP1 |
| 7 | LOW | SAFE | 1 | `derive-tests` | EA2 |
| 7 | LOW | SAFE | 1 | `design-theme-guide` | EA2 |
| 7 | LOW | SAFE | 1 | `dev-session` | EA2 |
| 7 | LOW | SAFE | 1 | `diagram-animation` | RP1 |
| 7 | LOW | SAFE | 2 | `discover-azure-skills` | E1×2 |
| 7 | LOW | SAFE | 2 | `dlt` | E1×2 |
| 7 | LOW | SAFE | 1 | `docusaurus` | RP1 |
| 7 | LOW | SAFE | 1 | `domain-migration` | LP3 |
| 7 | LOW | SAFE | 1 | `dora-readiness` | LP3 |
| 7 | LOW | SAFE | 1 | `draw-io` | LP3 |
| 7 | LOW | SAFE | 1 | `drei` | RP1 |
| 7 | LOW | SAFE | 1 | `dropthehassle-publish` | RP1 |
| 7 | LOW | SAFE | 1 | `ecc-guide` | EA2 |
| 7 | LOW | SAFE | 2 | `edgrapi` | E1×2 |
| 7 | LOW | SAFE | 1 | `electric-sql` | RP1 |
| 7 | LOW | SAFE | 1 | `electron` | RP1 |
| 7 | LOW | SAFE | 1 | `emblemai-crypto-wallet` | RP1 |
| 7 | LOW | SAFE | 1 | `esm` | OH3 |
| 7 | LOW | SAFE | 1 | `eu-ai-act-specialist` | LP3 |
| 7 | LOW | SAFE | 1 | `evidence-hygiene` | EA2 |
| 7 | LOW | SAFE | 1 | `exa-search` | RP1 |
| 7 | LOW | SAFE | 1 | `excalibur` | RP1 |
| 7 | LOW | SAFE | 1 | `excalidraw-studio` | LP3 |
| 7 | LOW | SAFE | 1 | `excel-analysis` | OH3 |
| 7 | LOW | SAFE | 1 | `exceljs` | EA2 |
| 7 | LOW | SAFE | 1 | `expense-accounting` | EA2 |
| 7 | LOW | SAFE | 1 | `expo-migrate-module` | EA2 |
| 7 | LOW | SAFE | 1 | `expo-router` | EA2 |
| 7 | LOW | CAUTION | 1 | `expo-tailwind-setup` | RP1 |
| 7 | LOW | SAFE | 1 | `faf-wizard` | RP1 |
| 7 | LOW | SAFE | 1 | `favicon` | PE2 |
| 7 | LOW | SAFE | 1 | `fda-consultant-specialist` | LP3 |
| 7 | LOW | SAFE | 1 | `feedback-mastery` | EA2 |
| 7 | LOW | SAFE | 1 | `feraterra-arena-trading` | TR2 |
| 7 | LOW | SAFE | 1 | `ffmpeg` | PE2 |
| 7 | LOW | SAFE | 1 | `filming-software` | EA2 |
| 7 | LOW | SAFE | 1 | `financial-analyst` | LP3 |
| 7 | LOW | SAFE | 1 | `firecrawl-scraper` | RP1 |
| 7 | LOW | SAFE | 1 | `firewall-config` | PE2 |
| 7 | LOW | SAFE | 1 | `five-whys` | EA2 |
| 7 | LOW | SAFE | 2 | `floo` | E1×2 |
| 7 | LOW | SAFE | 1 | `flowhunt-skill` | RP1 |
| 7 | LOW | SAFE | 1 | `flowkit` | LP3 |
| 7 | LOW | SAFE | 2 | `footval-follow-matches-and-tables` | E1×2 |
| 7 | LOW | SAFE | 2 | `footval-scout-and-rank-players` | E1×2 |
| 7 | LOW | SAFE | 2 | `footval-stats-and-transfer-news` | E1×2 |
| 7 | LOW | SAFE | 2 | `footval-value-and-compare-players` | E1×2 |
| 7 | LOW | SAFE | 1 | `form-cro` | EA2 |
| 7 | LOW | SAFE | 1 | `foundation-models-on-device` | EA2 |
| 7 | LOW | SAFE | 1 | `frontend-data-contracts` | RP1 |
| 7 | LOW | SAFE | 1 | `frontend-observability` | RP1 |
| 7 | LOW | SAFE | 1 | `frontend-optimistic-mutations` | RP1 |
| 7 | LOW | SAFE | 1 | `frontend-ui-dark-ts` | RP1 |
| 7 | LOW | SAFE | 1 | `game-universe-studio` | LP3 |
| 7 | LOW | SAFE | 1 | `gbp-local-seo-intent` | EA2 |
| 7 | LOW | CAUTION | 1 | `gemini-interactions-api` | EA2 |
| 7 | LOW | SAFE | 1 | `generate` | RP1 |
| 7 | LOW | SAFE | 1 | `geo-fundamentals` | LP3 |
| 7 | LOW | SAFE | 1 | `global-chat-agent-discovery` | RP1 |
| 7 | LOW | SAFE | 1 | `grade-iterate` | LP3 |
| 7 | LOW | SAFE | 1 | `graph-query` | EA2 |
| 7 | LOW | CAUTION | 1 | `graphql` | RP1 |
| 7 | LOW | SAFE | 1 | `greatpages-landing-page` | EA2 |
| 7 | LOW | SAFE | 1 | `grok-agents` | EA2 |
| 7 | LOW | SAFE | 1 | `gsap-web` | RP1 |
| 7 | LOW | SAFE | 1 | `handover` | EA2 |
| 7 | LOW | SAFE | 1 | `happy-dom` | RP1 |
| 7 | LOW | SAFE | 1 | `harper` | PE2 |
| 7 | LOW | SAFE | 1 | `hig-platforms` | EA2 |
| 7 | LOW | SAFE | 1 | `hig-project-context` | RA2 |
| 7 | LOW | SAFE | 1 | `homelab-network-readiness` | EA2 |
| 7 | LOW | SAFE | 1 | `hub-run` | EA2 |
| 7 | LOW | SAFE | 1 | `huggingface-vision-trainer` | LP3 |
| 7 | LOW | SAFE | 1 | `hugo-to-markdown` | LP3 |
| 7 | LOW | SAFE | 2 | `hunter-io` | E1×2 |
| 7 | LOW | SAFE | 1 | `i18n-localization` | LP3 |
| 7 | LOW | SAFE | 1 | `image-compare` | RP1 |
| 7 | LOW | SAFE | 1 | `imagemagick` | PE2 |
| 7 | LOW | SAFE | 1 | `incremental-implementation` | RP1 |
| 7 | LOW | SAFE | 1 | `infinity` | EA2 |
| 7 | LOW | SAFE | 1 | `information-security-manager-iso27001` | LP3 |
| 7 | LOW | SAFE | 1 | `instructree` | RP1 |
| 7 | LOW | SAFE | 1 | `intent-driven-development` | EA2 |
| 7 | LOW | SAFE | 1 | `internal-linking` | LP3 |
| 7 | LOW | SAFE | 1 | `interview-coach` | RP1 |
| 7 | LOW | SAFE | 1 | `inventory-stock-reconciliation` | EA2 |
| 7 | LOW | SAFE | 1 | `isometric-animation` | RP1 |
| 7 | LOW | SAFE | 1 | `javascript-animation` | RP1 |
| 7 | LOW | SAFE | 1 | `kegg-database` | LP3 |
| 7 | LOW | SAFE | 1 | `kinetic-typography` | RP1 |
| 7 | LOW | SAFE | 1 | `kling-cli` | RP1 |
| 7 | LOW | SAFE | 1 | `kubernetes-architect` | EA2 |
| 7 | LOW | SAFE | 1 | `kubernetes-operator` | LP3 |
| 7 | LOW | SAFE | 1 | `landing` | LP3 |
| 7 | LOW | SAFE | 1 | `leadsets-decision-makers` | EA2 |
| 7 | LOW | SAFE | 1 | `leiloeiro-avaliacao` | LP3 |
| 7 | LOW | SAFE | 1 | `leiloeiro-edital` | LP3 |
| 7 | LOW | SAFE | 1 | `leiloeiro-ia` | LP3 |
| 7 | LOW | SAFE | 1 | `leiloeiro-juridico` | LP3 |
| 7 | LOW | SAFE | 1 | `leiloeiro-mercado` | LP3 |
| 7 | LOW | SAFE | 1 | `leiloeiro-risco` | LP3 |
| 7 | LOW | SAFE | 1 | `lightpanda-browser` | RP1 |
| 7 | LOW | SAFE | 1 | `linkedin-analytics` | EA2 |
| 7 | LOW | SAFE | 1 | `linkedin-content` | LP3 |
| 7 | LOW | SAFE | 1 | `liteparse` | PE2 |
| 7 | LOW | SAFE | 1 | `lm-studio-subagents` | E1 |
| 7 | LOW | SAFE | 1 | `lmnr` | RP1 |
| 7 | LOW | SAFE | 1 | `logic-lens` | RP1 |
| 7 | LOW | CAUTION | 1 | `logistics-exception-management` | EA2 |
| 7 | LOW | SAFE | 1 | `logo-animation` | RP1 |
| 7 | LOW | SAFE | 1 | `logo-image-design` | EA2 |
| 7 | LOW | SAFE | 1 | `longbridge` | RP1 |
| 7 | LOW | SAFE | 1 | `loop-me` | EA2 |
| 7 | LOW | SAFE | 1 | `lottie-animation` | RP1 |
| 7 | LOW | SAFE | 1 | `lower-thirds` | RP1 |
| 7 | LOW | SAFE | 1 | `macos-menubar-tuist-app` | RA2 |
| 7 | LOW | SAFE | 2 | `makepad-splash` | E1×2 |
| 7 | LOW | SAFE | 1 | `malloy` | RP1 |
| 7 | LOW | SAFE | 1 | `marine-carbonate-chemistry` | LP3 |
| 7 | LOW | SAFE | 1 | `market-research` | LP3 |
| 7 | LOW | SAFE | 1 | `marketing-context` | LP3 |
| 7 | LOW | SAFE | 1 | `marketing-ops` | LP3 |
| 7 | LOW | SAFE | 1 | `mcp-registry-lint` | RP1 |
| 7 | LOW | SAFE | 1 | `mcp-server-builder` | LP3 |
| 7 | LOW | SAFE | 1 | `mcp-wire-check` | RP1 |
| 7 | LOW | SAFE | 1 | `medical-device-software` | LP3 |
| 7 | LOW | SAFE | 2 | `mercury-mcp` | E1×2 |
| 7 | LOW | SAFE | 1 | `metric-reconciliation` | LP3 |
| 7 | LOW | SAFE | 1 | `micro-interaction` | RP1 |
| 7 | LOW | SAFE | 1 | `migrate` | RP1 |
| 7 | LOW | SAFE | 1 | `monorepo-manager` | RP1 |
| 7 | LOW | SAFE | 1 | `moyu` | EA2 |
| 7 | LOW | SAFE | 1 | `ms-access` | PE2 |
| 7 | LOW | SAFE | 1 | `multi-source-search` | LP3 |
| 7 | LOW | SAFE | 1 | `multimodal-whisper` | PE2 |
| 7 | LOW | CAUTION | 2 | `n8n-code-javascript` | E1×2 |
| 7 | LOW | CAUTION | 1 | `n8n-subworkflows` | EA4 |
| 7 | LOW | SAFE | 1 | `named-persona-adversarial-review` | EA2 |
| 7 | LOW | CAUTION | 1 | `nats-messaging` | EA2 |
| 7 | LOW | SAFE | 1 | `neurokit2` | EA2 |
| 7 | LOW | SAFE | 1 | `nia-teams-agent-bridge` | EA2 |
| 7 | LOW | SAFE | 1 | `nis2-readiness` | LP3 |
| 7 | LOW | SAFE | 1 | `nmrglue` | LP3 |
| 7 | LOW | SAFE | 1 | `not-a-vibe-coder` | EA2 |
| 7 | LOW | SAFE | 1 | `nsfw-ai-spicyapi` | EA2 |
| 7 | LOW | CAUTION | 1 | `nuxt` | RP1 |
| 7 | LOW | SAFE | 1 | `nvm` | PE2 |
| 7 | LOW | SAFE | 1 | `observability-cloud-planning` | EA2 |
| 7 | LOW | SAFE | 1 | `observability-designer` | LP3 |
| 7 | LOW | CAUTION | 1 | `observability-setup` | RP1 |
| 7 | LOW | SAFE | 1 | `omp-delegate` | EA2 |
| 7 | LOW | SAFE | 1 | `open-dynamic-workflows` | RP1 |
| 7 | LOW | SAFE | 1 | `openclips-video-ads` | RP1 |
| 7 | LOW | SAFE | 1 | `outdated-advice-check` | EA2 |
| 7 | LOW | SAFE | 1 | `page-transition-animation` | RP1 |
| 7 | LOW | SAFE | 1 | `pake` | PE2 |
| 7 | LOW | SAFE | 1 | `particle-system` | RP1 |
| 7 | LOW | CAUTION | 1 | `party-ledger-reconciliation` | EA2 |
| 7 | LOW | SAFE | 1 | `passport-js` | EA2 |
| 7 | LOW | SAFE | 1 | `payload-cms` | RP1 |
| 7 | LOW | SAFE | 1 | `payment-accounting` | EA2 |
| 7 | LOW | SAFE | 2 | `pb-hooks` | E1×2 |
| 7 | LOW | CAUTION | 1 | `pdf-anthropic` | LP3 |
| 7 | LOW | SAFE | 1 | `peer-review` | LP3 |
| 7 | LOW | SAFE | 1 | `peoplesearch-b2b-enrichment` | RP1 |
| 7 | LOW | SAFE | 1 | `perf-astro` | RP1 |
| 7 | LOW | SAFE | 1 | `performance-engineer` | EA2 |
| 7 | LOW | SAFE | 1 | `pglite` | RP1 |
| 7 | LOW | SAFE | 1 | `pgvector` | RP1 |
| 7 | LOW | SAFE | 1 | `phaser` | EA4 |
| 7 | LOW | CAUTION | 1 | `pipedream` | EA2 |
| 7 | LOW | SAFE | 1 | `plan-writing` | RP1 |
| 7 | LOW | SAFE | 1 | `planning-and-task-breakdown` | EA2 |
| 7 | LOW | SAFE | 1 | `plasmo` | RP1 |
| 7 | LOW | SAFE | 1 | `platform-factory` | EA2 |
| 7 | LOW | SAFE | 1 | `portable-writing-profile` | EA2 |
| 7 | LOW | SAFE | 1 | `post-training-verl` | RP1 |
| 7 | LOW | SAFE | 1 | `pptx-posters` | OH3 |
| 7 | LOW | SAFE | 1 | `prd-to-issues` | EA2 |
| 7 | LOW | SAFE | 1 | `presentation-deck` | EA2 |
| 7 | LOW | SAFE | 1 | `pricing-strategist` | LP3 |
| 7 | LOW | SAFE | 1 | `product-discovery` | LP3 |
| 7 | LOW | SAFE | 1 | `product-research` | LP3 |
| 7 | LOW | SAFE | 1 | `purchase-accounting` | EA2 |
| 7 | LOW | SAFE | 1 | `pycalphad` | LP3 |
| 7 | LOW | SAFE | 2 | `pytest-skill` | E1×2 |
| 7 | LOW | SAFE | 1 | `pywinauto` | EA4 |
| 7 | LOW | SAFE | 1 | `qdrant` | RP1 |
| 7 | LOW | SAFE | 1 | `qms-audit-expert` | LP3 |
| 7 | LOW | SAFE | 1 | `quality-documentation-manager` | LP3 |
| 7 | LOW | SAFE | 1 | `qurl-private-review` | EA2 |
| 7 | LOW | SAFE | 1 | `rails-security` | TM3 |
| 7 | LOW | SAFE | 1 | `recallmax` | RP1 |
| 7 | LOW | SAFE | 1 | `receipt-accounting` | EA2 |
| 7 | LOW | SAFE | 1 | `receipts` | EA2 |
| 7 | LOW | SAFE | 1 | `recharts` | RP1 |
| 7 | LOW | SAFE | 1 | `recsys-pipeline-architect` | RP1 |
| 7 | LOW | SAFE | 1 | `redis-patterns` | EA4 |
| 7 | LOW | SAFE | 1 | `regulatory-affairs-head` | LP3 |
| 7 | LOW | SAFE | 1 | `request-refactor-plan` | RP1 |
| 7 | LOW | SAFE | 1 | `requesting-code-review` | EA2 |
| 7 | LOW | SAFE | 1 | `requirements-clarity` | EA2 |
| 7 | LOW | SAFE | 1 | `research-finance` | LP3 |
| 7 | LOW | SAFE | 1 | `research-summarizer` | LP3 |
| 7 | LOW | SAFE | 1 | `restate` | RP1 |
| 7 | LOW | CAUTION | 1 | `revealjs` | RP1 |
| 7 | LOW | SAFE | 1 | `revenue-operations` | LP3 |
| 7 | LOW | SAFE | 1 | `rfp-responder` | LP3 |
| 7 | LOW | SAFE | 1 | `rich-elicitation` | EA2 |
| 7 | LOW | SAFE | 1 | `rsbuild` | RP1 |
| 7 | LOW | SAFE | 1 | `runbook-generator` | LP3 |
| 7 | LOW | SAFE | 1 | `salary-wage-accounting` | EA2 |
| 7 | LOW | SAFE | 1 | `sales-enablement` | EA2 |
| 7 | LOW | SAFE | 1 | `sandbox-migrate-to-next` | RP1 |
| 7 | LOW | SAFE | 1 | `scenario-war-room` | LP3 |
| 7 | LOW | SAFE | 1 | `scientific-brainstorming` | LP3 |
| 7 | LOW | SAFE | 1 | `scientific-critical-thinking` | EA2 |
| 7 | LOW | SAFE | 1 | `scrcpy` | PE2 |
| 7 | LOW | CAUTION | 1 | `screenshots` | RP1 |
| 7 | LOW | CAUTION | 1 | `secrets-management` | RP1 |
| 7 | LOW | SAFE | 1 | `senior-pm` | LP3 |
| 7 | LOW | SAFE | 1 | `seo` | RP1 |
| 7 | LOW | SAFE | 1 | `seo-fundamentals` | LP3 |
| 7 | LOW | SAFE | 1 | `seo-image-gen` | P7 |
| 7 | LOW | SAFE | 1 | `setsuzei-japan-tax-savings` | RP1 |
| 7 | LOW | SAFE | 1 | `setup-ts-deep-modules` | RP1 |
| 7 | LOW | SAFE | 1 | `shader-glsl` | RP1 |
| 7 | LOW | SAFE | 1 | `shark` | LP3 |
| 7 | LOW | SAFE | 1 | `ship-check` | EA2 |
| 7 | LOW | SAFE | 1 | `shipping-artifacts` | EA2 |
| 7 | LOW | SAFE | 1 | `skill-architect` | LP3 |
| 7 | LOW | SAFE | 1 | `skill-issue` | RP1 |
| 7 | LOW | SAFE | 1 | `skill-rails-upgrade` | EA2 |
| 7 | LOW | SAFE | 1 | `skill-tester/assets/sample-skill` | LP3 |
| 7 | LOW | SAFE | 1 | `skipfish` | PE2 |
| 7 | LOW | SAFE | 1 | `slack-bot-builder` | EA2 |
| 7 | LOW | CAUTION | 6 | `slack-gif-creator` | SC1×4, SC4×2 |
| 7 | LOW | SAFE | 1 | `slo-architect` | LP3 |
| 7 | LOW | SAFE | 1 | `social` | EA2 |
| 7 | LOW | SAFE | 1 | `socialclaw` | RP1 |
| 7 | LOW | SAFE | 1 | `solo-founder-gtm` | EA2 |
| 7 | LOW | SAFE | 1 | `soul-check` | EA2 |
| 7 | LOW | SAFE | 1 | `source-driven-development` | EA2 |
| 7 | LOW | SAFE | 1 | `sox` | EA2 |
| 7 | LOW | CAUTION | 1 | `spec-to-3d` | RP1 |
| 7 | LOW | SAFE | 1 | `spreadsheet` | PE2 |
| 7 | LOW | SAFE | 1 | `sqlite` | PE2 |
| 7 | LOW | SAFE | 1 | `squirrel` | RP1 |
| 7 | LOW | SAFE | 1 | `stable-baselines3` | EA2 |
| 7 | LOW | SAFE | 1 | `stagehand` | RP1 |
| 7 | LOW | SAFE | 1 | `step-ca` | PE2 |
| 7 | LOW | SAFE | 1 | `stitch-loop` | RP1 |
| 7 | LOW | SAFE | 1 | `strategic-alignment` | LP3 |
| 7 | LOW | SAFE | 1 | `strict-api` | EA2 |
| 7 | LOW | SAFE | 1 | `structmint-automation` | EA2 |
| 7 | LOW | SAFE | 1 | `super-code/c` | EA2 |
| 7 | LOW | CAUTION | 1 | `svelte` | RP1 |
| 7 | LOW | SAFE | 1 | `svg-animation` | RP1 |
| 7 | LOW | SAFE | 1 | `sybil-local-studio-test-t3-mobile` | LP3 |
| 7 | LOW | SAFE | 2 | `system-prompt-lookup` | E1×2 |
| 7 | LOW | SAFE | 1 | `talking-head-b-roll` | RP1 |
| 7 | LOW | SAFE | 1 | `taste` | RP1 |
| 7 | LOW | SAFE | 1 | `tavily-web` | RP1 |
| 7 | LOW | SAFE | 1 | `tds-booking-payment` | EA2 |
| 7 | LOW | SAFE | 1 | `tech-stack-evaluator` | LP3 |
| 7 | LOW | SAFE | 1 | `telegram-export` | P4 |
| 7 | LOW | CAUTION | 1 | `telegram-mini-app` | EA2 |
| 7 | LOW | SAFE | 1 | `tellurium` | LP3 |
| 7 | LOW | SAFE | 1 | `test-generator` | RP1 |
| 7 | LOW | SAFE | 1 | `testrail` | RP1 |
| 7 | LOW | SAFE | 1 | `theharvester` | PE2 |
| 7 | LOW | SAFE | 1 | `threejs-animation` | EA4 |
| 7 | LOW | SAFE | 1 | `tlc-discover` | EA2 |
| 7 | LOW | SAFE | 1 | `tlc-tickets` | EA2 |
| 7 | LOW | SAFE | 1 | `tmux` | EA2 |
| 7 | LOW | SAFE | 1 | `token-budget-advisor` | EA2 |
| 7 | LOW | SAFE | 1 | `token-card` | RP1 |
| 7 | LOW | SAFE | 1 | `tool-use-guardian` | RP1 |
| 7 | LOW | SAFE | 2 | `torchdrug` | E1×2 |
| 7 | LOW | SAFE | 1 | `traderspy-position-check` | P4 |
| 7 | LOW | SAFE | 1 | `traderspy-technical-analysis` | P4 |
| 7 | LOW | SAFE | 1 | `traderspy-trading-signals` | P4 |
| 7 | LOW | SAFE | 1 | `triton` | E1 |
| 7 | LOW | SAFE | 1 | `trivy` | PE2 |
| 7 | LOW | SAFE | 1 | `trtc-push` | RA2 |
| 7 | LOW | SAFE | 1 | `tsup` | RP1 |
| 7 | LOW | SAFE | 1 | `understand-explain` | EA2 |
| 7 | LOW | SAFE | 1 | `unpolish-ai-writing` | RP1 |
| 7 | LOW | SAFE | 1 | `unship` | RP1 |
| 7 | LOW | CAUTION | 2 | `urql` | E1×2 |
| 7 | LOW | SAFE | 1 | `user-research` | EA2 |
| 7 | LOW | SAFE | 1 | `uxui-principles` | RP1 |
| 7 | LOW | SAFE | 1 | `velero` | PE2 |
| 7 | LOW | SAFE | 1 | `vibecode-launch-audit` | RP1 |
| 7 | LOW | SAFE | 1 | `video-beat-board` | LP3 |
| 7 | LOW | SAFE | 1 | `video-director` | LP3 |
| 7 | LOW | SAFE | 1 | `videodb-skills` | RP1 |
| 7 | LOW | SAFE | 2 | `vidmoat-editing` | E1×2 |
| 7 | LOW | CAUTION | 1 | `viem` | RP1 |
| 7 | LOW | SAFE | 1 | `vpe-advisor` | LP3 |
| 7 | LOW | SAFE | 1 | `vs-and-alternatives` | EA2 |
| 7 | LOW | CAUTION | 1 | `wails` | PE2 |
| 7 | LOW | SAFE | 1 | `wealthville-pool-scoring` | RP1 |
| 7 | LOW | SAFE | 1 | `web-vitals-analyzer` | RP1 |
| 7 | LOW | SAFE | 1 | `webhook-security` | EA2 |
| 7 | LOW | SAFE | 1 | `webmcp-lint` | RP1 |
| 7 | LOW | SAFE | 1 | `webrouter-research` | EA4 |
| 7 | LOW | SAFE | 1 | `weekly-review` | LP3 |
| 7 | LOW | SAFE | 1 | `whatweb` | PE2 |
| 7 | LOW | SAFE | 1 | `whiteboard-animation` | RP1 |
| 7 | LOW | CAUTION | 1 | `wix-to-react` | RP1 |
| 7 | LOW | SAFE | 1 | `worktree-guide` | EA2 |
| 7 | LOW | SAFE | 1 | `worktrunk` | EA2 |
| 7 | LOW | SAFE | 1 | `wrap-up` | LP3 |
| 7 | LOW | SAFE | 1 | `x-twitter-growth` | LP3 |
| 7 | LOW | SAFE | 1 | `x-twitter-scraper` | RP1 |
| 7 | LOW | SAFE | 1 | `x402-bazaar-check` | RP1 |
| 7 | LOW | SAFE | 1 | `x402-cors-and-tags-check` | RP1 |
| 7 | LOW | SAFE | 1 | `x402-wire-watch` | RP1 |
| 7 | LOW | SAFE | 1 | `xbox-codemode` | RP1 |
| 7 | LOW | SAFE | 1 | `xss-detection` | PE2 |
| 7 | LOW | CAUTION | 1 | `yjs` | RP1 |
| 7 | LOW | SAFE | 1 | `yoruba-localization-testing` | EA2 |
| 7 | LOW | SAFE | 1 | `youtube-full` | RP1 |
| 7 | LOW | SAFE | 1 | `youtube-transcription` | PE2 |
| 6 | LOW | SAFE | 1 | `access` | RA2 |
| 6 | LOW | SAFE | 1 | `actix-web` | E1 |
| 6 | LOW | CAUTION | 1 | `agent-protocol` | RA2 |
| 6 | LOW | SAFE | 1 | `agentsvc` | E1 |
| 6 | LOW | CAUTION | 4 | `alphasift` | EA3×4 |
| 6 | LOW | CAUTION | 1 | `analytics` | TM3 |
| 6 | LOW | SAFE | 1 | `anti-sycophancy` | RA2 |
| 6 | LOW | SAFE | 1 | `appdeploy` | E1 |
| 6 | LOW | SAFE | 1 | `astrbot` | RA2 |
| 6 | LOW | SAFE | 1 | `audit-logging` | E1 |
| 6 | LOW | SAFE | 1 | `awesome-tools` | E1 |
| 6 | LOW | SAFE | 1 | `aws-cdk-development` | RP1 |
| 6 | LOW | SAFE | 1 | `axum` | E1 |
| 6 | LOW | SAFE | 1 | `azure-cli` | E5 |
| 6 | LOW | SAFE | 1 | `baserow` | E1 |
| 6 | LOW | SAFE | 1 | `blueprint` | RA2 |
| 6 | LOW | SAFE | 1 | `boxfor-deploy` | E1 |
| 6 | LOW | SAFE | 1 | `break` | OH3 |
| 6 | LOW | SAFE | 1 | `browser-use` | RP1 |
| 6 | LOW | SAFE | 1 | `bun` | E1 |
| 6 | LOW | CAUTION | 1 | `canny` | E1 |
| 6 | LOW | SAFE | 1 | `carbium-solana-api` | E1 |
| 6 | LOW | SAFE | 1 | `chi` | E1 |
| 6 | LOW | SAFE | 1 | `chief-of-staff` | RA2 |
| 6 | LOW | SAFE | 1 | `circleci` | E5 |
| 6 | LOW | SAFE | 1 | `clickhouse` | E1 |
| 6 | LOW | SAFE | 1 | `dagster` | RP1 |
| 6 | LOW | SAFE | 1 | `deployment-pipeline-design` | E1 |
| 6 | LOW | SAFE | 1 | `dextrading-copy-trading` | E1 |
| 6 | LOW | SAFE | 1 | `directory-listing-liveness-audit` | E1 |
| 6 | LOW | SAFE | 1 | `django` | TM3 |
| 6 | LOW | SAFE | 1 | `domain-name-finder` | E1 |
| 6 | LOW | SAFE | 1 | `doom-pay` | E1 |
| 6 | LOW | SAFE | 1 | `doordash-order-playbooks` | RA2 |
| 6 | LOW | SAFE | 1 | `drugbank-database` | RA2 |
| 6 | LOW | SAFE | 1 | `duckdb` | RA2 |
| 6 | LOW | SAFE | 1 | `elasticsearch-search` | E1 |
| 6 | LOW | CAUTION | 1 | `encore` | E1 |
| 6 | LOW | SAFE | 1 | `eu-einvoicing-en16931-compliance` | E1 |
| 6 | LOW | CAUTION | 1 | `express` | E1 |
| 6 | LOW | SAFE | 1 | `face-search` | E1 |
| 6 | LOW | SAFE | 1 | `find-matching-tenders` | E1 |
| 6 | LOW | SAFE | 1 | `gcp-waf-reliability` | E1 |
| 6 | LOW | SAFE | 1 | `geo-prospect` | RA2 |
| 6 | LOW | SAFE | 1 | `getyoutubetranscript` | E1 |
| 6 | LOW | SAFE | 1 | `github-actions` | E5 |
| 6 | LOW | SAFE | 1 | `gleam` | E1 |
| 6 | LOW | SAFE | 1 | `go-echo` | E1 |
| 6 | LOW | SAFE | 1 | `go-fiber` | E1 |
| 6 | LOW | CAUTION | 1 | `grpc` | E1 |
| 6 | LOW | CAUTION | 1 | `hapi` | E1 |
| 6 | LOW | SAFE | 1 | `html-injection-testing` | E1 |
| 6 | LOW | SAFE | 1 | `huggingface-papers` | E1 |
| 6 | LOW | CAUTION | 1 | `hunt-dom` | E1 |
| 6 | LOW | SAFE | 1 | `hunt-rag-vector` | E1 |
| 6 | LOW | SAFE | 1 | `infrastructure-modal` | E1 |
| 6 | LOW | SAFE | 1 | `install-cli` | RA2 |
| 6 | LOW | SAFE | 1 | `kyverno` | E1 |
| 6 | LOW | SAFE | 1 | `llama-cpp` | E1 |
| 6 | LOW | CAUTION | 1 | `mailtrap-email-integration` | E1 |
| 6 | LOW | SAFE | 1 | `mailtrap-managing-contacts` | E1 |
| 6 | LOW | SAFE | 1 | `mailtrap-sending-emails` | E1 |
| 6 | LOW | CAUTION | 1 | `maps-geolocation` | E1 |
| 6 | LOW | SAFE | 1 | `maxia` | E1 |
| 6 | LOW | SAFE | 1 | `minimind` | E1 |
| 6 | LOW | SAFE | 1 | `mlx-vlm` | E1 |
| 6 | LOW | SAFE | 1 | `model-serving-kubernetes` | E1 |
| 6 | LOW | SAFE | 1 | `moneyprinterturbo` | E1 |
| 6 | LOW | SAFE | 1 | `moodle-external-api-development` | E1 |
| 6 | LOW | SAFE | 1 | `nestjs` | E1 |
| 6 | LOW | SAFE | 1 | `odoo-rpc-api` | E1 |
| 6 | LOW | SAFE | 1 | `openclaw` | E1 |
| 6 | LOW | SAFE | 1 | `oursmeme-bnb-perp-mcp` | E1 |
| 6 | LOW | SAFE | 1 | `packopt` | E1 |
| 6 | LOW | SAFE | 1 | `patentfig` | E1 |
| 6 | LOW | SAFE | 1 | `pc-parts-sold-prices` | E1 |
| 6 | LOW | SAFE | 1 | `perq` | E1 |
| 6 | LOW | SAFE | 1 | `phoenix` | E1 |
| 6 | LOW | SAFE | 1 | `pi-web-search` | E1 |
| 6 | LOW | SAFE | 1 | `postgresql` | OH3 |
| 6 | LOW | SAFE | 1 | `posthog` | E1 |
| 6 | LOW | SAFE | 1 | `python-packaging` | RA2 |
| 6 | LOW | SAFE | 1 | `ray` | E1 |
| 6 | LOW | SAFE | 1 | `ruff` | RP1 |
| 6 | LOW | CAUTION | 1 | `shopify-apps` | SSRF3 |
| 6 | LOW | SAFE | 1 | `spiderfoot` | RA2 |
| 6 | LOW | SAFE | 1 | `spring-boot` | E1 |
| 6 | LOW | SAFE | 1 | `springboot-verification` | TM3 |
| 6 | LOW | SAFE | 1 | `startup-credits` | E1 |
| 6 | LOW | SAFE | 1 | `stirling-pdf` | E1 |
| 6 | LOW | SAFE | 1 | `suprsonic-watch-video` | E1 |
| 6 | LOW | SAFE | 1 | `suprsonic-web-data` | E1 |
| 6 | LOW | SAFE | 1 | `symfony` | E1 |
| 6 | LOW | SAFE | 1 | `timemoat` | E1 |
| 6 | LOW | SAFE | 1 | `tokenization-huggingface-tokenizers` | OH3 |
| 6 | LOW | SAFE | 1 | `transcriptfetch` | E1 |
| 6 | LOW | SAFE | 1 | `triage-validation` | E1 |
| 6 | LOW | SAFE | 1 | `ty` | RP1 |
| 6 | LOW | SAFE | 1 | `vaultwarden` | E1 |
| 6 | LOW | SAFE | 1 | `veida-image-studio` | E1 |
| 6 | LOW | SAFE | 1 | `verifeed-skillguard` | E1 |
| 6 | LOW | SAFE | 1 | `vibers-code-review` | E1 |
| 6 | LOW | SAFE | 1 | `youtube-transcript` | E1 |
| 6 | LOW | SAFE | 1 | `zipkin` | E1 |
| 5 | LOW | SAFE | 1 | `agentapigate-web-data-mcp` | E1 |
| 5 | LOW | SAFE | 1 | `ai-pipeline-orchestration` | E1 |
| 5 | LOW | SAFE | 1 | `ai-release-hunter` | E1 |
| 5 | LOW | SAFE | 1 | `ai-sre-incident-response` | E1 |
| 5 | LOW | SAFE | 1 | `altorank` | RA2 |
| 5 | LOW | SAFE | 1 | `android-clean-architecture` | E1 |
| 5 | LOW | CAUTION | 1 | `api-rate-limit-handler` | E1 |
| 5 | LOW | CAUTION | 1 | `applicationinsights-web-ts` | E1 |
| 5 | LOW | CAUTION | 1 | `appsmith` | E1 |
| 5 | LOW | CAUTION | 1 | `artillery` | E1 |
| 5 | LOW | CAUTION | 1 | `azure-functions` | E1 |
| 5 | LOW | SAFE | 1 | `azure-mgmt-apicenter-dotnet` | E1 |
| 5 | LOW | SAFE | 1 | `bowmark` | E1 |
| 5 | LOW | SAFE | 1 | `breach-data` | E1 |
| 5 | LOW | SAFE | 1 | `buywhere-product-catalog` | E1 |
| 5 | LOW | CAUTION | 1 | `cloudinary` | E1 |
| 5 | LOW | SAFE | 1 | `crisp` | E1 |
| 5 | LOW | SAFE | 1 | `gget` | E1 |
| 5 | LOW | SAFE | 1 | `google-ai-studio` | E5 |
| 5 | LOW | SAFE | 2 | `headroom` | E1, SC2 |
| 5 | LOW | SAFE | 1 | `heygen-api` | E1 |
| 5 | LOW | SAFE | 1 | `hotapi` | E1 |
| 5 | LOW | SAFE | 2 | `iskillz` | EA3×2 |
| 5 | LOW | SAFE | 1 | `jq` | E1 |
| 5 | LOW | CAUTION | 1 | `kaizen` | E1 |
| 5 | LOW | CAUTION | 1 | `kotlin-multiplatform` | E1 |
| 5 | LOW | SAFE | 2 | `landing-page-design` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-aircraft` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-animals-and-objects` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-buildings` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-commands` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-design-models` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-engines` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-find-constructions-and-parts` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-flexible-parts` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-format` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-lifts-and-linkages` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-motion-studies` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-nova` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-ports-and-contracts` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-reference` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-snot-construction` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-spacecraft` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-suspension-steering` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-technic` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-transmissions` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-vehicles` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-write-plans` | EA3×2 |
| 5 | LOW | SAFE | 2 | `ldraw-xray` | EA3×2 |
| 5 | LOW | CAUTION | 1 | `lemon-squeezy` | E1 |
| 5 | LOW | SAFE | 1 | `libreoffice/base` | E1 |
| 5 | LOW | SAFE | 1 | `libreoffice/calc` | E1 |
| 5 | LOW | SAFE | 1 | `libreoffice/draw` | E1 |
| 5 | LOW | SAFE | 1 | `libreoffice/impress` | E1 |
| 5 | LOW | SAFE | 1 | `libreoffice/writer` | E1 |
| 5 | LOW | SAFE | 1 | `llm-api-purity-check` | E1 |
| 5 | LOW | SAFE | 1 | `m365-agents-dotnet` | E1 |
| 5 | LOW | SAFE | 1 | `m365-agents-py` | E1 |
| 5 | LOW | SAFE | 1 | `maltego-transforms` | E1 |
| 5 | LOW | SAFE | 1 | `marko` | E1 |
| 5 | LOW | SAFE | 1 | `microsoft-azure-webjobs-extensions-authentication-events-dotnet` | E1 |
| 5 | LOW | SAFE | 1 | `mintlify` | E1 |
| 5 | LOW | CAUTION | 1 | `mkdocs` | E1 |
| 5 | LOW | SAFE | 2 | `model-compression-exploration` | EA3×2 |
| 5 | LOW | SAFE | 1 | `molykit` | E1 |
| 5 | LOW | CAUTION | 1 | `n8n-expression-syntax` | E1 |
| 5 | LOW | SAFE | 1 | `ngrok` | E1 |
| 5 | LOW | SAFE | 1 | `nitrosend-email-platform-migration` | E1 |
| 5 | LOW | SAFE | 1 | `nitrosend-klaviyo-migration` | E1 |
| 5 | LOW | SAFE | 1 | `nitrosend-mailchimp-migration` | E1 |
| 5 | LOW | SAFE | 1 | `nitrosend-shopify-email-marketing` | E1 |
| 5 | LOW | SAFE | 1 | `open-banking-io` | E1 |
| 5 | LOW | SAFE | 1 | `openapi-spec-generator` | E1 |
| 5 | LOW | SAFE | 1 | `openviking` | E1 |
| 5 | LOW | SAFE | 1 | `pagespeed-enhancer` | E1 |
| 5 | LOW | SAFE | 1 | `perplexity-api` | E1 |
| 5 | LOW | SAFE | 1 | `postman-newman-automation` | E1 |
| 5 | LOW | SAFE | 1 | `prediction-markets` | E1 |
| 5 | LOW | SAFE | 1 | `prefect` | E1 |
| 5 | LOW | SAFE | 2 | `ralph-loop-yylo` | EA3×2 |
| 5 | LOW | SAFE | 1 | `replicate` | E1 |
| 5 | LOW | SAFE | 1 | `robius-app-architecture` | RA2 |
| 5 | LOW | SAFE | 1 | `runbook-creation` | E1 |
| 5 | LOW | SAFE | 1 | `sendgrid` | E1 |
| 5 | LOW | SAFE | 1 | `sequenzy-email-marketing` | E1 |
| 5 | LOW | SAFE | 1 | `serply-search-mcp` | E1 |
| 5 | LOW | SAFE | 3 | `simpy` | AST7×3 |
| 5 | LOW | SAFE | 1 | `soundza` | E1 |
| 5 | LOW | SAFE | 1 | `together-ai` | E1 |
| 5 | LOW | SAFE | 1 | `traxy-outbound` | E1 |
| 5 | LOW | SAFE | 1 | `us-property-data` | E1 |
| 5 | LOW | SAFE | 1 | `web-research` | E1 |
| 5 | LOW | SAFE | 2 | `working-with-coreai` | EA3×2 |
| 4 | LOW | SAFE | 1 | `adversarial-reviewer` | PE1 |
| 4 | LOW | SAFE | 1 | `apify-reddit-scraper` | PE1 |
| 4 | LOW | SAFE | 1 | `busabase` | PE1 |
| 3 | LOW | SAFE | 1 | `ai-behavior-trees-utility-ai` | EA3 |
| 3 | LOW | SAFE | 1 | `audio-design` | EA3 |
| 3 | LOW | SAFE | 1 | `bevy-ecs` | EA3 |
| 3 | LOW | SAFE | 1 | `camera-systems` | EA3 |
| 3 | LOW | SAFE | 1 | `create-game-assets` | EA3 |
| 3 | LOW | SAFE | 1 | `cross-source-metric-reconciliation` | EA3 |
| 3 | LOW | SAFE | 1 | `deepchem` | AST7 |
| 3 | LOW | SAFE | 1 | `defold-core` | EA3 |
| 3 | LOW | SAFE | 1 | `dialogue-systems` | EA3 |
| 3 | LOW | SAFE | 1 | `doc-chaser-lite` | EA3 |
| 3 | LOW | SAFE | 1 | `ebitengine-game` | EA3 |
| 3 | LOW | SAFE | 1 | `employment-contract-templates` | EA3 |
| 3 | LOW | SAFE | 1 | `fastmcp` | RP1 |
| 3 | LOW | SAFE | 1 | `fps-shooter` | EA3 |
| 3 | LOW | SAFE | 1 | `frontend-blueprint` | EA3 |
| 3 | LOW | SAFE | 1 | `game-ai` | EA3 |
| 3 | LOW | SAFE | 1 | `game-docs` | EA3 |
| 3 | LOW | SAFE | 1 | `game-feel` | EA3 |
| 3 | LOW | SAFE | 1 | `game-jam` | EA3 |
| 3 | LOW | SAFE | 1 | `game-ui-ux` | EA3 |
| 3 | LOW | SAFE | 1 | `gamedev-performance-optimization` | EA3 |
| 3 | LOW | SAFE | 1 | `gamedev-router` | EA3 |
| 3 | LOW | SAFE | 1 | `geopandas` | AST7 |
| 3 | LOW | SAFE | 1 | `godot-2d-movement` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-3d-essentials` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-animation` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-audio` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-csharp` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-export` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-gdscript` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-gdscript-headless-testing` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-multiplayer` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-nodes-scenes` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-physics` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-resources` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-shaders` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-signals-groups` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-tilemap` | EA3 |
| 3 | LOW | SAFE | 1 | `godot-ui-control` | EA3 |
| 3 | LOW | SAFE | 1 | `hig-components-controls` | EA3 |
| 3 | LOW | SAFE | 1 | `hig-components-system` | EA3 |
| 3 | LOW | SAFE | 1 | `i18n-sync` | EA3 |
| 3 | LOW | SAFE | 1 | `imagera-media` | EA3 |
| 3 | LOW | SAFE | 1 | `input-systems` | EA3 |
| 3 | LOW | SAFE | 1 | `itch-publish` | EA3 |
| 3 | LOW | SAFE | 1 | `jev-memory` | EA3 |
| 3 | LOW | SAFE | 1 | `lead-signals` | EA3 |
| 3 | LOW | SAFE | 1 | `level-design` | EA3 |
| 3 | LOW | SAFE | 1 | `loopy` | EA3 |
| 3 | LOW | SAFE | 1 | `love2d-core` | EA3 |
| 3 | LOW | SAFE | 1 | `make-ugc` | EA3 |
| 3 | LOW | SAFE | 1 | `marketing-council` | EA3 |
| 3 | LOW | SAFE | 1 | `mary4beauty` | EA3 |
| 3 | LOW | SAFE | 1 | `mcd-secret-menu-lab` | EA3 |
| 3 | LOW | SAFE | 1 | `multi-agent-brainstorming` | EA3 |
| 3 | LOW | SAFE | 1 | `nidooffice` | EA3 |
| 3 | LOW | SAFE | 1 | `odoo-upgrade-advisor` | EA3 |
| 3 | LOW | SAFE | 1 | `odw` | TR1 |
| 3 | LOW | SAFE | 1 | `osint-investigation` | EA3 |
| 3 | LOW | SAFE | 1 | `pangolinfo-amazon-data-research` | EA3 |
| 3 | LOW | SAFE | 1 | `physics-tuning` | EA3 |
| 3 | LOW | SAFE | 1 | `platformer` | EA3 |
| 3 | LOW | SAFE | 1 | `pro-launch` | EA3 |
| 3 | LOW | SAFE | 1 | `procedural-gen` | EA3 |
| 3 | LOW | SAFE | 1 | `prompt-engineer` | EA3 |
| 3 | LOW | SAFE | 1 | `prototype-fast` | EA3 |
| 3 | LOW | SAFE | 1 | `puzzle` | EA3 |
| 3 | LOW | SAFE | 1 | `pygame-core` | EA3 |
| 3 | LOW | SAFE | 1 | `recruit` | EA3 |
| 3 | LOW | SAFE | 1 | `reddit-rules-first` | EA3 |
| 3 | LOW | SAFE | 1 | `roast` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-characters` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-luau` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-networking` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-physics` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-simulator-economy` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-studio-workflow` | EA3 |
| 3 | LOW | SAFE | 1 | `roblox-ui` | EA3 |
| 3 | LOW | SAFE | 1 | `roguelike` | EA3 |
| 3 | LOW | SAFE | 1 | `rpg` | EA3 |
| 3 | LOW | SAFE | 1 | `save-systems` | EA3 |
| 3 | LOW | SAFE | 1 | `sfxmint` | EA3 |
| 3 | LOW | SAFE | 1 | `shader-programming` | EA3 |
| 3 | LOW | SAFE | 1 | `shuffle-social-calendar` | EA3 |
| 3 | LOW | SAFE | 1 | `spec-driven-loop` | EA3 |
| 3 | LOW | SAFE | 1 | `sql-injection-testing` | EA3 |
| 3 | LOW | SAFE | 1 | `steam-publish` | EA3 |
| 3 | LOW | SAFE | 1 | `survival-crafting` | EA3 |
| 3 | LOW | SAFE | 1 | `tower-defense` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-animation` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-build-pipeline` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-build-size` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-csharp-scripting` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-input-system` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-navmesh` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-physics` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-scriptableobjects` | EA3 |
| 3 | LOW | SAFE | 1 | `unity-tilemap-2d` | EA3 |
| 3 | LOW | SAFE | 1 | `unreal-behavior-trees` | EA3 |
| 3 | LOW | SAFE | 1 | `unreal-blueprints` | EA3 |
| 3 | LOW | SAFE | 1 | `unreal-cpp-gameplay` | EA3 |
| 3 | LOW | SAFE | 1 | `unreal-enhanced-input` | EA3 |
| 3 | LOW | SAFE | 1 | `unreal-niagara` | EA3 |
| 3 | LOW | SAFE | 1 | `unreal-packaging` | EA3 |
| 3 | LOW | SAFE | 1 | `visual-novel` | EA3 |
| 3 | LOW | SAFE | 1 | `web-access` | EA3 |
| 3 | LOW | SAFE | 1 | `yolf` | EA3 |
| 0 | LOW | SAFE | 0 | `00-andruia-consultant` | — |
| 0 | LOW | CAUTION | 0 | `10-andruia-skill-smith` | — |
| 0 | LOW | SAFE | 0 | `100-looks` | — |
| 0 | LOW | CAUTION | 0 | `20-andruia-niche-intelligence` | — |
| 0 | LOW | SAFE | 0 | `3d-web-experience` | — |
| 0 | LOW | SAFE | 0 | `3dsmax-rendering` | — |
| 0 | LOW | SAFE | 0 | `3dstudio-ai-render` | — |
| 0 | LOW | SAFE | 0 | `a2a-protocol` | — |
| 0 | LOW | SAFE | 0 | `a4a` | — |
| 0 | LOW | SAFE | 0 | `ab-test-setup` | — |
| 0 | LOW | SAFE | 0 | `ab-testing` | — |
| 0 | LOW | SAFE | 0 | `abc-xyz-segmentation` | — |
| 0 | LOW | CAUTION | 0 | `ably` | — |
| 0 | LOW | SAFE | 0 | `academic-cv-builder` | — |
| 0 | LOW | SAFE | 0 | `academy-guide` | — |
| 0 | LOW | SAFE | 0 | `accept-session` | — |
| 0 | LOW | SAFE | 0 | `acceptance-orchestrator` | — |
| 0 | LOW | SAFE | 0 | `access-matrix` | — |
| 0 | LOW | SAFE | 0 | `accessibility-auditor` | — |
| 0 | LOW | SAFE | 0 | `accessibility-engineering` | — |
| 0 | LOW | SAFE | 0 | `accesslint-audit` | — |
| 0 | LOW | SAFE | 0 | `accint-commitments` | — |
| 0 | LOW | SAFE | 0 | `accint-frames` | — |
| 0 | LOW | SAFE | 0 | `accint-solve` | — |
| 0 | LOW | SAFE | 0 | `activecampaign-automation` | — |
| 0 | LOW | SAFE | 0 | `ad-campaign-optimization` | — |
| 0 | LOW | SAFE | 0 | `address-github-comments` | — |
| 0 | LOW | CAUTION | 0 | `admin-access-register` | — |
| 0 | LOW | SAFE | 0 | `advanced-analytics-dashboard` | — |
| 0 | LOW | SAFE | 0 | `advanced-evaluation` | — |
| 0 | LOW | SAFE | 0 | `advogado-criminal` | — |
| 0 | LOW | SAFE | 0 | `advogado-especialista` | — |
| 0 | LOW | SAFE | 0 | `aeon` | — |
| 0 | LOW | SAFE | 0 | `affectui` | — |
| 0 | LOW | SAFE | 0 | `after-effects` | — |
| 0 | LOW | SAFE | 0 | `ag2` | — |
| 0 | LOW | SAFE | 0 | `agent-architecture-audit` | — |
| 0 | LOW | SAFE | 0 | `agent-creator` | — |
| 0 | LOW | SAFE | 0 | `agent-eval` | — |
| 0 | LOW | SAFE | 0 | `agent-evaluation-reporting` | — |
| 0 | LOW | SAFE | 0 | `agent-framework-azure-ai-py` | — |
| 0 | LOW | SAFE | 0 | `agent-handoff-report` | — |
| 0 | LOW | SAFE | 0 | `agent-harness-construction` | — |
| 0 | LOW | CAUTION | 0 | `agent-harness-fault-injection` | — |
| 0 | LOW | SAFE | 0 | `agent-introspection-debugging` | — |
| 0 | LOW | SAFE | 0 | `agent-management` | — |
| 0 | LOW | SAFE | 0 | `agent-manager-skill` | — |
| 0 | LOW | SAFE | 0 | `agent-md-refactor` | — |
| 0 | LOW | SAFE | 0 | `agent-memory` | — |
| 0 | LOW | SAFE | 0 | `agent-memory-discipline` | — |
| 0 | LOW | SAFE | 0 | `agent-memory-mcp` | — |
| 0 | LOW | SAFE | 0 | `agent-messaging` | — |
| 0 | LOW | SAFE | 0 | `agent-orchestration-improve-agent` | — |
| 0 | LOW | SAFE | 0 | `agent-orchestration-multi-agent-optimize` | — |
| 0 | LOW | SAFE | 0 | `agent-qa-authoring` | — |
| 0 | LOW | SAFE | 0 | `agent-qa-debug-fix` | — |
| 0 | LOW | SAFE | 0 | `agent-qa-result-triage` | — |
| 0 | LOW | SAFE | 0 | `agent-reach` | — |
| 0 | LOW | SAFE | 0 | `agent-reels` | — |
| 0 | LOW | SAFE | 0 | `agent-runtime-gateway-smoke-test` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/alex` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/aria` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/dep` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/mason` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/max` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/quinn` | — |
| 0 | LOW | SAFE | 0 | `agent-squad/rex` | — |
| 0 | LOW | SAFE | 0 | `agent-swarm-orchestration` | — |
| 0 | LOW | CAUTION | 0 | `agent-tool-builder` | — |
| 0 | LOW | SAFE | 0 | `agent-workflow-packager` | — |
| 0 | LOW | SAFE | 0 | `agentfolio` | — |
| 0 | LOW | CAUTION | 0 | `agentic-actions-auditor` | — |
| 0 | LOW | SAFE | 0 | `agentic-engineering` | — |
| 0 | LOW | SAFE | 0 | `agents-md` | — |
| 0 | LOW | SAFE | 0 | `aglit` | — |
| 0 | LOW | SAFE | 0 | `agy-powerline` | — |
| 0 | LOW | SAFE | 0 | `ahrefs-research` | — |
| 0 | LOW | SAFE | 0 | `ai-act-readiness` | — |
| 0 | LOW | SAFE | 0 | `ai-agent-development` | — |
| 0 | LOW | SAFE | 0 | `ai-agent-evaluation-benchmarking` | — |
| 0 | LOW | SAFE | 0 | `ai-agent-tool-routing` | — |
| 0 | LOW | SAFE | 0 | `ai-agents-architect` | — |
| 0 | LOW | SAFE | 0 | `ai-analyzer` | — |
| 0 | LOW | SAFE | 0 | `ai-chat-export-to-obsidian` | — |
| 0 | LOW | SAFE | 0 | `ai-code-generation-guardrails` | — |
| 0 | LOW | SAFE | 0 | `ai-code-review-triage` | — |
| 0 | LOW | SAFE | 0 | `ai-cold-outreach` | — |
| 0 | LOW | SAFE | 0 | `ai-content-detection` | — |
| 0 | LOW | SAFE | 0 | `ai-crawler-robots-audit` | — |
| 0 | LOW | SAFE | 0 | `ai-decision-authority` | — |
| 0 | LOW | SAFE | 0 | `ai-dev-jobs-mcp` | — |
| 0 | LOW | SAFE | 0 | `ai-directory-submitter` | — |
| 0 | LOW | SAFE | 0 | `ai-engineering-toolkit` | — |
| 0 | LOW | SAFE | 0 | `ai-first-engineering` | — |
| 0 | LOW | SAFE | 0 | `ai-inference-service-mesh` | — |
| 0 | LOW | SAFE | 0 | `ai-loop` | — |
| 0 | LOW | SAFE | 0 | `ai-ml` | — |
| 0 | LOW | SAFE | 0 | `ai-pricing` | — |
| 0 | LOW | SAFE | 0 | `ai-prompt-regression-testing` | — |
| 0 | LOW | SAFE | 0 | `ai-regression-testing` | — |
| 0 | LOW | SAFE | 0 | `ai-scientist` | — |
| 0 | LOW | SAFE | 0 | `ai-sdr` | — |
| 0 | LOW | SAFE | 0 | `ai-search-visibility-check` | — |
| 0 | LOW | SAFE | 0 | `ai-security-hardening` | — |
| 0 | LOW | SAFE | 0 | `ai-seo` | — |
| 0 | LOW | SAFE | 0 | `ai-seo-report` | — |
| 0 | LOW | SAFE | 0 | `ai-travel-booking-safety` | — |
| 0 | LOW | SAFE | 0 | `ai-ugc-ads` | — |
| 0 | LOW | SAFE | 0 | `ai-video-pricing` | — |
| 0 | LOW | SAFE | 0 | `aiboom-ai-studio` | — |
| 0 | LOW | SAFE | 0 | `aident-loadout` | — |
| 0 | LOW | SAFE | 0 | `aims-audit` | — |
| 0 | LOW | SAFE | 0 | `airllm` | — |
| 0 | LOW | SAFE | 0 | `airtable-automation` | — |
| 0 | LOW | SAFE | 0 | `aiseotracker` | — |
| 0 | LOW | SAFE | 0 | `akf-trust-metadata` | — |
| 0 | LOW | SAFE | 0 | `aks-gpu-inference` | — |
| 0 | LOW | SAFE | 0 | `aks-known-issues` | — |
| 0 | LOW | SAFE | 0 | `alembic` | — |
| 0 | LOW | SAFE | 0 | `alert-optimizer` | — |
| 0 | LOW | SAFE | 0 | `alerting-oncall` | — |
| 0 | LOW | SAFE | 0 | `algo-trading` | — |
| 0 | LOW | CAUTION | 0 | `algolia-search` | — |
| 0 | LOW | SAFE | 0 | `alloydb-basics` | — |
| 0 | LOW | SAFE | 0 | `alpha-cutout` | — |
| 0 | LOW | SAFE | 0 | `alpha-vantage` | — |
| 0 | LOW | SAFE | 0 | `alpine` | — |
| 0 | LOW | SAFE | 0 | `alternatives-pages` | — |
| 0 | LOW | SAFE | 0 | `alumni-re-hire-tracker` | — |
| 0 | LOW | CAUTION | 0 | `amazon-alexa` | — |
| 0 | LOW | SAFE | 0 | `amplitude-automation` | — |
| 0 | LOW | SAFE | 0 | `analytics-product` | — |
| 0 | LOW | SAFE | 0 | `analytics-tracking` | — |
| 0 | LOW | SAFE | 0 | `analyze-cohorts` | — |
| 0 | LOW | SAFE | 0 | `analyze-feature-requests` | — |
| 0 | LOW | SAFE | 0 | `analyze-feedback` | — |
| 0 | LOW | SAFE | 0 | `analyze-test` | — |
| 0 | LOW | CAUTION | 0 | `andrej-karpathy` | — |
| 0 | LOW | SAFE | 0 | `android-cli` | — |
| 0 | LOW | SAFE | 0 | `android-jetpack-compose-expert` | — |
| 0 | LOW | CAUTION | 0 | `android-ui-journey-testing` | — |
| 0 | LOW | SAFE | 0 | `android_ui_verification` | — |
| 0 | LOW | CAUTION | 0 | `angular` | — |
| 0 | LOW | SAFE | 0 | `angular-best-practices` | — |
| 0 | LOW | SAFE | 0 | `angular-migration` | — |
| 0 | LOW | SAFE | 0 | `angular-state-management` | — |
| 0 | LOW | CAUTION | 0 | `angular-ui-patterns` | — |
| 0 | LOW | SAFE | 0 | `animate` | — |
| 0 | LOW | SAFE | 0 | `animated-github-profile` | — |
| 0 | LOW | SAFE | 0 | `animation-performance` | — |
| 0 | LOW | SAFE | 0 | `animation-principles` | — |
| 0 | LOW | SAFE | 0 | `animation-vocabulary` | — |
| 0 | LOW | SAFE | 0 | `animejs-animation` | — |
| 0 | LOW | SAFE | 0 | `anndata` | — |
| 0 | LOW | SAFE | 0 | `announcement-board` | — |
| 0 | LOW | SAFE | 0 | `ansoff-matrix` | — |
| 0 | LOW | SAFE | 0 | `anthropic-sdk` | — |
| 0 | LOW | SAFE | 0 | `anti-deception` | — |
| 0 | LOW | SAFE | 0 | `anti-sleep` | — |
| 0 | LOW | SAFE | 0 | `anti-slop-design` | — |
| 0 | LOW | SAFE | 0 | `antigravity-agent-manager` | — |
| 0 | LOW | SAFE | 0 | `antigravity-design-expert` | — |
| 0 | LOW | SAFE | 0 | `antigravity-maintainer-batch-release` | — |
| 0 | LOW | SAFE | 0 | `antigravity-skill-orchestrator` | — |
| 0 | LOW | SAFE | 0 | `antigravity-workflows` | — |
| 0 | LOW | SAFE | 0 | `anyapp-to-personalagents` | — |
| 0 | LOW | SAFE | 0 | `anywrite` | — |
| 0 | LOW | SAFE | 0 | `aomi-transact` | — |
| 0 | LOW | CAUTION | 0 | `apache-arrow` | — |
| 0 | LOW | SAFE | 0 | `apache-spark` | — |
| 0 | LOW | CAUTION | 0 | `api-and-interface-design` | — |
| 0 | LOW | SAFE | 0 | `api-connector-builder` | — |
| 0 | LOW | SAFE | 0 | `api-contract-testing` | — |
| 0 | LOW | CAUTION | 0 | `api-design` | — |
| 0 | LOW | SAFE | 0 | `api-designer` | — |
| 0 | LOW | SAFE | 0 | `api-documentation` | — |
| 0 | LOW | SAFE | 0 | `api-documenter` | — |
| 0 | LOW | SAFE | 0 | `api-endpoint-builder` | — |
| 0 | LOW | SAFE | 0 | `api-integration` | — |
| 0 | LOW | CAUTION | 0 | `api-integration-specialist` | — |
| 0 | LOW | SAFE | 0 | `api-security-testing` | — |
| 0 | LOW | SAFE | 0 | `apify-facebook-ads-library-scraper` | — |
| 0 | LOW | SAFE | 0 | `apify-generate-output-schema` | — |
| 0 | LOW | SAFE | 0 | `apify-linkedin-jobs-scraper` | — |
| 0 | LOW | SAFE | 0 | `apify-tiktok-scraper` | — |
| 0 | LOW | SAFE | 0 | `apk-redteam-pipeline` | — |
| 0 | LOW | SAFE | 0 | `app-store-changelog` | — |
| 0 | LOW | SAFE | 0 | `appium-skill` | — |
| 0 | LOW | SAFE | 0 | `apple-design` | — |
| 0 | LOW | SAFE | 0 | `apple-notes-search` | — |
| 0 | LOW | SAFE | 0 | `applicant-screening` | — |
| 0 | LOW | SAFE | 0 | `ar-loop` | — |
| 0 | LOW | SAFE | 0 | `ar-resume` | — |
| 0 | LOW | SAFE | 0 | `ar-run` | — |
| 0 | LOW | SAFE | 0 | `ar-status` | — |
| 0 | LOW | SAFE | 0 | `arbor` | — |
| 0 | LOW | SAFE | 0 | `arboreto` | — |
| 0 | LOW | SAFE | 0 | `architect-review` | — |
| 0 | LOW | CAUTION | 0 | `architectural-dimensions` | — |
| 0 | LOW | SAFE | 0 | `architectural-drawing-parser` | — |
| 0 | LOW | SAFE | 0 | `architecture-patterns` | — |
| 0 | LOW | SAFE | 0 | `architecture-review` | — |
| 0 | LOW | CAUTION | 0 | `archiver` | — |
| 0 | LOW | SAFE | 0 | `arcjet` | — |
| 0 | LOW | SAFE | 0 | `argocd` | — |
| 0 | LOW | CAUTION | 0 | `argocd-gitops` | — |
| 0 | LOW | SAFE | 0 | `arktype` | — |
| 0 | LOW | SAFE | 0 | `arm-cortex-expert` | — |
| 0 | LOW | SAFE | 0 | `arrowspace` | — |
| 0 | LOW | SAFE | 0 | `article-illustrations` | — |
| 0 | LOW | SAFE | 0 | `article-writing` | — |
| 0 | LOW | SAFE | 0 | `artifact-renderer` | — |
| 0 | LOW | SAFE | 0 | `artifact-yylo` | — |
| 0 | LOW | CAUTION | 0 | `artifacts-builder` | — |
| 0 | LOW | SAFE | 0 | `asha-arena` | — |
| 0 | LOW | SAFE | 0 | `asin-mcp` | — |
| 0 | LOW | CAUTION | 0 | `ask-copilot` | — |
| 0 | LOW | SAFE | 0 | `ask-questions-if-underspecified` | — |
| 0 | LOW | SAFE | 0 | `ask-sonner` | — |
| 0 | LOW | SAFE | 0 | `aso` | — |
| 0 | LOW | SAFE | 0 | `assay` | — |
| 0 | LOW | SAFE | 0 | `assembly-instructions` | — |
| 0 | LOW | SAFE | 0 | `assemblyai` | — |
| 0 | LOW | SAFE | 0 | `asset-it-management` | — |
| 0 | LOW | SAFE | 0 | `astra-rendered-draft-av-review` | — |
| 0 | LOW | SAFE | 0 | `astra-video-rough-cut-budget-guard` | — |
| 0 | LOW | SAFE | 0 | `astropy` | — |
| 0 | LOW | SAFE | 0 | `atlassian-templates` | — |
| 0 | LOW | SAFE | 0 | `attack-tree-construction` | — |
| 0 | LOW | SAFE | 0 | `attendance` | — |
| 0 | LOW | CAUTION | 0 | `atuin` | — |
| 0 | LOW | SAFE | 0 | `audit-agent-run-evidence` | — |
| 0 | LOW | SAFE | 0 | `audit-log` | — |
| 0 | LOW | SAFE | 0 | `auto-research` | — |
| 0 | LOW | SAFE | 0 | `autom-mcp` | — |
| 0 | LOW | SAFE | 0 | `automated-triage` | — |
| 0 | LOW | SAFE | 0 | `automation-audit-ops` | — |
| 0 | LOW | SAFE | 0 | `autorekt` | — |
| 0 | LOW | SAFE | 0 | `avalonia-layout-zafiro` | — |
| 0 | LOW | SAFE | 0 | `avalonia-viewmodels-zafiro` | — |
| 0 | LOW | SAFE | 0 | `avalonia-zafiro-development` | — |
| 0 | LOW | SAFE | 0 | `avoid-ai-writing` | — |
| 0 | LOW | SAFE | 0 | `awareness-stage-mapper` | — |
| 0 | LOW | SAFE | 0 | `awesome-video` | — |
| 0 | LOW | SAFE | 0 | `aws-bedrock` | — |
| 0 | LOW | SAFE | 0 | `aws-cloudfront` | — |
| 0 | LOW | SAFE | 0 | `aws-cloudtrail` | — |
| 0 | LOW | CAUTION | 0 | `aws-cost-cleanup` | — |
| 0 | LOW | SAFE | 0 | `aws-cost-operations` | — |
| 0 | LOW | SAFE | 0 | `aws-cost-optimization` | — |
| 0 | LOW | SAFE | 0 | `aws-cost-optimizer` | — |
| 0 | LOW | SAFE | 0 | `aws-dynamodb` | — |
| 0 | LOW | CAUTION | 0 | `aws-ecs` | — |
| 0 | LOW | CAUTION | 0 | `aws-ecs-fargate` | — |
| 0 | LOW | SAFE | 0 | `aws-iam` | — |
| 0 | LOW | SAFE | 0 | `aws-lambda` | — |
| 0 | LOW | SAFE | 0 | `aws-rds` | — |
| 0 | LOW | SAFE | 0 | `aws-secrets-manager` | — |
| 0 | LOW | SAFE | 0 | `aws-serverless-eda` | — |
| 0 | LOW | CAUTION | 0 | `aws-ses` | — |
| 0 | LOW | SAFE | 0 | `aws-skills` | — |
| 0 | LOW | SAFE | 0 | `aws-vpc` | — |
| 0 | LOW | SAFE | 0 | `ax-extract-workflow` | — |
| 0 | LOW | SAFE | 0 | `axiom` | — |
| 0 | LOW | SAFE | 0 | `axonx` | — |
| 0 | LOW | SAFE | 0 | `azure-advisor` | — |
| 0 | LOW | SAFE | 0 | `azure-advisor-actionability` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-agents-persistent-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-anomalydetector-java` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-contentsafety-java` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-contentsafety-py` | — |
| 0 | LOW | CAUTION | 0 | `azure-ai-contentsafety-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-contentunderstanding-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-document-intelligence-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-document-intelligence-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-formrecognizer-java` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-language-conversations-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-ml-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-openai-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-projects-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-projects-java` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-projects-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-projects-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-textanalytics-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-transcription-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-translation-document-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-translation-text-py` | — |
| 0 | LOW | CAUTION | 0 | `azure-ai-translation-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-vision-imageanalysis-java` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-vision-imageanalysis-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-voicelive-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-voicelive-java` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-voicelive-py` | — |
| 0 | LOW | SAFE | 0 | `azure-ai-voicelive-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-appconfiguration-py` | — |
| 0 | LOW | CAUTION | 0 | `azure-appconfiguration-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-communication-callautomation-java` | — |
| 0 | LOW | SAFE | 0 | `azure-communication-callingserver-java` | — |
| 0 | LOW | SAFE | 0 | `azure-communication-sms-java` | — |
| 0 | LOW | SAFE | 0 | `azure-compliance` | — |
| 0 | LOW | SAFE | 0 | `azure-containerregistry-py` | — |
| 0 | LOW | SAFE | 0 | `azure-cosmos-db` | — |
| 0 | LOW | SAFE | 0 | `azure-cosmos-py` | — |
| 0 | LOW | SAFE | 0 | `azure-cosmos-rust` | — |
| 0 | LOW | CAUTION | 0 | `azure-cosmos-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-data-tables-java` | — |
| 0 | LOW | SAFE | 0 | `azure-data-tables-py` | — |
| 0 | LOW | SAFE | 0 | `azure-eventgrid-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-eventgrid-java` | — |
| 0 | LOW | SAFE | 0 | `azure-eventgrid-py` | — |
| 0 | LOW | SAFE | 0 | `azure-eventhub-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-eventhub-java` | — |
| 0 | LOW | SAFE | 0 | `azure-eventhub-py` | — |
| 0 | LOW | SAFE | 0 | `azure-eventhub-rust` | — |
| 0 | LOW | CAUTION | 0 | `azure-eventhub-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-identity-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-identity-java` | — |
| 0 | LOW | SAFE | 0 | `azure-identity-py` | — |
| 0 | LOW | SAFE | 0 | `azure-identity-rust` | — |
| 0 | LOW | SAFE | 0 | `azure-identity-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-keyvault` | — |
| 0 | LOW | SAFE | 0 | `azure-keyvault-certificates-rust` | — |
| 0 | LOW | SAFE | 0 | `azure-keyvault-keys-rust` | — |
| 0 | LOW | CAUTION | 0 | `azure-keyvault-keys-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-keyvault-py` | — |
| 0 | LOW | SAFE | 0 | `azure-keyvault-secrets-rust` | — |
| 0 | LOW | CAUTION | 0 | `azure-keyvault-secrets-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-kusto` | — |
| 0 | LOW | SAFE | 0 | `azure-kusto-graph` | — |
| 0 | LOW | SAFE | 0 | `azure-kusto-irql` | — |
| 0 | LOW | SAFE | 0 | `azure-kusto-irql-graph` | — |
| 0 | LOW | SAFE | 0 | `azure-local-multi-rack` | — |
| 0 | LOW | SAFE | 0 | `azure-maps-search-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-messaging` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-apicenter-py` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-apimanagement-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-apimanagement-py` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-applicationinsights-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-arizeaiobservabilityeval-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-botservice-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-botservice-py` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-fabric-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-fabric-py` | — |
| 0 | LOW | SAFE | 0 | `azure-mgmt-mongodbatlas-dotnet` | — |
| 0 | LOW | CAUTION | 0 | `azure-mgmt-weightsandbiases-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-monitor-audit` | — |
| 0 | LOW | SAFE | 0 | `azure-monitor-ingestion-py` | — |
| 0 | LOW | SAFE | 0 | `azure-monitor-opentelemetry-exporter-py` | — |
| 0 | LOW | SAFE | 0 | `azure-monitor-opentelemetry-py` | — |
| 0 | LOW | SAFE | 0 | `azure-monitor-opentelemetry-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-monitor-query-py` | — |
| 0 | LOW | SAFE | 0 | `azure-openai` | — |
| 0 | LOW | SAFE | 0 | `azure-resource-manager-cosmosdb-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-resource-manager-durabletask-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-resource-manager-mysql-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-resource-manager-postgresql-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-resource-manager-redis-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-resource-manager-sql-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-search-documents-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-search-documents-py` | — |
| 0 | LOW | CAUTION | 0 | `azure-search-documents-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-security-keyvault-keys-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-security-keyvault-keys-java` | — |
| 0 | LOW | SAFE | 0 | `azure-security-keyvault-secrets-java` | — |
| 0 | LOW | SAFE | 0 | `azure-servicebus-dotnet` | — |
| 0 | LOW | SAFE | 0 | `azure-servicebus-py` | — |
| 0 | LOW | SAFE | 0 | `azure-servicebus-rust` | — |
| 0 | LOW | SAFE | 0 | `azure-storage-blob-java` | — |
| 0 | LOW | SAFE | 0 | `azure-storage-blob-rust` | — |
| 0 | LOW | CAUTION | 0 | `azure-storage-blob-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-storage-file-datalake-py` | — |
| 0 | LOW | CAUTION | 0 | `azure-storage-file-share-ts` | — |
| 0 | LOW | SAFE | 0 | `azure-storage-queue-py` | — |
| 0 | LOW | SAFE | 0 | `azure-storage-queue-rust` | — |
| 0 | LOW | CAUTION | 0 | `azure-storage-queue-ts` | — |
| 0 | LOW | SAFE | 0 | `b2b-lead-github-hn-data-intel` | — |
| 0 | LOW | SAFE | 0 | `babysit-pr` | — |
| 0 | LOW | SAFE | 0 | `backend-architect` | — |
| 0 | LOW | SAFE | 0 | `backend-patterns` | — |
| 0 | LOW | SAFE | 0 | `backend-security-coder` | — |
| 0 | LOW | SAFE | 0 | `backlinks` | — |
| 0 | LOW | SAFE | 0 | `backtesting-frameworks` | — |
| 0 | LOW | SAFE | 0 | `baseguard` | — |
| 0 | LOW | SAFE | 0 | `baseline-ui` | — |
| 0 | LOW | SAFE | 0 | `bash-scripting` | — |
| 0 | LOW | SAFE | 0 | `battlecard` | — |
| 0 | LOW | SAFE | 0 | `bazel-build-optimization` | — |
| 0 | LOW | SAFE | 0 | `bdi-mental-states` | — |
| 0 | LOW | SAFE | 0 | `bdistill-behavioral-xray` | — |
| 0 | LOW | SAFE | 0 | `bdistill-knowledge-extraction` | — |
| 0 | LOW | SAFE | 0 | `be-delusional` | — |
| 0 | LOW | SAFE | 0 | `beachhead-segment` | — |
| 0 | LOW | SAFE | 0 | `beat-sync-editing` | — |
| 0 | LOW | SAFE | 0 | `before-you-build` | — |
| 0 | LOW | SAFE | 0 | `behuman` | — |
| 0 | LOW | SAFE | 0 | `benchmark-methodology` | — |
| 0 | LOW | SAFE | 0 | `bengali-nlp` | — |
| 0 | LOW | SAFE | 0 | `better-accessibility` | — |
| 0 | LOW | SAFE | 0 | `better-layout` | — |
| 0 | LOW | SAFE | 0 | `better-typography` | — |
| 0 | LOW | SAFE | 0 | `better-ui` | — |
| 0 | LOW | SAFE | 0 | `better-writing` | — |
| 0 | LOW | SAFE | 0 | `bevy-ecs-expert` | — |
| 0 | LOW | SAFE | 0 | `bigquery-basics` | — |
| 0 | LOW | CAUTION | 0 | `bilig-workpaper` | — |
| 0 | LOW | SAFE | 0 | `bill-gates` | — |
| 0 | LOW | SAFE | 0 | `billing-automation` | — |
| 0 | LOW | SAFE | 0 | `binary-analysis-patterns` | — |
| 0 | LOW | SAFE | 0 | `biopython` | — |
| 0 | LOW | CAUTION | 0 | `bitbucket-automation` | — |
| 0 | LOW | SAFE | 0 | `blender-addon-dev` | — |
| 0 | LOW | SAFE | 0 | `blender-director` | — |
| 0 | LOW | SAFE | 0 | `blender-grease-pencil` | — |
| 0 | LOW | SAFE | 0 | `blender-medical-animation` | — |
| 0 | LOW | SAFE | 0 | `blender-modeler` | — |
| 0 | LOW | SAFE | 0 | `blender-motion-capture` | — |
| 0 | LOW | SAFE | 0 | `blender-render-automation` | — |
| 0 | LOW | SAFE | 0 | `blender-scripting` | — |
| 0 | LOW | SAFE | 0 | `blender-vse-pipeline` | — |
| 0 | LOW | SAFE | 0 | `blenderapi-cycles-render` | — |
| 0 | LOW | SAFE | 0 | `blitz-seo` | — |
| 0 | LOW | SAFE | 0 | `block-ai-scrapers` | — |
| 0 | LOW | SAFE | 0 | `blockchain-developer` | — |
| 0 | LOW | CAUTION | 0 | `blockrun` | — |
| 0 | LOW | SAFE | 0 | `blockvectra-docs` | — |
| 0 | LOW | SAFE | 0 | `blog-article-design` | — |
| 0 | LOW | SAFE | 0 | `blog-refresher` | — |
| 0 | LOW | SAFE | 0 | `blog-writing-guide` | — |
| 0 | LOW | SAFE | 0 | `blue-green-deploy` | — |
| 0 | LOW | SAFE | 0 | `bluebook-writing` | — |
| 0 | LOW | SAFE | 0 | `board` | — |
| 0 | LOW | SAFE | 0 | `board-deck-builder` | — |
| 0 | LOW | SAFE | 0 | `board-governance` | — |
| 0 | LOW | SAFE | 0 | `board-prep` | — |
| 0 | LOW | SAFE | 0 | `boardroom` | — |
| 0 | LOW | SAFE | 0 | `bolt` | — |
| 0 | LOW | SAFE | 0 | `bookkeeping-automation` | — |
| 0 | LOW | SAFE | 0 | `boost-asio-pro` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-audience-research` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-competitive-intel` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-google-business-profile` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-landing-page` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-local-seo-plan` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-paid-ads` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-programmatic-seo` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-seo-content` | — |
| 0 | LOW | SAFE | 0 | `boring-marketing-social-content` | — |
| 0 | LOW | SAFE | 0 | `box-automation` | — |
| 0 | LOW | SAFE | 0 | `brain-to-docs` | — |
| 0 | LOW | SAFE | 0 | `brainstorm` | — |
| 0 | LOW | SAFE | 0 | `brainstorm-experiments-existing` | — |
| 0 | LOW | SAFE | 0 | `brainstorm-experiments-new` | — |
| 0 | LOW | SAFE | 0 | `brainstorm-ideas-existing` | — |
| 0 | LOW | SAFE | 0 | `brainstorm-ideas-new` | — |
| 0 | LOW | SAFE | 0 | `brainstorm-okrs` | — |
| 0 | LOW | SAFE | 0 | `brainstorming` | — |
| 0 | LOW | SAFE | 0 | `brand-discovery` | — |
| 0 | LOW | SAFE | 0 | `brand-guidelines` | — |
| 0 | LOW | SAFE | 0 | `brand-guidelines-anthropic` | — |
| 0 | LOW | SAFE | 0 | `brand-motion-guidelines` | — |
| 0 | LOW | SAFE | 0 | `brand-perception-psychologist` | — |
| 0 | LOW | SAFE | 0 | `brand-templates` | — |
| 0 | LOW | SAFE | 0 | `brand-vibes` | — |
| 0 | LOW | SAFE | 0 | `brand-voice` | — |
| 0 | LOW | SAFE | 0 | `brave-man` | — |
| 0 | LOW | SAFE | 0 | `breakdown-diagnosis` | — |
| 0 | LOW | SAFE | 0 | `breakdown-to-next-report` | — |
| 0 | LOW | SAFE | 0 | `brendangregg-use-tsa` | — |
| 0 | LOW | SAFE | 0 | `brevo-automation` | — |
| 0 | LOW | SAFE | 0 | `bridge-asset-identity` | — |
| 0 | LOW | SAFE | 0 | `brief` | — |
| 0 | LOW | SAFE | 0 | `brooks-audit` | — |
| 0 | LOW | SAFE | 0 | `brooks-debt` | — |
| 0 | LOW | SAFE | 0 | `brooks-sweep` | — |
| 0 | LOW | SAFE | 0 | `brooks-test` | — |
| 0 | LOW | SAFE | 0 | `brownfield-retrospective` | — |
| 0 | LOW | SAFE | 0 | `browser-dst-fold-check` | — |
| 0 | LOW | SAFE | 0 | `browser-extension-builder` | — |
| 0 | LOW | SAFE | 0 | `browser-extension-launch` | — |
| 0 | LOW | SAFE | 0 | `browser-extension-reverse` | — |
| 0 | LOW | SAFE | 0 | `browser-harness` | — |
| 0 | LOW | SAFE | 0 | `browser-qa` | — |
| 0 | LOW | SAFE | 0 | `browserbase` | — |
| 0 | LOW | SAFE | 0 | `buddy-program-manager` | — |
| 0 | LOW | SAFE | 0 | `budget-cash-flow` | — |
| 0 | LOW | SAFE | 0 | `bug-hunt-swarm` | — |
| 0 | LOW | SAFE | 0 | `bug-hunter` | — |
| 0 | LOW | SAFE | 0 | `bugcrowd-reporting` | — |
| 0 | LOW | SAFE | 0 | `bugs-are-annoying` | — |
| 0 | LOW | SAFE | 0 | `build` | — |
| 0 | LOW | SAFE | 0 | `build-check` | — |
| 0 | LOW | SAFE | 0 | `build-design` | — |
| 0 | LOW | SAFE | 0 | `building-spec` | — |
| 0 | LOW | SAFE | 0 | `bullmq-specialist` | — |
| 0 | LOW | SAFE | 0 | `business-analyst` | — |
| 0 | LOW | SAFE | 0 | `business-continuity` | — |
| 0 | LOW | SAFE | 0 | `business-finance-fundamentals` | — |
| 0 | LOW | SAFE | 0 | `business-investment-advisor` | — |
| 0 | LOW | SAFE | 0 | `business-model` | — |
| 0 | LOW | SAFE | 0 | `busybox-on-windows` | — |
| 0 | LOW | SAFE | 0 | `c-level-agents` | — |
| 0 | LOW | SAFE | 0 | `c-level-skills` | — |
| 0 | LOW | SAFE | 0 | `c4-architecture-c4-architecture` | — |
| 0 | LOW | SAFE | 0 | `c4-code` | — |
| 0 | LOW | SAFE | 0 | `c4-component` | — |
| 0 | LOW | SAFE | 0 | `c4-container` | — |
| 0 | LOW | SAFE | 0 | `c4-context` | — |
| 0 | LOW | CAUTION | 0 | `cache-strategy` | — |
| 0 | LOW | SAFE | 0 | `caio-review` | — |
| 0 | LOW | SAFE | 0 | `cal-com-automation` | — |
| 0 | LOW | CAUTION | 0 | `calendar-integration` | — |
| 0 | LOW | SAFE | 0 | `canary-watch` | — |
| 0 | LOW | SAFE | 0 | `candidate-talent-pool` | — |
| 0 | LOW | SAFE | 0 | `canva-automation` | — |
| 0 | LOW | SAFE | 0 | `canvas-api` | — |
| 0 | LOW | CAUTION | 0 | `canvas-design` | — |
| 0 | LOW | SAFE | 0 | `capacity-workload-planner` | — |
| 0 | LOW | SAFE | 0 | `captain` | — |
| 0 | LOW | SAFE | 0 | `capturekit-mcp` | — |
| 0 | LOW | SAFE | 0 | `carbonmark-carbon-retirement` | — |
| 0 | LOW | SAFE | 0 | `cardputer-buddy` | — |
| 0 | LOW | SAFE | 0 | `career-changer-translator` | — |
| 0 | LOW | SAFE | 0 | `career-ops` | — |
| 0 | LOW | SAFE | 0 | `cargurus-used-car-listings` | — |
| 0 | LOW | SAFE | 0 | `case-review` | — |
| 0 | LOW | SAFE | 0 | `cassandra` | — |
| 0 | LOW | SAFE | 0 | `cc-connect` | — |
| 0 | LOW | SAFE | 0 | `cc-skill-coding-standards` | — |
| 0 | LOW | CAUTION | 0 | `cc-skill-project-guidelines-example` | — |
| 0 | LOW | SAFE | 0 | `ccc` | — |
| 0 | LOW | SAFE | 0 | `cco-review` | — |
| 0 | LOW | SAFE | 0 | `cdk-patterns` | — |
| 0 | LOW | SAFE | 0 | `cdo-review` | — |
| 0 | LOW | SAFE | 0 | `cert-manager` | — |
| 0 | LOW | SAFE | 0 | `cfo-advisor` | — |
| 0 | LOW | SAFE | 0 | `cfo-review` | — |
| 0 | LOW | CAUTION | 0 | `chalk-advanced` | — |
| 0 | LOW | SAFE | 0 | `challenge` | — |
| 0 | LOW | SAFE | 0 | `chandra-ocr` | — |
| 0 | LOW | SAFE | 0 | `change-impact` | — |
| 0 | LOW | SAFE | 0 | `change-management` | — |
| 0 | LOW | SAFE | 0 | `changelog-entry` | — |
| 0 | LOW | SAFE | 0 | `channel-economics` | — |
| 0 | LOW | SAFE | 0 | `chartjs` | — |
| 0 | LOW | SAFE | 0 | `chartquery-mcp` | — |
| 0 | LOW | CAUTION | 0 | `chat-widget` | — |
| 0 | LOW | SAFE | 0 | `chatexport-need-miner` | — |
| 0 | LOW | SAFE | 0 | `check-identity-pack` | — |
| 0 | LOW | CAUTION | 0 | `cheerio` | — |
| 0 | LOW | SAFE | 0 | `chembl-database` | — |
| 0 | LOW | SAFE | 0 | `chromadb` | — |
| 0 | LOW | SAFE | 0 | `chromajs` | — |
| 0 | LOW | SAFE | 0 | `chrome-devtools` | — |
| 0 | LOW | SAFE | 0 | `chrome-devtools-mcp` | — |
| 0 | LOW | SAFE | 0 | `chrome-extension-developer` | — |
| 0 | LOW | SAFE | 0 | `ci-review` | — |
| 0 | LOW | SAFE | 0 | `cinematic-shot-prompting` | — |
| 0 | LOW | SAFE | 0 | `circleci-automation` | — |
| 0 | LOW | SAFE | 0 | `cirq` | — |
| 0 | LOW | SAFE | 0 | `cisco-ios-patterns` | — |
| 0 | LOW | SAFE | 0 | `ciso-review` | — |
| 0 | LOW | SAFE | 0 | `clarvia-aeo-check` | — |
| 0 | LOW | CAUTION | 0 | `class-variance-authority` | — |
| 0 | LOW | SAFE | 0 | `claude-ally-health` | — |
| 0 | LOW | SAFE | 0 | `claude-code-breaking-changes` | — |
| 0 | LOW | SAFE | 0 | `claude-code-sessions` | — |
| 0 | LOW | CAUTION | 0 | `claude-d3js-skill` | — |
| 0 | LOW | SAFE | 0 | `claude-handoff` | — |
| 0 | LOW | CAUTION | 0 | `claude-hud` | — |
| 0 | LOW | SAFE | 0 | `claude-motion-mcp` | — |
| 0 | LOW | SAFE | 0 | `claude-opus-4-5-migration` | — |
| 0 | LOW | SAFE | 0 | `claude-scientific-skills` | — |
| 0 | LOW | SAFE | 0 | `claude-speed-reader` | — |
| 0 | LOW | SAFE | 0 | `clean-code` | — |
| 0 | LOW | SAFE | 0 | `clearprose-editorial` | — |
| 0 | LOW | SAFE | 0 | `clerk-auth` | — |
| 0 | LOW | SAFE | 0 | `clickhouse-io` | — |
| 0 | LOW | SAFE | 0 | `clickup-automation` | — |
| 0 | LOW | SAFE | 0 | `client-revisions` | — |
| 0 | LOW | SAFE | 0 | `clients-accounts` | — |
| 0 | LOW | SAFE | 0 | `climb` | — |
| 0 | LOW | SAFE | 0 | `cloro-mcp` | — |
| 0 | LOW | SAFE | 0 | `close-automation` | — |
| 0 | LOW | SAFE | 0 | `closed-loop-delivery` | — |
| 0 | LOW | SAFE | 0 | `cloud-architect` | — |
| 0 | LOW | SAFE | 0 | `cloud-devops` | — |
| 0 | LOW | SAFE | 0 | `cloud-resource-analyzer` | — |
| 0 | LOW | SAFE | 0 | `cloud-solution-architect` | — |
| 0 | LOW | SAFE | 0 | `cloud-sql-basics` | — |
| 0 | LOW | SAFE | 0 | `cloudflare-one` | — |
| 0 | LOW | SAFE | 0 | `cloudflare-one-migrations` | — |
| 0 | LOW | SAFE | 0 | `cloudformation` | — |
| 0 | LOW | SAFE | 0 | `cloudformation-best-practices` | — |
| 0 | LOW | SAFE | 0 | `cmo-review` | — |
| 0 | LOW | SAFE | 0 | `cn-shorts-studio` | — |
| 0 | LOW | SAFE | 0 | `co-marketing` | — |
| 0 | LOW | SAFE | 0 | `cobra` | — |
| 0 | LOW | SAFE | 0 | `cobrapy` | — |
| 0 | LOW | SAFE | 0 | `cockney` | — |
| 0 | LOW | SAFE | 0 | `coda-automation` | — |
| 0 | LOW | SAFE | 0 | `code-audit` | — |
| 0 | LOW | SAFE | 0 | `code-documentation-code-explain` | — |
| 0 | LOW | SAFE | 0 | `code-refactoring-refactor-clean` | — |
| 0 | LOW | CAUTION | 0 | `code-review-ai-ai-review` | — |
| 0 | LOW | CAUTION | 0 | `code-review-and-quality` | — |
| 0 | LOW | SAFE | 0 | `code-review-checklist` | — |
| 0 | LOW | SAFE | 0 | `code-reviewer` | — |
| 0 | LOW | SAFE | 0 | `code-showcase-core-components` | — |
| 0 | LOW | SAFE | 0 | `code-showcase-react-ui-patterns` | — |
| 0 | LOW | SAFE | 0 | `code-showcase-systematic-debugging` | — |
| 0 | LOW | SAFE | 0 | `code-showcase-testing-patterns` | — |
| 0 | LOW | SAFE | 0 | `code-simplifier` | — |
| 0 | LOW | SAFE | 0 | `code-to-video-cpp` | — |
| 0 | LOW | SAFE | 0 | `code-tour` | — |
| 0 | LOW | SAFE | 0 | `codebase-cleanup-refactor-clean` | — |
| 0 | LOW | SAFE | 0 | `codebase-cleanup-tech-debt` | — |
| 0 | LOW | SAFE | 0 | `codebase-design` | — |
| 0 | LOW | SAFE | 0 | `codebase-onboarding` | — |
| 0 | LOW | SAFE | 0 | `codebase-to-wordpress-converter` | — |
| 0 | LOW | SAFE | 0 | `codehealth-mcp` | — |
| 0 | LOW | SAFE | 0 | `codenavi` | — |
| 0 | LOW | SAFE | 0 | `coderabbit` | — |
| 0 | LOW | SAFE | 0 | `codex-fable5` | — |
| 0 | LOW | SAFE | 0 | `codex-profiles` | — |
| 0 | LOW | SAFE | 0 | `coding-guidelines` | — |
| 0 | LOW | SAFE | 0 | `coding-standards` | — |
| 0 | LOW | SAFE | 0 | `cohere-api` | — |
| 0 | LOW | SAFE | 0 | `cohort-analysis` | — |
| 0 | LOW | SAFE | 0 | `comet-ml` | — |
| 0 | LOW | SAFE | 0 | `commit-smart` | — |
| 0 | LOW | SAFE | 0 | `commit-work` | — |
| 0 | LOW | SAFE | 0 | `community-building` | — |
| 0 | LOW | SAFE | 0 | `community-marketing` | — |
| 0 | LOW | SAFE | 0 | `company-email-accounts` | — |
| 0 | LOW | SAFE | 0 | `company-os` | — |
| 0 | LOW | SAFE | 0 | `competency-matrix` | — |
| 0 | LOW | SAFE | 0 | `competitive-ads-extractor` | — |
| 0 | LOW | SAFE | 0 | `competitive-analysis` | — |
| 0 | LOW | SAFE | 0 | `competitive-battlecard` | — |
| 0 | LOW | SAFE | 0 | `competitive-intel` | — |
| 0 | LOW | SAFE | 0 | `competitive-landscape` | — |
| 0 | LOW | SAFE | 0 | `competitive-platform-analysis` | — |
| 0 | LOW | SAFE | 0 | `competitive-report-structure` | — |
| 0 | LOW | SAFE | 0 | `competitor-ad-intelligence` | — |
| 0 | LOW | SAFE | 0 | `competitor-alternatives` | — |
| 0 | LOW | SAFE | 0 | `competitors` | — |
| 0 | LOW | SAFE | 0 | `compile-knowledge` | — |
| 0 | LOW | SAFE | 0 | `complexity-cuts` | — |
| 0 | LOW | SAFE | 0 | `compliance-readiness` | — |
| 0 | LOW | SAFE | 0 | `component-common-domain-detection` | — |
| 0 | LOW | CAUTION | 0 | `component-identification-sizing` | — |
| 0 | LOW | SAFE | 0 | `compose-migration-preflight` | — |
| 0 | LOW | SAFE | 0 | `composio` | — |
| 0 | LOW | SAFE | 0 | `comprehensive-review-full-review` | — |
| 0 | LOW | SAFE | 0 | `computer-use-mini` | — |
| 0 | LOW | SAFE | 0 | `computer-vision-expert` | — |
| 0 | LOW | SAFE | 0 | `concise-planning` | — |
| 0 | LOW | SAFE | 0 | `conductor-new-track` | — |
| 0 | LOW | SAFE | 0 | `conductor-status` | — |
| 0 | LOW | SAFE | 0 | `conductor-validator` | — |
| 0 | LOW | CAUTION | 0 | `confluence` | — |
| 0 | LOW | SAFE | 0 | `confluence-assistant` | — |
| 0 | LOW | SAFE | 0 | `confluence-automation` | — |
| 0 | LOW | SAFE | 0 | `conform` | — |
| 0 | LOW | SAFE | 0 | `connections-optimizer` | — |
| 0 | LOW | SAFE | 0 | `consciousness-council` | — |
| 0 | LOW | SAFE | 0 | `content-engine` | — |
| 0 | LOW | SAFE | 0 | `content-hash-cache-pattern` | — |
| 0 | LOW | SAFE | 0 | `content-marketer` | — |
| 0 | LOW | SAFE | 0 | `content-research-writer` | — |
| 0 | LOW | SAFE | 0 | `content-to-pipeline` | — |
| 0 | LOW | SAFE | 0 | `content-writer` | — |
| 0 | LOW | SAFE | 0 | `context-and-decisions` | — |
| 0 | LOW | SAFE | 0 | `context-architecture` | — |
| 0 | LOW | SAFE | 0 | `context-budget` | — |
| 0 | LOW | SAFE | 0 | `context-degradation` | — |
| 0 | LOW | SAFE | 0 | `context-driven-development` | — |
| 0 | LOW | SAFE | 0 | `context-engine` | — |
| 0 | LOW | SAFE | 0 | `context-kit` | — |
| 0 | LOW | SAFE | 0 | `context-management-context-restore` | — |
| 0 | LOW | SAFE | 0 | `context-manager` | — |
| 0 | LOW | SAFE | 0 | `context-optimization` | — |
| 0 | LOW | CAUTION | 0 | `context-window-management` | — |
| 0 | LOW | SAFE | 0 | `continual-learning` | — |
| 0 | LOW | SAFE | 0 | `continuous-agent-loop` | — |
| 0 | LOW | SAFE | 0 | `contract-and-proposal-writer` | — |
| 0 | LOW | SAFE | 0 | `contract-document-renewal` | — |
| 0 | LOW | SAFE | 0 | `contract-first` | — |
| 0 | LOW | SAFE | 0 | `contract-review` | — |
| 0 | LOW | CAUTION | 0 | `contrast-check` | — |
| 0 | LOW | SAFE | 0 | `conventional-commit-review` | — |
| 0 | LOW | CAUTION | 0 | `conversation-memory` | — |
| 0 | LOW | SAFE | 0 | `convertkit-automation` | — |
| 0 | LOW | SAFE | 0 | `cooper-email` | — |
| 0 | LOW | SAFE | 0 | `copilot-delegate` | — |
| 0 | LOW | SAFE | 0 | `copy-editing` | — |
| 0 | LOW | SAFE | 0 | `copywriting` | — |
| 0 | LOW | SAFE | 0 | `copywriting-psychologist` | — |
| 0 | LOW | CAUTION | 0 | `cors` | — |
| 0 | LOW | SAFE | 0 | `cosign` | — |
| 0 | LOW | SAFE | 0 | `cost-aware-llm-pipeline` | — |
| 0 | LOW | SAFE | 0 | `cost-optimization` | — |
| 0 | LOW | SAFE | 0 | `counterparty-channel-discipline` | — |
| 0 | LOW | CAUTION | 0 | `coupler-marketing-analytics` | — |
| 0 | LOW | SAFE | 0 | `coupling-analysis` | — |
| 0 | LOW | SAFE | 0 | `course-upskilling-requests` | — |
| 0 | LOW | SAFE | 0 | `cover-letter` | — |
| 0 | LOW | SAFE | 0 | `coverage` | — |
| 0 | LOW | SAFE | 0 | `cpo-review` | — |
| 0 | LOW | SAFE | 0 | `cpp-coding-standards` | — |
| 0 | LOW | SAFE | 0 | `cpp-pro` | — |
| 0 | LOW | SAFE | 0 | `cpp-testing` | — |
| 0 | LOW | SAFE | 0 | `cqrs-implementation` | — |
| 0 | LOW | SAFE | 0 | `cra-readiness` | — |
| 0 | LOW | SAFE | 0 | `cra-vulnerability-obligations` | — |
| 0 | LOW | SAFE | 0 | `crafting-effective-readmes` | — |
| 0 | LOW | SAFE | 0 | `crawl4ai` | — |
| 0 | LOW | SAFE | 0 | `create-branch` | — |
| 0 | LOW | SAFE | 0 | `create-design-md` | — |
| 0 | LOW | SAFE | 0 | `create-issue-gate` | — |
| 0 | LOW | SAFE | 0 | `create-plan` | — |
| 0 | LOW | SAFE | 0 | `create-pr` | — |
| 0 | LOW | SAFE | 0 | `create-prd` | — |
| 0 | LOW | SAFE | 0 | `create-rfc` | — |
| 0 | LOW | SAFE | 0 | `creative-brief` | — |
| 0 | LOW | SAFE | 0 | `creative-portfolio-resume` | — |
| 0 | LOW | SAFE | 0 | `creative-psychology-hooks` | — |
| 0 | LOW | SAFE | 0 | `crewai` | — |
| 0 | LOW | SAFE | 0 | `cro-review` | — |
| 0 | LOW | SAFE | 0 | `cross-border-landed-cost-2026` | — |
| 0 | LOW | SAFE | 0 | `cross-chain-relayer-audit` | — |
| 0 | LOW | SAFE | 0 | `cross-eval` | — |
| 0 | LOW | SAFE | 0 | `cross-platform-contract-propagation-audit` | — |
| 0 | LOW | CAUTION | 0 | `crossframe` | — |
| 0 | LOW | SAFE | 0 | `crossframe-casebook` | — |
| 0 | LOW | SAFE | 0 | `crossframe-critical` | — |
| 0 | LOW | SAFE | 0 | `crossframe-debate` | — |
| 0 | LOW | SAFE | 0 | `crossframe-dialogue` | — |
| 0 | LOW | SAFE | 0 | `crossframe-essay` | — |
| 0 | LOW | SAFE | 0 | `crossframe-notebook` | — |
| 0 | LOW | SAFE | 0 | `crossframe-org` | — |
| 0 | LOW | SAFE | 0 | `crossframe-public` | — |
| 0 | LOW | SAFE | 0 | `crossframe-review` | — |
| 0 | LOW | SAFE | 0 | `crossframe-suite` | — |
| 0 | LOW | SAFE | 0 | `crossframe-teach` | — |
| 0 | LOW | SAFE | 0 | `crossplane` | — |
| 0 | LOW | SAFE | 0 | `crosspost` | — |
| 0 | LOW | SAFE | 0 | `crypto-bd-agent` | — |
| 0 | LOW | SAFE | 0 | `cs-onboard` | — |
| 0 | LOW | SAFE | 0 | `csharp-pro` | — |
| 0 | LOW | SAFE | 0 | `csharp-testing` | — |
| 0 | LOW | SAFE | 0 | `csv-parse` | — |
| 0 | LOW | SAFE | 0 | `cto-advisor` | — |
| 0 | LOW | SAFE | 0 | `cto-review` | — |
| 0 | LOW | SAFE | 0 | `cua` | — |
| 0 | LOW | SAFE | 0 | `culture-retention` | — |
| 0 | LOW | SAFE | 0 | `cursor-rig` | — |
| 0 | LOW | SAFE | 0 | `curviate` | — |
| 0 | LOW | SAFE | 0 | `curviate-engage` | — |
| 0 | LOW | CAUTION | 0 | `curviate-inbox` | — |
| 0 | LOW | SAFE | 0 | `curviate-jobs` | — |
| 0 | LOW | SAFE | 0 | `curviate-network` | — |
| 0 | LOW | SAFE | 0 | `curviate-premium` | — |
| 0 | LOW | SAFE | 0 | `curviate-quickstart` | — |
| 0 | LOW | SAFE | 0 | `customer-billing-ops` | — |
| 0 | LOW | SAFE | 0 | `customer-inquiry-intake` | — |
| 0 | LOW | SAFE | 0 | `customer-journey` | — |
| 0 | LOW | SAFE | 0 | `customer-journey-map` | — |
| 0 | LOW | SAFE | 0 | `customer-psychographic-profiler` | — |
| 0 | LOW | SAFE | 0 | `customer-research` | — |
| 0 | LOW | SAFE | 0 | `customer-support` | — |
| 0 | LOW | SAFE | 0 | `cv-builder` | — |
| 0 | LOW | SAFE | 0 | `cv-generator` | — |
| 0 | LOW | SAFE | 0 | `cyber-audit` | — |
| 0 | LOW | SAFE | 0 | `d3` | — |
| 0 | LOW | SAFE | 0 | `dagger` | — |
| 0 | LOW | SAFE | 0 | `daily` | — |
| 0 | LOW | SAFE | 0 | `daily-gift` | — |
| 0 | LOW | SAFE | 0 | `daily-news-report` | — |
| 0 | LOW | CAUTION | 0 | `dali-short-address-commissioner` | — |
| 0 | LOW | SAFE | 0 | `dalle-api` | — |
| 0 | LOW | SAFE | 0 | `dark-money` | — |
| 0 | LOW | SAFE | 0 | `darpa-audit` | — |
| 0 | LOW | CAUTION | 0 | `dart-flutter-patterns` | — |
| 0 | LOW | SAFE | 0 | `dashboard-builder` | — |
| 0 | LOW | SAFE | 0 | `data-analysis` | — |
| 0 | LOW | SAFE | 0 | `data-consolidate` | — |
| 0 | LOW | SAFE | 0 | `data-engineer` | — |
| 0 | LOW | SAFE | 0 | `data-engineering-data-driven-feature` | — |
| 0 | LOW | SAFE | 0 | `data-engineering-data-pipeline` | — |
| 0 | LOW | SAFE | 0 | `data-export-engine` | — |
| 0 | LOW | SAFE | 0 | `data-extractor` | — |
| 0 | LOW | CAUTION | 0 | `data-masking` | — |
| 0 | LOW | SAFE | 0 | `data-migration` | — |
| 0 | LOW | SAFE | 0 | `data-privacy-compliance` | — |
| 0 | LOW | SAFE | 0 | `data-privacy-controls` | — |
| 0 | LOW | SAFE | 0 | `data-processing-nemo-curator` | — |
| 0 | LOW | SAFE | 0 | `data-processing-ray-data` | — |
| 0 | LOW | SAFE | 0 | `data-quality-auditor` | — |
| 0 | LOW | SAFE | 0 | `data-quality-frameworks` | — |
| 0 | LOW | SAFE | 0 | `data-scientist` | — |
| 0 | LOW | SAFE | 0 | `data-storytelling` | — |
| 0 | LOW | SAFE | 0 | `data-structure-protocol` | — |
| 0 | LOW | SAFE | 0 | `data-throughput-accelerator` | — |
| 0 | LOW | SAFE | 0 | `data-validator` | — |
| 0 | LOW | SAFE | 0 | `database` | — |
| 0 | LOW | SAFE | 0 | `database-admin` | — |
| 0 | LOW | SAFE | 0 | `database-architect` | — |
| 0 | LOW | CAUTION | 0 | `database-migrations-sql-migrations` | — |
| 0 | LOW | SAFE | 0 | `database-optimizer` | — |
| 0 | LOW | SAFE | 0 | `database-security` | — |
| 0 | LOW | CAUTION | 0 | `datacircle` | — |
| 0 | LOW | SAFE | 0 | `datacommons-client` | — |
| 0 | LOW | SAFE | 0 | `datadog-automation` | — |
| 0 | LOW | SAFE | 0 | `datamol` | — |
| 0 | LOW | SAFE | 0 | `davinci-resolve` | — |
| 0 | LOW | SAFE | 0 | `dbt` | — |
| 0 | LOW | SAFE | 0 | `dbt-transformation-patterns` | — |
| 0 | LOW | SAFE | 0 | `ddd-context-mapping` | — |
| 0 | LOW | SAFE | 0 | `ddd-tactical-patterns` | — |
| 0 | LOW | SAFE | 0 | `de-ai-writer` | — |
| 0 | LOW | SAFE | 0 | `deadline-prep` | — |
| 0 | LOW | CAUTION | 0 | `debate-review` | — |
| 0 | LOW | SAFE | 0 | `debug-buttercup` | — |
| 0 | LOW | SAFE | 0 | `debugger` | — |
| 0 | LOW | CAUTION | 0 | `debugging-and-error-recovery` | — |
| 0 | LOW | SAFE | 0 | `debugging-toolkit` | — |
| 0 | LOW | SAFE | 0 | `debugview` | — |
| 0 | LOW | SAFE | 0 | `decide` | — |
| 0 | LOW | SAFE | 0 | `decomposition-planning-roadmap` | — |
| 0 | LOW | SAFE | 0 | `deed-page` | — |
| 0 | LOW | SAFE | 0 | `deep-live-cam` | — |
| 0 | LOW | SAFE | 0 | `deep-research` | — |
| 0 | LOW | SAFE | 0 | `deep-research-framework` | — |
| 0 | LOW | SAFE | 0 | `deep-research-notebooklm` | — |
| 0 | LOW | CAUTION | 0 | `deepagents` | — |
| 0 | LOW | SAFE | 0 | `deepgram` | — |
| 0 | LOW | SAFE | 0 | `deepread` | — |
| 0 | LOW | SAFE | 0 | `deepseek-harness-setup` | — |
| 0 | LOW | SAFE | 0 | `deepspot-m` | — |
| 0 | LOW | SAFE | 0 | `defi-amm-security` | — |
| 0 | LOW | SAFE | 0 | `defi-protocol-templates` | — |
| 0 | LOW | SAFE | 0 | `defi-yield-strategy-allocator` | — |
| 0 | LOW | SAFE | 0 | `define-my-content-pillars` | — |
| 0 | LOW | SAFE | 0 | `defuddle` | — |
| 0 | LOW | SAFE | 0 | `dei-dashboard` | — |
| 0 | LOW | SAFE | 0 | `deja-handoff` | — |
| 0 | LOW | SAFE | 0 | `deja-history` | — |
| 0 | LOW | SAFE | 0 | `delegating-to-agents` | — |
| 0 | LOW | SAFE | 0 | `demo-video` | — |
| 0 | LOW | SAFE | 0 | `deno-deploy` | — |
| 0 | LOW | SAFE | 0 | `dependabot-review` | — |
| 0 | LOW | SAFE | 0 | `dependency-analysis` | — |
| 0 | LOW | CAUTION | 0 | `deployment-validation-config-validate` | — |
| 0 | LOW | SAFE | 0 | `desearch-mcp` | — |
| 0 | LOW | SAFE | 0 | `design-how-component-docs` | — |
| 0 | LOW | SAFE | 0 | `design-how-design-system-boss` | — |
| 0 | LOW | SAFE | 0 | `design-how-token-mapping` | — |
| 0 | LOW | SAFE | 0 | `design-how-ui-review` | — |
| 0 | LOW | SAFE | 0 | `design-html` | — |
| 0 | LOW | SAFE | 0 | `design-it` | — |
| 0 | LOW | SAFE | 0 | `design-it/3d-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/ai-native-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/aurora-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/bento-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/brutalism` | — |
| 0 | LOW | SAFE | 0 | `design-it/brutalist-typography` | — |
| 0 | LOW | SAFE | 0 | `design-it/card-based-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/claymorphism` | — |
| 0 | LOW | SAFE | 0 | `design-it/color-blocking` | — |
| 0 | LOW | SAFE | 0 | `design-it/command-center-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/cyber-y2k` | — |
| 0 | LOW | SAFE | 0 | `design-it/cyberpunk-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/dark-mode` | — |
| 0 | LOW | SAFE | 0 | `design-it/dashboard-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/data-dense-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/duotone-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/editorial-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/flat-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/flat-design-2` | — |
| 0 | LOW | SAFE | 0 | `design-it/floating-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/frutiger-aero` | — |
| 0 | LOW | SAFE | 0 | `design-it/glassmorphism` | — |
| 0 | LOW | SAFE | 0 | `design-it/gradient-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/high-contrast` | — |
| 0 | LOW | SAFE | 0 | `design-it/holographic-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/isometric-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/layered-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/material-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/maximalism` | — |
| 0 | LOW | SAFE | 0 | `design-it/minimalism` | — |
| 0 | LOW | SAFE | 0 | `design-it/monochromatic-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/neo-brutalism` | — |
| 0 | LOW | SAFE | 0 | `design-it/neumorphism` | — |
| 0 | LOW | SAFE | 0 | `design-it/retro-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/retro-futurism` | — |
| 0 | LOW | SAFE | 0 | `design-it/sci-fi-interface` | — |
| 0 | LOW | SAFE | 0 | `design-it/skeuomorphism` | — |
| 0 | LOW | SAFE | 0 | `design-it/soft-pastel` | — |
| 0 | LOW | SAFE | 0 | `design-it/spatial-computing-ui` | — |
| 0 | LOW | SAFE | 0 | `design-it/spatial-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/swiss-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/synthwave` | — |
| 0 | LOW | SAFE | 0 | `design-it/tile-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/typography-first` | — |
| 0 | LOW | SAFE | 0 | `design-it/vaporwave` | — |
| 0 | LOW | SAFE | 0 | `design-it/vibrant-maximalism` | — |
| 0 | LOW | SAFE | 0 | `design-it/widget-based-design` | — |
| 0 | LOW | SAFE | 0 | `design-it/y2k-design` | — |
| 0 | LOW | SAFE | 0 | `design-orchestration` | — |
| 0 | LOW | SAFE | 0 | `design-philosophy` | — |
| 0 | LOW | SAFE | 0 | `design-space-explore` | — |
| 0 | LOW | SAFE | 0 | `design-spells` | — |
| 0 | LOW | SAFE | 0 | `design-system` | — |
| 0 | LOW | SAFE | 0 | `design-system-starter` | — |
| 0 | LOW | SAFE | 0 | `design-thinking` | — |
| 0 | LOW | SAFE | 0 | `design-ux` | — |
| 0 | LOW | SAFE | 0 | `deslop` | — |
| 0 | LOW | SAFE | 0 | `deslop-shared-libs` | — |
| 0 | LOW | SAFE | 0 | `detect-ai-text` | — |
| 0 | LOW | SAFE | 0 | `deterministic-design` | — |
| 0 | LOW | CAUTION | 0 | `dev-to-hashnode` | — |
| 0 | LOW | SAFE | 0 | `devcontainer-setup` | — |
| 0 | LOW | SAFE | 0 | `devcontainers` | — |
| 0 | LOW | SAFE | 0 | `developer-advocacy` | — |
| 0 | LOW | SAFE | 0 | `developer-audience-context` | — |
| 0 | LOW | SAFE | 0 | `developer-churn` | — |
| 0 | LOW | SAFE | 0 | `developer-listening` | — |
| 0 | LOW | SAFE | 0 | `developer-newsletter` | — |
| 0 | LOW | SAFE | 0 | `developer-sandbox` | — |
| 0 | LOW | SAFE | 0 | `developer-seo` | — |
| 0 | LOW | SAFE | 0 | `developer-signup-flow` | — |
| 0 | LOW | SAFE | 0 | `development` | — |
| 0 | LOW | SAFE | 0 | `devfleet` | — |
| 0 | LOW | SAFE | 0 | `device-frames` | — |
| 0 | LOW | SAFE | 0 | `devops-troubleshooter` | — |
| 0 | LOW | CAUTION | 0 | `devrel-content` | — |
| 0 | LOW | CAUTION | 0 | `dexter-finance` | — |
| 0 | LOW | SAFE | 0 | `dhdna-profiler` | — |
| 0 | LOW | SAFE | 0 | `diagnose-android-overheating` | — |
| 0 | LOW | SAFE | 0 | `diagram-generator` | — |
| 0 | LOW | SAFE | 0 | `diagrammer` | — |
| 0 | LOW | SAFE | 0 | `dialectic-citation-guard` | — |
| 0 | LOW | SAFE | 0 | `didyouread` | — |
| 0 | LOW | SAFE | 0 | `diff-marketing` | — |
| 0 | LOW | SAFE | 0 | `differential-review` | — |
| 0 | LOW | SAFE | 0 | `digital-forensics` | — |
| 0 | LOW | SAFE | 0 | `directory-submissions` | — |
| 0 | LOW | SAFE | 0 | `disciplinary-pip-tracker` | — |
| 0 | LOW | SAFE | 0 | `discover` | — |
| 0 | LOW | SAFE | 0 | `dispatch` | — |
| 0 | LOW | SAFE | 0 | `dispatching-parallel-agents` | — |
| 0 | LOW | SAFE | 0 | `distributed-tracing` | — |
| 0 | LOW | SAFE | 0 | `distributed-training-accelerate` | — |
| 0 | LOW | SAFE | 0 | `distributed-training-megatron-core` | — |
| 0 | LOW | SAFE | 0 | `distributed-training-pytorch-lightning` | — |
| 0 | LOW | SAFE | 0 | `ditto` | — |
| 0 | LOW | SAFE | 0 | `diypets-creator` | — |
| 0 | LOW | SAFE | 0 | `django-access-review` | — |
| 0 | LOW | SAFE | 0 | `django-celery` | — |
| 0 | LOW | SAFE | 0 | `django-patterns` | — |
| 0 | LOW | SAFE | 0 | `django-perf-review` | — |
| 0 | LOW | SAFE | 0 | `django-pro` | — |
| 0 | LOW | SAFE | 0 | `django-tdd` | — |
| 0 | LOW | SAFE | 0 | `django-verification` | — |
| 0 | LOW | SAFE | 0 | `dmux-workflows` | — |
| 0 | LOW | SAFE | 0 | `dns-record-analyzer` | — |
| 0 | LOW | CAUTION | 0 | `doc-coauthoring` | — |
| 0 | LOW | SAFE | 0 | `doc-parser` | — |
| 0 | LOW | SAFE | 0 | `doc2math` | — |
| 0 | LOW | SAFE | 0 | `docs-architect` | — |
| 0 | LOW | SAFE | 0 | `docs-generator` | — |
| 0 | LOW | SAFE | 0 | `docs-guard` | — |
| 0 | LOW | SAFE | 0 | `docs-search` | — |
| 0 | LOW | SAFE | 0 | `document-app` | — |
| 0 | LOW | SAFE | 0 | `document-management-system` | — |
| 0 | LOW | SAFE | 0 | `documentation` | — |
| 0 | LOW | SAFE | 0 | `documentation-and-adrs` | — |
| 0 | LOW | SAFE | 0 | `documentation-lookup` | — |
| 0 | LOW | SAFE | 0 | `documentation-templates` | — |
| 0 | LOW | SAFE | 0 | `docusign-automation` | — |
| 0 | LOW | SAFE | 0 | `dollar-bill-texture-shader-figma` | — |
| 0 | LOW | SAFE | 0 | `domain` | — |
| 0 | LOW | SAFE | 0 | `domain-analysis` | — |
| 0 | LOW | SAFE | 0 | `domain-driven-design` | — |
| 0 | LOW | SAFE | 0 | `domain-identification-grouping` | — |
| 0 | LOW | SAFE | 0 | `domain-modeling` | — |
| 0 | LOW | SAFE | 0 | `domain-name-brainstormer` | — |
| 0 | LOW | SAFE | 0 | `doomsday-escrow` | — |
| 0 | LOW | SAFE | 0 | `doordash-allergy-shield` | — |
| 0 | LOW | SAFE | 0 | `doordash-group-orders` | — |
| 0 | LOW | SAFE | 0 | `doordash-order-ledger` | — |
| 0 | LOW | SAFE | 0 | `dopamine-talk` | — |
| 0 | LOW | SAFE | 0 | `dora-metrics` | — |
| 0 | LOW | SAFE | 0 | `dos-verify-done-claims` | — |
| 0 | LOW | SAFE | 0 | `dotnet-architect` | — |
| 0 | LOW | SAFE | 0 | `dotnet-backend` | — |
| 0 | LOW | SAFE | 0 | `dotnet-backend-patterns` | — |
| 0 | LOW | SAFE | 0 | `dotnet-patterns` | — |
| 0 | LOW | SAFE | 0 | `dox-init` | — |
| 0 | LOW | SAFE | 0 | `draft-my-comments` | — |
| 0 | LOW | SAFE | 0 | `draft-nda` | — |
| 0 | LOW | CAUTION | 0 | `dream-queue` | — |
| 0 | LOW | SAFE | 0 | `droidxray-debug` | — |
| 0 | LOW | SAFE | 0 | `dropbox-automation` | — |
| 0 | LOW | SAFE | 0 | `dsh-deepread` | — |
| 0 | LOW | SAFE | 0 | `dspy` | — |
| 0 | LOW | SAFE | 0 | `dummy-dataset` | — |
| 0 | LOW | SAFE | 0 | `durable-objects` | — |
| 0 | LOW | SAFE | 0 | `dvc` | — |
| 0 | LOW | SAFE | 0 | `dwarf-expert` | — |
| 0 | LOW | SAFE | 0 | `dx-optimizer` | — |
| 0 | LOW | SAFE | 0 | `dynamic-workflow-mode` | — |
| 0 | LOW | SAFE | 0 | `e2e-testing` | — |
| 0 | LOW | SAFE | 0 | `ea` | — |
| 0 | LOW | SAFE | 0 | `earllm-build` | — |
| 0 | LOW | SAFE | 0 | `eas-update-insights` | — |
| 0 | LOW | SAFE | 0 | `ecc-recipes` | — |
| 0 | LOW | SAFE | 0 | `ecc-tools-cost-audit` | — |
| 0 | LOW | CAUTION | 0 | `echarts` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-ai-docs` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-bundle-analysis` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-changesets` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-ci-maintenance` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-dependency-maintenance` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-effect-development` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-jsdocs` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-migration-guidance` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-package-development` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-performance-analysis` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-test-development` | — |
| 0 | LOW | SAFE | 0 | `effect-smol-vendored-assets` | — |
| 0 | LOW | SAFE | 0 | `effect-ts` | — |
| 0 | LOW | SAFE | 0 | `elevenlabs` | — |
| 0 | LOW | SAFE | 0 | `elixir-pro` | — |
| 0 | LOW | CAUTION | 0 | `elysia` | — |
| 0 | LOW | SAFE | 0 | `email-composer` | — |
| 0 | LOW | SAFE | 0 | `email-deliverability-debugger` | — |
| 0 | LOW | SAFE | 0 | `email-drafter` | — |
| 0 | LOW | SAFE | 0 | `email-issue-fixer` | — |
| 0 | LOW | SAFE | 0 | `email-marketing-bible` | — |
| 0 | LOW | SAFE | 0 | `email-ops` | — |
| 0 | LOW | SAFE | 0 | `email-security` | — |
| 0 | LOW | SAFE | 0 | `email-sequence` | — |
| 0 | LOW | CAUTION | 0 | `email-template-builder` | — |
| 0 | LOW | SAFE | 0 | `email-testing` | — |
| 0 | LOW | SAFE | 0 | `embedded-iot-mentor` | — |
| 0 | LOW | SAFE | 0 | `embedding-strategies` | — |
| 0 | LOW | CAUTION | 0 | `emergency-card` | — |
| 0 | LOW | SAFE | 0 | `emerging-techniques-knowledge-distillation` | — |
| 0 | LOW | SAFE | 0 | `emerging-techniques-model-pruning` | — |
| 0 | LOW | SAFE | 0 | `emerging-techniques-moe-training` | — |
| 0 | LOW | SAFE | 0 | `emerging-techniques-speculative-decoding` | — |
| 0 | LOW | CAUTION | 0 | `emil-design-eng` | — |
| 0 | LOW | SAFE | 0 | `emotional-arc-designer` | — |
| 0 | LOW | SAFE | 0 | `employee-suggestion-hub` | — |
| 0 | LOW | SAFE | 0 | `ena-database` | — |
| 0 | LOW | SAFE | 0 | `enhance-prompt` | — |
| 0 | LOW | SAFE | 0 | `enterprise-agent-ops` | — |
| 0 | LOW | SAFE | 0 | `environment` | — |
| 0 | LOW | SAFE | 0 | `envoy` | — |
| 0 | LOW | SAFE | 0 | `eol-resistor-calculator` | — |
| 0 | LOW | SAFE | 0 | `error-debugging-multi-agent-review` | — |
| 0 | LOW | SAFE | 0 | `error-detective` | — |
| 0 | LOW | SAFE | 0 | `error-diagnostics-smart-debug` | — |
| 0 | LOW | SAFE | 0 | `error-handling` | — |
| 0 | LOW | SAFE | 0 | `esign-field-placement` | — |
| 0 | LOW | SAFE | 0 | `esl-price-sync` | — |
| 0 | LOW | SAFE | 0 | `esop-equity-tracker` | — |
| 0 | LOW | SAFE | 0 | `ethalys-payment-guard` | — |
| 0 | LOW | SAFE | 0 | `ethers-js` | — |
| 0 | LOW | SAFE | 0 | `etsy-review-research` | — |
| 0 | LOW | SAFE | 0 | `etsy-search-listings` | — |
| 0 | LOW | SAFE | 0 | `etsy-shop-sales-history` | — |
| 0 | LOW | SAFE | 0 | `eu-uk-gmp-inspection-readiness` | — |
| 0 | LOW | SAFE | 0 | `eval` | — |
| 0 | LOW | SAFE | 0 | `eval-genius` | — |
| 0 | LOW | SAFE | 0 | `eval-harness` | — |
| 0 | LOW | SAFE | 0 | `evaluation` | — |
| 0 | LOW | SAFE | 0 | `event-sourcing-architect` | — |
| 0 | LOW | SAFE | 0 | `event-staffing-compliance` | — |
| 0 | LOW | SAFE | 0 | `event-staffing-ordering` | — |
| 0 | LOW | SAFE | 0 | `event-store-design` | — |
| 0 | LOW | CAUTION | 0 | `eventbridge` | — |
| 0 | LOW | SAFE | 0 | `events-activities` | — |
| 0 | LOW | SAFE | 0 | `evm-token-decimals` | — |
| 0 | LOW | CAUTION | 1 | `evolution` | SC2 |
| 0 | LOW | SAFE | 0 | `evolution-concept` | — |
| 0 | LOW | SAFE | 0 | `example-command` | — |
| 0 | LOW | SAFE | 0 | `example-skill` | — |
| 0 | LOW | SAFE | 0 | `examprep-ai` | — |
| 0 | LOW | CAUTION | 0 | `excalidraw` | — |
| 0 | LOW | SAFE | 0 | `excel-processor` | — |
| 0 | LOW | SAFE | 0 | `execute` | — |
| 0 | LOW | SAFE | 0 | `executive-resume-writer` | — |
| 0 | LOW | SAFE | 0 | `expansion-retention` | — |
| 0 | LOW | SAFE | 0 | `expense-management` | — |
| 0 | LOW | SAFE | 0 | `expense-report` | — |
| 0 | LOW | SAFE | 0 | `experiment-designer` | — |
| 0 | LOW | SAFE | 0 | `experimental-design` | — |
| 0 | LOW | SAFE | 0 | `explain-like-socrates` | — |
| 0 | LOW | SAFE | 0 | `exploded-view` | — |
| 0 | LOW | SAFE | 0 | `expo-deployment` | — |
| 0 | LOW | SAFE | 0 | `expo-design-system` | — |
| 0 | LOW | SAFE | 0 | `expo-dom` | — |
| 0 | LOW | SAFE | 0 | `expo-project-structure` | — |
| 0 | LOW | CAUTION | 0 | `external-dns` | — |
| 0 | LOW | SAFE | 0 | `extract` | — |
| 0 | LOW | SAFE | 0 | `extract-document-data` | — |
| 0 | LOW | SAFE | 0 | `fable-goal` | — |
| 0 | LOW | SAFE | 0 | `facial-anthropometry-norms` | — |
| 0 | LOW | SAFE | 0 | `fact-check-x-complete` | — |
| 0 | LOW | SAFE | 0 | `faf-context` | — |
| 0 | LOW | SAFE | 0 | `faf-go` | — |
| 0 | LOW | CAUTION | 0 | `faker` | — |
| 0 | LOW | SAFE | 0 | `fal-audio` | — |
| 0 | LOW | SAFE | 0 | `fal-generate` | — |
| 0 | LOW | SAFE | 0 | `fal-image-edit` | — |
| 0 | LOW | SAFE | 0 | `fal-platform` | — |
| 0 | LOW | SAFE | 0 | `fal-upscale` | — |
| 0 | LOW | SAFE | 0 | `fal-workflow` | — |
| 0 | LOW | SAFE | 0 | `falkordb` | — |
| 0 | LOW | SAFE | 0 | `falsify` | — |
| 0 | LOW | SAFE | 0 | `family-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `family-tree-builder` | — |
| 0 | LOW | SAFE | 0 | `faq` | — |
| 0 | LOW | SAFE | 0 | `fast-check` | — |
| 0 | LOW | SAFE | 0 | `fastapi` | — |
| 0 | LOW | SAFE | 0 | `fastapi-endpoint` | — |
| 0 | LOW | SAFE | 0 | `fastapi-pro` | — |
| 0 | LOW | SAFE | 0 | `fastapi-router-py` | — |
| 0 | LOW | SAFE | 0 | `faster-whisper-karaoke-silence-cutter` | — |
| 0 | LOW | SAFE | 0 | `fastify` | — |
| 0 | LOW | SAFE | 0 | `fda-483-readiness` | — |
| 0 | LOW | SAFE | 0 | `fda-crl-pai-cmc-readiness` | — |
| 0 | LOW | SAFE | 0 | `fda-food-safety-auditor` | — |
| 0 | LOW | SAFE | 0 | `fda-medtech-compliance-auditor` | — |
| 0 | LOW | SAFE | 0 | `fda-qsr-audit-prep` | — |
| 0 | LOW | SAFE | 0 | `feature-design-assistant` | — |
| 0 | LOW | SAFE | 0 | `feature-flag-manager` | — |
| 0 | LOW | SAFE | 0 | `feature-flags` | — |
| 0 | LOW | SAFE | 0 | `feedback-analysis` | — |
| 0 | LOW | SAFE | 0 | `ffmpeg-bgm-auto-duck-loop` | — |
| 0 | LOW | SAFE | 0 | `ffmpeg-lufs-voiceover-mastering` | — |
| 0 | LOW | SAFE | 0 | `ffmpeg-screen-recording-zoom-polish` | — |
| 0 | LOW | SAFE | 0 | `ffuf-claude-skill` | — |
| 0 | LOW | SAFE | 0 | `figma-automation` | — |
| 0 | LOW | SAFE | 0 | `file-organizer` | — |
| 0 | LOW | SAFE | 0 | `file-upload-processor` | — |
| 0 | LOW | SAFE | 0 | `film-crew` | — |
| 0 | LOW | SAFE | 0 | `finance-billing-ops` | — |
| 0 | LOW | SAFE | 0 | `find-bugs` | — |
| 0 | LOW | CAUTION | 0 | `fine-tuning-peft` | — |
| 0 | LOW | SAFE | 0 | `finetune-llm` | — |
| 0 | LOW | SAFE | 0 | `finite-batch-job` | — |
| 0 | LOW | CAUTION | 0 | `firebase` | — |
| 0 | LOW | SAFE | 0 | `first-customers` | — |
| 0 | LOW | SAFE | 0 | `fitness-analyzer` | — |
| 0 | LOW | SAFE | 0 | `five-axis-code-review` | — |
| 0 | LOW | SAFE | 0 | `fix-review` | — |
| 0 | LOW | SAFE | 0 | `fixing-accessibility` | — |
| 0 | LOW | SAFE | 0 | `fixing-metadata` | — |
| 0 | LOW | SAFE | 0 | `fixing-motion-performance` | — |
| 0 | LOW | SAFE | 0 | `flash-compare` | — |
| 0 | LOW | SAFE | 0 | `flask` | — |
| 0 | LOW | SAFE | 0 | `flatkey-media` | — |
| 0 | LOW | SAFE | 0 | `flink` | — |
| 0 | LOW | SAFE | 0 | `flutter-expert` | — |
| 0 | LOW | SAFE | 0 | `fly-io` | — |
| 0 | LOW | SAFE | 0 | `focused-fix` | — |
| 0 | LOW | SAFE | 0 | `folder-specific-claude-and-agents-md` | — |
| 0 | LOW | SAFE | 0 | `foliyo` | — |
| 0 | LOW | SAFE | 0 | `fontsona-brand-fonts` | — |
| 0 | LOW | SAFE | 0 | `forecast-accuracy-review` | — |
| 0 | LOW | SAFE | 0 | `formik` | — |
| 0 | LOW | SAFE | 0 | `formik-patterns` | — |
| 0 | LOW | SAFE | 0 | `founder-mode` | — |
| 0 | LOW | SAFE | 0 | `foundry` | — |
| 0 | LOW | CAUTION | 0 | `fp-async` | — |
| 0 | LOW | CAUTION | 0 | `fp-backend` | — |
| 0 | LOW | CAUTION | 0 | `fp-data-transforms` | — |
| 0 | LOW | SAFE | 0 | `fp-either-ref` | — |
| 0 | LOW | SAFE | 0 | `fp-option-ref` | — |
| 0 | LOW | SAFE | 0 | `fp-pipe-ref` | — |
| 0 | LOW | CAUTION | 0 | `fp-refactor` | — |
| 0 | LOW | SAFE | 0 | `fp-taskeither-ref` | — |
| 0 | LOW | CAUTION | 0 | `fp-ts-errors` | — |
| 0 | LOW | CAUTION | 0 | `fp-ts-pragmatic` | — |
| 0 | LOW | CAUTION | 0 | `fp-ts-react` | — |
| 0 | LOW | SAFE | 0 | `fp-types-ref` | — |
| 0 | LOW | SAFE | 0 | `frame-capture` | — |
| 0 | LOW | SAFE | 0 | `framework-migration-legacy-modernize` | — |
| 0 | LOW | SAFE | 0 | `free-tool-strategy` | — |
| 0 | LOW | SAFE | 0 | `free-tools` | — |
| 0 | LOW | CAUTION | 0 | `freeze` | — |
| 0 | LOW | SAFE | 0 | `freqtrade` | — |
| 0 | LOW | SAFE | 0 | `freshdesk-automation` | — |
| 0 | LOW | SAFE | 0 | `freshservice-automation` | — |
| 0 | LOW | SAFE | 0 | `frontend-a11y` | — |
| 0 | LOW | SAFE | 0 | `frontend-api-integration-patterns` | — |
| 0 | LOW | SAFE | 0 | `frontend-design` | — |
| 0 | LOW | CAUTION | 0 | `frontend-design-direction` | — |
| 0 | LOW | SAFE | 0 | `frontend-design-review` | — |
| 0 | LOW | CAUTION | 0 | `frontend-dev-guidelines` | — |
| 0 | LOW | SAFE | 0 | `frontend-developer` | — |
| 0 | LOW | CAUTION | 0 | `frontend-mobile-development-component-scaffold` | — |
| 0 | LOW | CAUTION | 0 | `frontend-patterns` | — |
| 0 | LOW | SAFE | 0 | `frontend-security-coder` | — |
| 0 | LOW | SAFE | 0 | `frontend-to-backend-requirements` | — |
| 0 | LOW | SAFE | 0 | `frontend-ui-engineering` | — |
| 0 | LOW | SAFE | 0 | `frp` | — |
| 0 | LOW | SAFE | 0 | `fsharp-testing` | — |
| 0 | LOW | SAFE | 0 | `fsi-compliance-checker` | — |
| 0 | LOW | SAFE | 0 | `full-output-enforcement` | — |
| 0 | LOW | SAFE | 0 | `full-stack-orchestration-full-stack-feature` | — |
| 0 | LOW | SAFE | 0 | `game-changing-features` | — |
| 0 | LOW | SAFE | 0 | `game-development` | — |
| 0 | LOW | SAFE | 0 | `game-development/2d-games` | — |
| 0 | LOW | SAFE | 0 | `game-development/3d-games` | — |
| 0 | LOW | SAFE | 0 | `game-development/engine-selection` | — |
| 0 | LOW | SAFE | 0 | `game-development/game-art` | — |
| 0 | LOW | SAFE | 0 | `game-development/game-audio` | — |
| 0 | LOW | SAFE | 0 | `game-development/game-design` | — |
| 0 | LOW | SAFE | 0 | `game-development/mobile-games` | — |
| 0 | LOW | SAFE | 0 | `game-development/multiplayer` | — |
| 0 | LOW | SAFE | 0 | `game-development/pc-games` | — |
| 0 | LOW | SAFE | 0 | `game-development/vr-ar` | — |
| 0 | LOW | SAFE | 0 | `game-development/web-games` | — |
| 0 | LOW | SAFE | 0 | `gamification-engine` | — |
| 0 | LOW | SAFE | 0 | `gc-review` | — |
| 0 | LOW | SAFE | 0 | `gcp-alloydb` | — |
| 0 | LOW | SAFE | 0 | `gcp-audit-logs` | — |
| 0 | LOW | SAFE | 0 | `gcp-bigquery` | — |
| 0 | LOW | CAUTION | 0 | `gcp-cloud-functions` | — |
| 0 | LOW | SAFE | 0 | `gcp-cloud-sql` | — |
| 0 | LOW | SAFE | 0 | `gcp-gke` | — |
| 0 | LOW | SAFE | 0 | `gcp-networking` | — |
| 0 | LOW | SAFE | 0 | `gcp-networking-observability` | — |
| 0 | LOW | SAFE | 0 | `gcp-waf-cost-optimization` | — |
| 0 | LOW | SAFE | 0 | `gdpr-audit-prep` | — |
| 0 | LOW | SAFE | 0 | `gdpr-compliance` | — |
| 0 | LOW | SAFE | 0 | `gemini-api-agent-platform` | — |
| 0 | LOW | SAFE | 0 | `gemini-api-dev` | — |
| 0 | LOW | SAFE | 0 | `gemini-live-api-dev` | — |
| 0 | LOW | SAFE | 0 | `general-review-kernel` | — |
| 0 | LOW | SAFE | 0 | `generate-data` | — |
| 0 | LOW | SAFE | 0 | `generating-python-installer` | — |
| 0 | LOW | SAFE | 0 | `generative-engine-optimization` | — |
| 0 | LOW | SAFE | 0 | `generative-illustration` | — |
| 0 | LOW | SAFE | 0 | `genie-4-live-world` | — |
| 0 | LOW | SAFE | 0 | `geniml` | — |
| 0 | LOW | SAFE | 0 | `genmagic-media` | — |
| 0 | LOW | SAFE | 0 | `geo-audit` | — |
| 0 | LOW | SAFE | 0 | `geo-brand-mentions` | — |
| 0 | LOW | SAFE | 0 | `geo-citability` | — |
| 0 | LOW | SAFE | 0 | `geo-compare` | — |
| 0 | LOW | SAFE | 0 | `geo-content` | — |
| 0 | LOW | SAFE | 0 | `geo-crawlers` | — |
| 0 | LOW | SAFE | 0 | `geo-database` | — |
| 0 | LOW | SAFE | 0 | `geo-llmstxt` | — |
| 0 | LOW | SAFE | 0 | `geo-platform-optimizer` | — |
| 0 | LOW | SAFE | 0 | `geo-proposal` | — |
| 0 | LOW | SAFE | 0 | `geo-report` | — |
| 0 | LOW | SAFE | 0 | `geo-report-pdf` | — |
| 0 | LOW | SAFE | 0 | `geo-schema` | — |
| 0 | LOW | SAFE | 0 | `geo-technical` | — |
| 0 | LOW | SAFE | 0 | `geoffrey-hinton` | — |
| 0 | LOW | SAFE | 0 | `get-seen-in-replies` | — |
| 0 | LOW | SAFE | 0 | `gh-attach` | — |
| 0 | LOW | SAFE | 0 | `gh-image` | — |
| 0 | LOW | SAFE | 0 | `gh-review-requests` | — |
| 0 | LOW | SAFE | 0 | `gha-security-review` | — |
| 0 | LOW | SAFE | 0 | `ghidra` | — |
| 0 | LOW | SAFE | 0 | `ghidra-reverse` | — |
| 0 | LOW | SAFE | 0 | `ghost-qa` | — |
| 0 | LOW | SAFE | 0 | `gifenc` | — |
| 0 | LOW | SAFE | 0 | `gin` | — |
| 0 | LOW | SAFE | 0 | `ginkgo-cloud-lab` | — |
| 0 | LOW | SAFE | 0 | `git-commit-helper` | — |
| 0 | LOW | SAFE | 0 | `git-commit-message` | — |
| 0 | LOW | SAFE | 0 | `git-commit-pro` | — |
| 0 | LOW | SAFE | 0 | `git-context-controller` | — |
| 0 | LOW | SAFE | 0 | `git-evidence-cv` | — |
| 0 | LOW | SAFE | 0 | `git-pr-workflows-onboard` | — |
| 0 | LOW | SAFE | 0 | `git-pushing` | — |
| 0 | LOW | SAFE | 0 | `github` | — |
| 0 | LOW | SAFE | 0 | `github-actions-debugger` | — |
| 0 | LOW | SAFE | 0 | `github-automation` | — |
| 0 | LOW | SAFE | 0 | `github-issue-creator` | — |
| 0 | LOW | SAFE | 0 | `gitlab-automation` | — |
| 0 | LOW | SAFE | 0 | `givagent` | — |
| 0 | LOW | SAFE | 0 | `global-hiring-eor-cost-audit` | — |
| 0 | LOW | SAFE | 0 | `gmail-automation` | — |
| 0 | LOW | SAFE | 0 | `gmail-privacy-shield` | — |
| 0 | LOW | SAFE | 0 | `gmod-addon-maker` | — |
| 0 | LOW | SAFE | 0 | `go-concurrency-patterns` | — |
| 0 | LOW | SAFE | 0 | `go-in-depth` | — |
| 0 | LOW | SAFE | 0 | `go-rust-reverse` | — |
| 0 | LOW | SAFE | 0 | `go-to-market` | — |
| 0 | LOW | SAFE | 0 | `goal-analyzer` | — |
| 0 | LOW | SAFE | 0 | `goal-loop` | — |
| 0 | LOW | SAFE | 0 | `godot-4-migration` | — |
| 0 | LOW | SAFE | 0 | `godot-gdscript-patterns` | — |
| 0 | LOW | SAFE | 0 | `godot-patterns` | — |
| 0 | LOW | SAFE | 0 | `godot-testing` | — |
| 0 | LOW | SAFE | 0 | `golang-patterns` | — |
| 0 | LOW | SAFE | 0 | `golang-pro` | — |
| 0 | LOW | CAUTION | 0 | `golang-testing` | — |
| 0 | LOW | SAFE | 0 | `google-analytics-automation` | — |
| 0 | LOW | SAFE | 0 | `google-calendar-automation` | — |
| 0 | LOW | SAFE | 0 | `google-cloud-onboarding` | — |
| 0 | LOW | SAFE | 0 | `google-cloud-waf-cost-optimization` | — |
| 0 | LOW | SAFE | 0 | `google-cloud-waf-reliability` | — |
| 0 | LOW | SAFE | 0 | `google-cloud-waf-security` | — |
| 0 | LOW | SAFE | 0 | `google-code-review` | — |
| 0 | LOW | SAFE | 0 | `google-drive-automation` | — |
| 0 | LOW | SAFE | 0 | `google-indexing` | — |
| 0 | LOW | SAFE | 0 | `google-no-code` | — |
| 0 | LOW | SAFE | 0 | `google-sheets-automation` | — |
| 0 | LOW | SAFE | 0 | `google-slides-automation` | — |
| 0 | LOW | SAFE | 0 | `google-workspace-ops` | — |
| 0 | LOW | SAFE | 0 | `googlesheets-automation` | — |
| 0 | LOW | SAFE | 0 | `gpt-taste` | — |
| 0 | LOW | SAFE | 0 | `gpu-rental-budget` | — |
| 0 | LOW | CAUTION | 0 | `graceful-shutdown` | — |
| 0 | LOW | SAFE | 0 | `gradio` | — |
| 0 | LOW | SAFE | 0 | `grafana-dashboards` | — |
| 0 | LOW | SAFE | 0 | `grammar-check` | — |
| 0 | LOW | SAFE | 0 | `graphify` | — |
| 0 | LOW | SAFE | 0 | `graphql-architect` | — |
| 0 | LOW | SAFE | 0 | `graphql-schema` | — |
| 0 | LOW | SAFE | 0 | `great-expectations` | — |
| 0 | LOW | SAFE | 0 | `grill-me` | — |
| 0 | LOW | SAFE | 0 | `grill-with-docs` | — |
| 0 | LOW | SAFE | 0 | `grilling` | — |
| 0 | LOW | SAFE | 0 | `grow-sustainably` | — |
| 0 | LOW | SAFE | 0 | `growth-engine` | — |
| 0 | LOW | SAFE | 0 | `growth-loops` | — |
| 0 | LOW | SAFE | 0 | `growth-strategy` | — |
| 0 | LOW | SAFE | 0 | `grpc-golang` | — |
| 0 | LOW | SAFE | 0 | `gsap` | — |
| 0 | LOW | SAFE | 0 | `gsc-pap` | — |
| 0 | LOW | SAFE | 0 | `gtars` | — |
| 0 | LOW | SAFE | 0 | `gtm-engineering` | — |
| 0 | LOW | SAFE | 0 | `gtm-metrics` | — |
| 0 | LOW | SAFE | 0 | `gtm-motions` | — |
| 0 | LOW | SAFE | 0 | `gtm-strategy` | — |
| 0 | LOW | CAUTION | 0 | `guard` | — |
| 0 | LOW | SAFE | 0 | `guidance` | — |
| 0 | LOW | SAFE | 0 | `gwas-database` | — |
| 0 | LOW | SAFE | 0 | `gxp-validation-csa` | — |
| 0 | LOW | SAFE | 0 | `hackathon` | — |
| 0 | LOW | SAFE | 0 | `handoff` | — |
| 0 | LOW | SAFE | 0 | `hard-call` | — |
| 0 | LOW | SAFE | 0 | `hardware-security` | — |
| 0 | LOW | SAFE | 0 | `haryai-mcp` | — |
| 0 | LOW | SAFE | 0 | `haskell-pro` | — |
| 0 | LOW | CAUTION | 0 | `hatchet` | — |
| 0 | LOW | SAFE | 0 | `haystack` | — |
| 0 | LOW | SAFE | 0 | `headline-psychologist` | — |
| 0 | LOW | SAFE | 0 | `health-trend-analyzer` | — |
| 0 | LOW | SAFE | 0 | `health-wellness` | — |
| 0 | LOW | SAFE | 0 | `healthcare-cdss-patterns` | — |
| 0 | LOW | SAFE | 0 | `healthcare-emr-patterns` | — |
| 0 | LOW | SAFE | 0 | `healthcare-job-search` | — |
| 0 | LOW | SAFE | 0 | `healthcare-phi-compliance` | — |
| 0 | LOW | SAFE | 0 | `helium-mcp` | — |
| 0 | LOW | SAFE | 0 | `hello` | — |
| 0 | LOW | SAFE | 0 | `helpdesk-automation` | — |
| 0 | LOW | SAFE | 0 | `hermes-blind` | — |
| 0 | LOW | SAFE | 0 | `hermes-imports` | — |
| 0 | LOW | SAFE | 0 | `hexagonal-architecture` | — |
| 0 | LOW | SAFE | 0 | `hf-share-trace` | — |
| 0 | LOW | SAFE | 0 | `hf-space-static` | — |
| 0 | LOW | SAFE | 0 | `hierarchical-agent-memory` | — |
| 0 | LOW | SAFE | 0 | `hig-components-content` | — |
| 0 | LOW | SAFE | 0 | `hig-components-dialogs` | — |
| 0 | LOW | SAFE | 0 | `hig-components-search` | — |
| 0 | LOW | SAFE | 0 | `hig-components-status` | — |
| 0 | LOW | SAFE | 0 | `high-end-visual-design` | — |
| 0 | LOW | SAFE | 0 | `histolab` | — |
| 0 | LOW | SAFE | 0 | `homelab-network-setup` | — |
| 0 | LOW | SAFE | 0 | `homelab-vlan-segmentation` | — |
| 0 | LOW | SAFE | 0 | `honest-link-outreach` | — |
| 0 | LOW | SAFE | 0 | `hono` | — |
| 0 | LOW | SAFE | 0 | `hosted-agents` | — |
| 0 | LOW | SAFE | 0 | `hosted-agents-v2-py` | — |
| 0 | LOW | SAFE | 0 | `hotjar` | — |
| 0 | LOW | CAUTION | 0 | `hotwire` | — |
| 0 | LOW | SAFE | 0 | `houdini` | — |
| 0 | LOW | SAFE | 0 | `hr-pro` | — |
| 0 | LOW | SAFE | 0 | `hub-init` | — |
| 0 | LOW | SAFE | 0 | `hub-status` | — |
| 0 | LOW | SAFE | 0 | `hubspot-automation` | — |
| 0 | LOW | CAUTION | 0 | `hugging-face-gradio` | — |
| 0 | LOW | SAFE | 0 | `hugging-face-tool-builder` | — |
| 0 | LOW | SAFE | 0 | `huggingface` | — |
| 0 | LOW | SAFE | 0 | `huggingface-best` | — |
| 0 | LOW | SAFE | 0 | `huggingface-trackio` | — |
| 0 | LOW | SAFE | 0 | `humanless-wait-contract` | — |
| 0 | LOW | SAFE | 0 | `hunt-cache-poison` | — |
| 0 | LOW | SAFE | 0 | `hunt-captcha-bypass` | — |
| 0 | LOW | SAFE | 0 | `hunt-clickjacking` | — |
| 0 | LOW | SAFE | 0 | `hunt-exceptional-conditions` | — |
| 0 | LOW | SAFE | 0 | `hunt-fintech-graphql` | — |
| 0 | LOW | SAFE | 0 | `hunt-forgot-password` | — |
| 0 | LOW | SAFE | 0 | `hunt-html-injection` | — |
| 0 | LOW | SAFE | 0 | `hunt-http-smuggling` | — |
| 0 | LOW | SAFE | 0 | `hunt-mfa-bypass` | — |
| 0 | LOW | SAFE | 0 | `hunt-ntlm-info` | — |
| 0 | LOW | SAFE | 0 | `hunt-shadow-api` | — |
| 0 | LOW | SAFE | 0 | `huntapi-mcp` | — |
| 0 | LOW | SAFE | 0 | `hybrid-cloud-architect` | — |
| 0 | LOW | SAFE | 0 | `hybrid-cloud-networking` | — |
| 0 | LOW | SAFE | 0 | `hybrid-search-implementation` | — |
| 0 | LOW | SAFE | 0 | `hyperexecute-skill` | — |
| 0 | LOW | SAFE | 0 | `hypothesis` | — |
| 0 | LOW | SAFE | 0 | `i-have-adhd` | — |
| 0 | LOW | SAFE | 0 | `i18next` | — |
| 0 | LOW | SAFE | 0 | `ibc-building-codes` | — |
| 0 | LOW | SAFE | 0 | `ibis` | — |
| 0 | LOW | SAFE | 0 | `iconsax-library` | — |
| 0 | LOW | SAFE | 0 | `idea-autopsy` | — |
| 0 | LOW | SAFE | 0 | `idea-darwin` | — |
| 0 | LOW | SAFE | 0 | `idea-evaluator` | — |
| 0 | LOW | SAFE | 0 | `idea-evaluator/idea-evaluator-con` | — |
| 0 | LOW | SAFE | 0 | `idea-evaluator/idea-evaluator-pro` | — |
| 0 | LOW | SAFE | 0 | `idea-os` | — |
| 0 | LOW | SAFE | 0 | `idea-refine` | — |
| 0 | LOW | SAFE | 0 | `ideal-customer-profile` | — |
| 0 | LOW | SAFE | 0 | `identify-assumptions-existing` | — |
| 0 | LOW | SAFE | 0 | `identify-assumptions-new` | — |
| 0 | LOW | SAFE | 0 | `identity-federation` | — |
| 0 | LOW | SAFE | 0 | `identity-mirror` | — |
| 0 | LOW | SAFE | 0 | `idor-testing` | — |
| 0 | LOW | SAFE | 0 | `ikea-style-manual` | — |
| 0 | LOW | SAFE | 0 | `illyism-intro` | — |
| 0 | LOW | SAFE | 0 | `ilya-sutskever` | — |
| 0 | LOW | SAFE | 0 | `image` | — |
| 0 | LOW | SAFE | 0 | `image-analysis` | — |
| 0 | LOW | SAFE | 0 | `image-enhancer` | — |
| 0 | LOW | SAFE | 0 | `image-studio` | — |
| 0 | LOW | SAFE | 0 | `image-to-text` | — |
| 0 | LOW | SAFE | 0 | `imagen` | — |
| 0 | LOW | SAFE | 0 | `imcp` | — |
| 0 | LOW | SAFE | 0 | `imgix` | — |
| 0 | LOW | SAFE | 0 | `imgui` | — |
| 0 | LOW | SAFE | 0 | `implement` | — |
| 0 | LOW | SAFE | 0 | `implement-spec` | — |
| 0 | LOW | SAFE | 0 | `improve-codebase-architecture` | — |
| 0 | LOW | SAFE | 0 | `improve-ui` | — |
| 0 | LOW | SAFE | 0 | `incident-management` | — |
| 0 | LOW | SAFE | 0 | `incident-reporting-navigator` | — |
| 0 | LOW | SAFE | 0 | `incident-responder` | — |
| 0 | LOW | SAFE | 0 | `indexing-issue-auditor` | — |
| 0 | LOW | SAFE | 0 | `industrial-brutalist-ui` | — |
| 0 | LOW | SAFE | 0 | `infinite-gratitude` | — |
| 0 | LOW | SAFE | 0 | `influencer-marketing` | — |
| 0 | LOW | SAFE | 0 | `infracircle` | — |
| 0 | LOW | CAUTION | 0 | `inngest` | — |
| 0 | LOW | SAFE | 0 | `inspect-ai-regression-check` | — |
| 0 | LOW | SAFE | 0 | `inspection-to-capa` | — |
| 0 | LOW | SAFE | 0 | `inspo-to-design` | — |
| 0 | LOW | SAFE | 0 | `instagram-automation` | — |
| 0 | LOW | CAUTION | 0 | `instagram-marketing` | — |
| 0 | LOW | SAFE | 0 | `instagram-reels-45-loop-packaging` | — |
| 0 | LOW | SAFE | 0 | `instagram-reels-by-audio` | — |
| 0 | LOW | SAFE | 0 | `instructor` | — |
| 0 | LOW | SAFE | 0 | `intended-vs-implemented` | — |
| 0 | LOW | CAUTION | 0 | `interactive-portfolio` | — |
| 0 | LOW | SAFE | 0 | `intercom-automation` | — |
| 0 | LOW | SAFE | 0 | `interface-review` | — |
| 0 | LOW | SAFE | 0 | `intern-program` | — |
| 0 | LOW | SAFE | 0 | `internal-comms-anthropic` | — |
| 0 | LOW | SAFE | 0 | `internal-communication` | — |
| 0 | LOW | SAFE | 0 | `internal-narrative` | — |
| 0 | LOW | SAFE | 0 | `internet-court` | — |
| 0 | LOW | SAFE | 0 | `interview` | — |
| 0 | LOW | SAFE | 0 | `interview-me` | — |
| 0 | LOW | SAFE | 0 | `interview-prep-generator` | — |
| 0 | LOW | SAFE | 0 | `interview-script` | — |
| 0 | LOW | SAFE | 0 | `interview-style-doc-building` | — |
| 0 | LOW | SAFE | 0 | `intl-expansion` | — |
| 0 | LOW | SAFE | 0 | `investor-materials` | — |
| 0 | LOW | SAFE | 0 | `investor-outreach` | — |
| 0 | LOW | SAFE | 0 | `invoice-organizer` | — |
| 0 | LOW | SAFE | 0 | `invoices-billing` | — |
| 0 | LOW | SAFE | 0 | `invokely-statistics` | — |
| 0 | LOW | SAFE | 0 | `ios-debugger-agent` | — |
| 0 | LOW | SAFE | 0 | `ios-developer` | — |
| 0 | LOW | SAFE | 0 | `ios-flows` | — |
| 0 | LOW | SAFE | 0 | `ios-review` | — |
| 0 | LOW | SAFE | 0 | `ios-screens` | — |
| 0 | LOW | SAFE | 0 | `iron-session` | — |
| 0 | LOW | SAFE | 0 | `iso13485-audit-prep` | — |
| 0 | LOW | SAFE | 0 | `iso27001-audit-prep` | — |
| 0 | LOW | CAUTION | 0 | `iso27001-compliance` | — |
| 0 | LOW | SAFE | 0 | `isometric-technical-svg` | — |
| 0 | LOW | SAFE | 0 | `issue-grievance-tracker` | — |
| 0 | LOW | SAFE | 0 | `issues` | — |
| 0 | LOW | SAFE | 0 | `istio-traffic-management` | — |
| 0 | LOW | SAFE | 0 | `it-manager-hospital` | — |
| 0 | LOW | SAFE | 0 | `it-manager-pro` | — |
| 0 | LOW | SAFE | 0 | `iterate-pr` | — |
| 0 | LOW | SAFE | 0 | `iterative-retrieval` | — |
| 0 | LOW | SAFE | 0 | `itil-expert` | — |
| 0 | LOW | SAFE | 0 | `ito-compute` | — |
| 0 | LOW | SAFE | 0 | `ito-inference` | — |
| 0 | LOW | SAFE | 0 | `ito-training` | — |
| 0 | LOW | SAFE | 0 | `itwalks` | — |
| 0 | LOW | SAFE | 0 | `jarbird-cost-guard` | — |
| 0 | LOW | SAFE | 0 | `java-coding-standards` | — |
| 0 | LOW | SAFE | 0 | `java-pro` | — |
| 0 | LOW | SAFE | 0 | `javascript-mastery` | — |
| 0 | LOW | SAFE | 0 | `javascript-pro` | — |
| 0 | LOW | SAFE | 0 | `jet-browser` | — |
| 0 | LOW | CAUTION | 0 | `jira` | — |
| 0 | LOW | SAFE | 0 | `jira-automation` | — |
| 0 | LOW | SAFE | 0 | `job-description` | — |
| 0 | LOW | SAFE | 0 | `job-description-analyzer` | — |
| 0 | LOW | SAFE | 0 | `job-queue` | — |
| 0 | LOW | SAFE | 0 | `job-stories` | — |
| 0 | LOW | SAFE | 0 | `jobs-to-be-done-analyst` | — |
| 0 | LOW | SAFE | 0 | `joinguard` | — |
| 0 | LOW | CAUTION | 0 | `jotai` | — |
| 0 | LOW | SAFE | 0 | `jpa-patterns` | — |
| 0 | LOW | SAFE | 0 | `js-reverse` | — |
| 0 | LOW | SAFE | 0 | `json-canvas` | — |
| 0 | LOW | SAFE | 0 | `julia-pro` | — |
| 0 | LOW | SAFE | 0 | `junit-5-skill` | — |
| 0 | LOW | SAFE | 0 | `jupyter` | — |
| 0 | LOW | SAFE | 0 | `k8s-cost-optimizer` | — |
| 0 | LOW | SAFE | 0 | `k8s-security-policies` | — |
| 0 | LOW | SAFE | 0 | `kaboom` | — |
| 0 | LOW | CAUTION | 0 | `kafka` | — |
| 0 | LOW | SAFE | 0 | `kaggle-finetune` | — |
| 0 | LOW | SAFE | 0 | `kamal` | — |
| 0 | LOW | SAFE | 0 | `kdp-latex-book-typesetting` | — |
| 0 | LOW | SAFE | 0 | `keepmacawake` | — |
| 0 | LOW | SAFE | 0 | `kernel-prompt` | — |
| 0 | LOW | SAFE | 0 | `kimi-delegate` | — |
| 0 | LOW | SAFE | 0 | `klaviyo-automation` | — |
| 0 | LOW | SAFE | 0 | `knowledge-base` | — |
| 0 | LOW | CAUTION | 0 | `koa` | — |
| 0 | LOW | SAFE | 0 | `konva` | — |
| 0 | LOW | SAFE | 0 | `korean-text-qa` | — |
| 0 | LOW | SAFE | 0 | `kotler-macro-analyzer` | — |
| 0 | LOW | SAFE | 0 | `kotlin-coroutines-expert` | — |
| 0 | LOW | SAFE | 0 | `kotlin-coroutines-flows` | — |
| 0 | LOW | SAFE | 0 | `kotlin-exposed-patterns` | — |
| 0 | LOW | SAFE | 0 | `kotlin-ktor-patterns` | — |
| 0 | LOW | SAFE | 0 | `kotlin-patterns` | — |
| 0 | LOW | SAFE | 0 | `kotlin-testing` | — |
| 0 | LOW | SAFE | 0 | `koyeb` | — |
| 0 | LOW | SAFE | 0 | `kpi-dashboard-design` | — |
| 0 | LOW | SAFE | 0 | `kpi-tracker` | — |
| 0 | LOW | SAFE | 0 | `kql` | — |
| 0 | LOW | SAFE | 0 | `kubernetes-deployment` | — |
| 0 | LOW | SAFE | 0 | `kubernetes-hardening` | — |
| 0 | LOW | SAFE | 0 | `kubernetes-helm` | — |
| 0 | LOW | SAFE | 0 | `kubernetes-ops` | — |
| 0 | LOW | SAFE | 0 | `kustomize` | — |
| 0 | LOW | SAFE | 0 | `lambda-lang` | — |
| 0 | LOW | SAFE | 0 | `lambdatest-agent-skills` | — |
| 0 | LOW | SAFE | 0 | `lamindb` | — |
| 0 | LOW | CAUTION | 0 | `lancedb` | — |
| 0 | LOW | SAFE | 0 | `landing-page` | — |
| 0 | LOW | SAFE | 0 | `langchain` | — |
| 0 | LOW | SAFE | 0 | `langchain-architecture` | — |
| 0 | LOW | SAFE | 0 | `langfuse` | — |
| 0 | LOW | SAFE | 0 | `langgraph` | — |
| 0 | LOW | SAFE | 0 | `langsmith` | — |
| 0 | LOW | SAFE | 0 | `lanshu-create-ai-presenter-video` | — |
| 0 | LOW | SAFE | 0 | `laravel` | — |
| 0 | LOW | SAFE | 0 | `laravel-development-workflow` | — |
| 0 | LOW | SAFE | 0 | `laravel-expert` | — |
| 0 | LOW | SAFE | 0 | `laravel-patterns` | — |
| 0 | LOW | SAFE | 0 | `laravel-plugin-discovery` | — |
| 0 | LOW | SAFE | 0 | `laravel-tdd` | — |
| 0 | LOW | SAFE | 0 | `laravel-verification` | — |
| 0 | LOW | SAFE | 0 | `latency-critical-systems` | — |
| 0 | LOW | SAFE | 0 | `latex-paper-conversion` | — |
| 0 | LOW | SAFE | 0 | `launch` | — |
| 0 | LOW | SAFE | 0 | `launch-strategy` | — |
| 0 | LOW | SAFE | 0 | `launchdarkly` | — |
| 0 | LOW | SAFE | 0 | `layer-guard` | — |
| 0 | LOW | SAFE | 0 | `lazygit` | — |
| 0 | LOW | SAFE | 0 | `lead-enrichment` | — |
| 0 | LOW | SAFE | 0 | `lead-magnets` | — |
| 0 | LOW | SAFE | 0 | `lead-qualification` | — |
| 0 | LOW | SAFE | 0 | `lead-research-assistant` | — |
| 0 | LOW | CAUTION | 0 | `leaflet` | — |
| 0 | LOW | SAFE | 0 | `lean-canvas` | — |
| 0 | LOW | SAFE | 0 | `learning-career-development` | — |
| 0 | LOW | SAFE | 0 | `learning-opportunities` | — |
| 0 | LOW | SAFE | 0 | `leave-management` | — |
| 0 | LOW | SAFE | 0 | `ledger-tasks-yylo` | — |
| 0 | LOW | SAFE | 0 | `legacy-migration-planner` | — |
| 0 | LOW | SAFE | 0 | `legacy-modernizer` | — |
| 0 | LOW | SAFE | 0 | `legal-advisor` | — |
| 0 | LOW | SAFE | 0 | `legal-compliance-vault` | — |
| 0 | LOW | SAFE | 0 | `legal-pages` | — |
| 0 | LOW | SAFE | 0 | `leptos` | — |
| 0 | LOW | SAFE | 0 | `lesson-generator` | — |
| 0 | LOW | SAFE | 0 | `lex` | — |
| 0 | LOW | SAFE | 0 | `light-rsi` | — |
| 0 | LOW | SAFE | 0 | `lightning-architecture-review` | — |
| 0 | LOW | SAFE | 0 | `lightning-channel-factories` | — |
| 0 | LOW | SAFE | 0 | `lightning-factory-explainer` | — |
| 0 | LOW | SAFE | 0 | `linear-automation` | — |
| 0 | LOW | SAFE | 0 | `link-building` | — |
| 0 | LOW | SAFE | 0 | `linkedin-automation` | — |
| 0 | LOW | SAFE | 0 | `linkedin-cli` | — |
| 0 | LOW | SAFE | 0 | `linkedin-engagement` | — |
| 0 | LOW | SAFE | 0 | `linkedin-post-writer` | — |
| 0 | LOW | SAFE | 0 | `linkedin-profile` | — |
| 0 | LOW | SAFE | 0 | `linkedin-strategy` | — |
| 0 | LOW | CAUTION | 0 | `linkerd` | — |
| 0 | LOW | SAFE | 0 | `lintlang-audit` | — |
| 0 | LOW | SAFE | 0 | `linux-troubleshooting` | — |
| 0 | LOW | SAFE | 0 | `liquid-glass-design` | — |
| 0 | LOW | SAFE | 0 | `little-canary` | — |
| 0 | LOW | SAFE | 0 | `living-docs-governance` | — |
| 0 | LOW | SAFE | 0 | `llamafactory` | — |
| 0 | LOW | SAFE | 0 | `llamaindex` | — |
| 0 | LOW | SAFE | 0 | `llm-app-patterns` | — |
| 0 | LOW | SAFE | 0 | `llm-application-dev-ai-assistant` | — |
| 0 | LOW | SAFE | 0 | `llm-application-dev-langchain-agent` | — |
| 0 | LOW | SAFE | 0 | `llm-caching` | — |
| 0 | LOW | SAFE | 0 | `llm-cost-optimization` | — |
| 0 | LOW | SAFE | 0 | `llm-cost-optimizer` | — |
| 0 | LOW | SAFE | 0 | `llm-evaluation` | — |
| 0 | LOW | SAFE | 0 | `llm-fine-tuning` | — |
| 0 | LOW | SAFE | 0 | `llm-inference-scaling` | — |
| 0 | LOW | SAFE | 0 | `llm-ops` | — |
| 0 | LOW | SAFE | 0 | `llm-prompt-optimizer` | — |
| 0 | LOW | SAFE | 0 | `llm-structured-output` | — |
| 0 | LOW | SAFE | 0 | `llm-trading-agent-security` | — |
| 0 | LOW | CAUTION | 0 | `llmops-platform-engineering` | — |
| 0 | LOW | SAFE | 0 | `local-business-demo-pitch` | — |
| 0 | LOW | SAFE | 0 | `local-legal-seo-audit` | — |
| 0 | LOW | SAFE | 0 | `local-llm-expert` | — |
| 0 | LOW | SAFE | 0 | `local-seo-manager` | — |
| 0 | LOW | SAFE | 0 | `local-video-multilang-dub-sync` | — |
| 0 | LOW | SAFE | 0 | `locust` | — |
| 0 | LOW | SAFE | 0 | `log-analyzer` | — |
| 0 | LOW | SAFE | 0 | `logbrew-debug-production` | — |
| 0 | LOW | SAFE | 0 | `logic-diff` | — |
| 0 | LOW | SAFE | 0 | `logic-explain` | — |
| 0 | LOW | SAFE | 0 | `logic-locate` | — |
| 0 | LOW | SAFE | 0 | `lognorm` | — |
| 0 | LOW | SAFE | 0 | `logo-to-stickers` | — |
| 0 | LOW | SAFE | 0 | `logstash` | — |
| 0 | LOW | SAFE | 0 | `longbridge-content` | — |
| 0 | LOW | SAFE | 0 | `longbridge-fundamentals` | — |
| 0 | LOW | SAFE | 0 | `longbridge-market-data` | — |
| 0 | LOW | SAFE | 0 | `lookdev-auto` | — |
| 0 | LOW | SAFE | 0 | `loop-design-check` | — |
| 0 | LOW | SAFE | 0 | `loop-library` | — |
| 0 | LOW | SAFE | 0 | `loops` | — |
| 0 | LOW | SAFE | 0 | `loss-aversion-designer` | — |
| 0 | LOW | CAUTION | 0 | `lottie` | — |
| 0 | LOW | SAFE | 0 | `lovable` | — |
| 0 | LOW | SAFE | 0 | `luci` | — |
| 0 | LOW | CAUTION | 0 | `lucia-auth` | — |
| 0 | LOW | SAFE | 0 | `lume` | — |
| 0 | LOW | CAUTION | 0 | `m365-agents-ts` | — |
| 0 | LOW | SAFE | 0 | `m365-entra-attack` | — |
| 0 | LOW | SAFE | 0 | `machine-learning-ops-ml-pipeline` | — |
| 0 | LOW | SAFE | 0 | `macos-reverse` | — |
| 0 | LOW | SAFE | 0 | `macos-screen-recorder` | — |
| 0 | LOW | SAFE | 0 | `magic-animator` | — |
| 0 | LOW | SAFE | 0 | `magic-hour-image-to-video` | — |
| 0 | LOW | SAFE | 0 | `magic-ui` | — |
| 0 | LOW | SAFE | 0 | `magic-ui-generator` | — |
| 0 | LOW | SAFE | 0 | `mailchimp-automation` | — |
| 0 | LOW | SAFE | 0 | `mailgun` | — |
| 0 | LOW | SAFE | 0 | `mailtrap-setting-up-sending-domain` | — |
| 0 | LOW | SAFE | 0 | `mailtrap-testing-with-sandbox` | — |
| 0 | LOW | SAFE | 0 | `make-automation` | — |
| 0 | LOW | SAFE | 0 | `make-interfaces-feel-better` | — |
| 0 | LOW | SAFE | 0 | `makepad-2-0-animation` | — |
| 0 | LOW | SAFE | 0 | `makepad-2-0-dsl` | — |
| 0 | LOW | SAFE | 0 | `makepad-2-0-widgets` | — |
| 0 | LOW | SAFE | 0 | `makepad-animation` | — |
| 0 | LOW | SAFE | 0 | `makepad-basics` | — |
| 0 | LOW | SAFE | 0 | `makepad-dsl` | — |
| 0 | LOW | SAFE | 0 | `makepad-event-action` | — |
| 0 | LOW | SAFE | 0 | `makepad-font` | — |
| 0 | LOW | SAFE | 0 | `makepad-layout` | — |
| 0 | LOW | SAFE | 0 | `makepad-reference` | — |
| 0 | LOW | SAFE | 0 | `makepad-shaders` | — |
| 0 | LOW | SAFE | 0 | `makepad-skills` | — |
| 0 | LOW | SAFE | 0 | `makepad-widgets` | — |
| 0 | LOW | SAFE | 0 | `malware-analyst` | — |
| 0 | LOW | SAFE | 0 | `manim` | — |
| 0 | LOW | SAFE | 0 | `manim-video` | — |
| 0 | LOW | SAFE | 0 | `mapshroom` | — |
| 0 | LOW | SAFE | 0 | `marches-du-maroc` | — |
| 0 | LOW | SAFE | 0 | `mare-liberum` | — |
| 0 | LOW | SAFE | 0 | `markdown-rendering` | — |
| 0 | LOW | SAFE | 0 | `market-evaluation` | — |
| 0 | LOW | SAFE | 0 | `market-product` | — |
| 0 | LOW | SAFE | 0 | `market-scan` | — |
| 0 | LOW | SAFE | 0 | `market-segments` | — |
| 0 | LOW | SAFE | 0 | `market-sizing` | — |
| 0 | LOW | SAFE | 0 | `market-sizing-analysis` | — |
| 0 | LOW | SAFE | 0 | `market-validator` | — |
| 0 | LOW | SAFE | 0 | `marketing-campaign` | — |
| 0 | LOW | SAFE | 0 | `marketing-ideas` | — |
| 0 | LOW | SAFE | 0 | `marketing-mindset` | — |
| 0 | LOW | SAFE | 0 | `marketing-psychology` | — |
| 0 | LOW | SAFE | 0 | `marketing-skills` | — |
| 0 | LOW | SAFE | 0 | `marketing-strategy-pmm` | — |
| 0 | LOW | SAFE | 0 | `marketplace-rbac-audit` | — |
| 0 | LOW | SAFE | 0 | `markstream-angular` | — |
| 0 | LOW | SAFE | 0 | `markstream-custom-components` | — |
| 0 | LOW | SAFE | 0 | `markstream-install` | — |
| 0 | LOW | SAFE | 0 | `markstream-migration` | — |
| 0 | LOW | SAFE | 0 | `markstream-nuxt` | — |
| 0 | LOW | SAFE | 0 | `markstream-react` | — |
| 0 | LOW | SAFE | 0 | `markstream-svelte` | — |
| 0 | LOW | SAFE | 0 | `markstream-vue` | — |
| 0 | LOW | SAFE | 0 | `markstream-vue2` | — |
| 0 | LOW | SAFE | 0 | `markstream-vue2-cli` | — |
| 0 | LOW | SAFE | 0 | `markstream-vue2-vite` | — |
| 0 | LOW | SAFE | 0 | `marlin-bed-leveling` | — |
| 0 | LOW | SAFE | 0 | `marp-slide` | — |
| 0 | LOW | CAUTION | 0 | `master-agreement-generator` | — |
| 0 | LOW | SAFE | 0 | `master-pitcher` | — |
| 0 | LOW | SAFE | 0 | `matlab` | — |
| 0 | LOW | SAFE | 0 | `matplotlib` | — |
| 0 | LOW | SAFE | 0 | `maturity` | — |
| 0 | LOW | SAFE | 0 | `mcp-ledger-blitz` | — |
| 0 | LOW | SAFE | 0 | `mcp-server-patterns` | — |
| 0 | LOW | SAFE | 0 | `mcp-tool-developer` | — |
| 0 | LOW | SAFE | 0 | `md2video-audio` | — |
| 0 | LOW | SAFE | 0 | `mdpr-skill` | — |
| 0 | LOW | SAFE | 0 | `mdr-745-specialist` | — |
| 0 | LOW | SAFE | 0 | `mechanistic-interpretability-pyvene` | — |
| 0 | LOW | SAFE | 0 | `mechanistic-interpretability-saelens` | — |
| 0 | LOW | SAFE | 0 | `medchem` | — |
| 0 | LOW | SAFE | 0 | `media-buying` | — |
| 0 | LOW | SAFE | 0 | `meeting-analyzer` | — |
| 0 | LOW | SAFE | 0 | `meeting-insights-analyzer` | — |
| 0 | LOW | SAFE | 0 | `meeting-notes` | — |
| 0 | LOW | SAFE | 0 | `mem0` | — |
| 0 | LOW | SAFE | 0 | `meme-coin-audit` | — |
| 0 | LOW | SAFE | 0 | `memory-handoff` | — |
| 0 | LOW | SAFE | 0 | `memory-safety-patterns` | — |
| 0 | LOW | SAFE | 0 | `memory-search` | — |
| 0 | LOW | SAFE | 0 | `memory-status` | — |
| 0 | LOW | SAFE | 0 | `memory-systems` | — |
| 0 | LOW | CAUTION | 0 | `mental-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `mentorship-program` | — |
| 0 | LOW | SAFE | 0 | `mermaid` | — |
| 0 | LOW | SAFE | 0 | `mermaid-diagram-specialist` | — |
| 0 | LOW | SAFE | 0 | `mermaid-expert` | — |
| 0 | LOW | SAFE | 0 | `mesh-memory` | — |
| 0 | LOW | SAFE | 0 | `message-link-rendering` | — |
| 0 | LOW | SAFE | 0 | `messages-ops` | — |
| 0 | LOW | SAFE | 0 | `meta-research` | — |
| 0 | LOW | SAFE | 0 | `metabolomics-workbench-database` | — |
| 0 | LOW | SAFE | 0 | `meteora-dlmm-pool-screening` | — |
| 0 | LOW | SAFE | 0 | `metrics` | — |
| 0 | LOW | SAFE | 0 | `metrics-dashboard` | — |
| 0 | LOW | SAFE | 0 | `micro-saas-launcher` | — |
| 0 | LOW | SAFE | 0 | `microservices-patterns` | — |
| 0 | LOW | SAFE | 0 | `microsoft-foundry/models/deploy-model/capacity` | — |
| 0 | LOW | SAFE | 0 | `microsoft-foundry/models/deploy-model/preset` | — |
| 0 | LOW | CAUTION | 0 | `microsoft-teams` | — |
| 0 | LOW | SAFE | 0 | `mid-engagement-ir-detection` | — |
| 0 | LOW | SAFE | 0 | `migrate-to-shoehorn` | — |
| 0 | LOW | SAFE | 0 | `minecraft-bukkit-pro` | — |
| 0 | LOW | SAFE | 0 | `mineru` | — |
| 0 | LOW | SAFE | 0 | `minimalist` | — |
| 0 | LOW | SAFE | 0 | `minimalist-review` | — |
| 0 | LOW | SAFE | 0 | `minimalist-ui` | — |
| 0 | LOW | SAFE | 0 | `miro-automation` | — |
| 0 | LOW | SAFE | 0 | `mirrord` | — |
| 0 | LOW | SAFE | 0 | `mise-configurator` | — |
| 0 | LOW | SAFE | 0 | `mistral-api` | — |
| 0 | LOW | SAFE | 0 | `mixpanel` | — |
| 0 | LOW | SAFE | 0 | `mixpanel-automation` | — |
| 0 | LOW | SAFE | 0 | `ml-adoption-playbook` | — |
| 0 | LOW | SAFE | 0 | `ml-engineer` | — |
| 0 | LOW | SAFE | 0 | `ml-pipeline-workflow` | — |
| 0 | LOW | SAFE | 0 | `mle-workflow` | — |
| 0 | LOW | SAFE | 0 | `mlops-engineer` | — |
| 0 | LOW | SAFE | 0 | `mlops-tensorboard` | — |
| 0 | LOW | SAFE | 0 | `mlops-weights-and-biases` | — |
| 0 | LOW | SAFE | 0 | `moatmri` | — |
| 0 | LOW | SAFE | 0 | `mobile-developer` | — |
| 0 | LOW | CAUTION | 0 | `mobile-native` | — |
| 0 | LOW | SAFE | 0 | `mobile-security-coder` | — |
| 0 | LOW | CAUTION | 0 | `mobx` | — |
| 0 | LOW | SAFE | 0 | `mock-hunter` | — |
| 0 | LOW | SAFE | 0 | `mocktrap` | — |
| 0 | LOW | SAFE | 0 | `model-architecture-litgpt` | — |
| 0 | LOW | SAFE | 0 | `model-architecture-nanogpt` | — |
| 0 | LOW | SAFE | 0 | `model-handoff` | — |
| 0 | LOW | SAFE | 0 | `model-registry-governance` | — |
| 0 | LOW | SAFE | 0 | `model-supply-chain-security` | — |
| 0 | LOW | SAFE | 0 | `modellix` | — |
| 0 | LOW | SAFE | 0 | `modern-java-guidance` | — |
| 0 | LOW | SAFE | 0 | `modular-design-principles` | — |
| 0 | LOW | SAFE | 0 | `module-governance` | — |
| 0 | LOW | SAFE | 0 | `module-regression` | — |
| 0 | LOW | SAFE | 0 | `mojo` | — |
| 0 | LOW | SAFE | 0 | `molecular-dynamics` | — |
| 0 | LOW | SAFE | 0 | `molfeat` | — |
| 0 | LOW | CAUTION | 0 | `monaco-editor` | — |
| 0 | LOW | SAFE | 0 | `monday-automation` | — |
| 0 | LOW | SAFE | 0 | `monetization` | — |
| 0 | LOW | SAFE | 0 | `monetization-strategy` | — |
| 0 | LOW | SAFE | 0 | `monetize` | — |
| 0 | LOW | CAUTION | 0 | `mongoose` | — |
| 0 | LOW | SAFE | 0 | `monopoly` | — |
| 0 | LOW | SAFE | 0 | `monopoly/patterns` | — |
| 0 | LOW | SAFE | 0 | `monopoly/scale-benchmarks` | — |
| 0 | LOW | SAFE | 0 | `monopoly/security-checklist` | — |
| 0 | LOW | SAFE | 0 | `monopoly/tech-matrix` | — |
| 0 | LOW | SAFE | 0 | `monorepo-architect` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-analyze-root-cause` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-asset-health` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-context-detection` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-monitor-creation` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-performance-diagnosis` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-remediation` | — |
| 0 | LOW | SAFE | 0 | `monte-carlo-storage-cost-analysis` | — |
| 0 | LOW | SAFE | 0 | `month-end-close` | — |
| 0 | LOW | SAFE | 0 | `motion` | — |
| 0 | LOW | CAUTION | 0 | `motion-advanced` | — |
| 0 | LOW | SAFE | 0 | `motion-animation` | — |
| 0 | LOW | SAFE | 0 | `motion-art-direction` | — |
| 0 | LOW | SAFE | 0 | `motion-assets` | — |
| 0 | LOW | SAFE | 0 | `motion-canvas` | — |
| 0 | LOW | SAFE | 0 | `motion-foundations` | — |
| 0 | LOW | SAFE | 0 | `motion-patterns` | — |
| 0 | LOW | SAFE | 0 | `motion-pricing` | — |
| 0 | LOW | SAFE | 0 | `move-code-quality` | — |
| 0 | LOW | SAFE | 0 | `moviepy` | — |
| 0 | LOW | SAFE | 0 | `msgpack` | — |
| 0 | LOW | SAFE | 0 | `mt5-backtest-ecn-auditor` | — |
| 0 | LOW | SAFE | 0 | `mui` | — |
| 0 | LOW | SAFE | 0 | `multi-advisor` | — |
| 0 | LOW | SAFE | 0 | `multi-agent-architect` | — |
| 0 | LOW | SAFE | 0 | `multi-agent-patterns` | — |
| 0 | LOW | SAFE | 0 | `multi-agent-task-orchestrator` | — |
| 0 | LOW | SAFE | 0 | `multi-cloud-architecture` | — |
| 0 | LOW | SAFE | 0 | `multi-platform-apps-multi-platform` | — |
| 0 | LOW | SAFE | 0 | `multi-tenant-llm-hosting` | — |
| 0 | LOW | SAFE | 0 | `multimodal-blip-2` | — |
| 0 | LOW | SAFE | 0 | `multimodal-llava` | — |
| 0 | LOW | SAFE | 0 | `music-for-robots` | — |
| 0 | LOW | SAFE | 0 | `mvp` | — |
| 0 | LOW | SAFE | 0 | `mybatis-patterns` | — |
| 0 | LOW | SAFE | 0 | `mysql-patterns` | — |
| 0 | LOW | SAFE | 0 | `n8n-code-python` | — |
| 0 | LOW | CAUTION | 0 | `n8n-code-tool` | — |
| 0 | LOW | SAFE | 0 | `n8n-multi-instance` | — |
| 0 | LOW | SAFE | 0 | `nameio-ai-visibility` | — |
| 0 | LOW | CAUTION | 0 | `nango` | — |
| 0 | LOW | SAFE | 0 | `nano-settlement-verify` | — |
| 0 | LOW | SAFE | 0 | `nanobanana-ppt-skills` | — |
| 0 | LOW | SAFE | 0 | `nanoclaw-repl` | — |
| 0 | LOW | SAFE | 0 | `nasiko-control-plane` | — |
| 0 | LOW | SAFE | 0 | `ncr-writeup` | — |
| 0 | LOW | SAFE | 0 | `nda-generator` | — |
| 0 | LOW | SAFE | 0 | `nemoclaw` | — |
| 0 | LOW | SAFE | 0 | `neo4j` | — |
| 0 | LOW | SAFE | 0 | `neon-ai-gateway` | — |
| 0 | LOW | SAFE | 0 | `neon-postgres-egress-optimizer` | — |
| 0 | LOW | SAFE | 0 | `nerdzao-elite` | — |
| 0 | LOW | SAFE | 0 | `nerdzao-elite-gemini-high` | — |
| 0 | LOW | SAFE | 0 | `nestjs-patterns` | — |
| 0 | LOW | SAFE | 0 | `netapi` | — |
| 0 | LOW | SAFE | 0 | `netmiko-ssh-automation` | — |
| 0 | LOW | SAFE | 0 | `network-bgp-diagnostics` | — |
| 0 | LOW | SAFE | 0 | `network-config-validation` | — |
| 0 | LOW | SAFE | 0 | `network-engineer` | — |
| 0 | LOW | SAFE | 0 | `network-interface-health` | — |
| 0 | LOW | SAFE | 0 | `neverapply` | — |
| 0 | LOW | SAFE | 0 | `new` | — |
| 0 | LOW | SAFE | 0 | `new-rails-project` | — |
| 0 | LOW | SAFE | 0 | `newman-cicd-integration` | — |
| 0 | LOW | SAFE | 0 | `nexrad-mosaic-access` | — |
| 0 | LOW | SAFE | 0 | `nexrad-mosaic-construction` | — |
| 0 | LOW | SAFE | 0 | `nexrad-product-access` | — |
| 0 | LOW | SAFE | 0 | `nexrad-radar-visualization` | — |
| 0 | LOW | SAFE | 0 | `next-intl` | — |
| 0 | LOW | SAFE | 0 | `next-safe-action` | — |
| 0 | LOW | SAFE | 0 | `nextjs-best-practices` | — |
| 0 | LOW | CAUTION | 0 | `nextjs-seo-indexing` | — |
| 0 | LOW | SAFE | 0 | `nextjs-supabase-auth` | — |
| 0 | LOW | SAFE | 0 | `nextjs-turbopack` | — |
| 0 | LOW | SAFE | 0 | `nextra` | — |
| 0 | LOW | SAFE | 0 | `nft-standards` | — |
| 0 | LOW | SAFE | 0 | `nika` | — |
| 0 | LOW | SAFE | 0 | `no-free-work` | — |
| 0 | LOW | SAFE | 0 | `no-obvious-questions` | — |
| 0 | LOW | SAFE | 0 | `noaa-radar-satellite-fetching` | — |
| 0 | LOW | SAFE | 0 | `nodejs-best-practices` | — |
| 0 | LOW | SAFE | 0 | `nodejs-keccak256` | — |
| 0 | LOW | SAFE | 0 | `north-star` | — |
| 0 | LOW | SAFE | 0 | `north-star-metric` | — |
| 0 | LOW | SAFE | 0 | `nosql-expert` | — |
| 0 | LOW | SAFE | 0 | `not-human-search-mcp` | — |
| 0 | LOW | SAFE | 0 | `not-your-babysitter` | — |
| 0 | LOW | SAFE | 0 | `notion-automation` | — |
| 0 | LOW | SAFE | 0 | `notion-meeting-intelligence` | — |
| 0 | LOW | SAFE | 0 | `notion-research-documentation` | — |
| 0 | LOW | SAFE | 0 | `notion-spec-to-implementation` | — |
| 0 | LOW | SAFE | 0 | `notion-template-business` | — |
| 0 | LOW | SAFE | 0 | `nowait` | — |
| 0 | LOW | CAUTION | 0 | `nuxt4-patterns` | — |
| 0 | LOW | SAFE | 0 | `nx-run-tasks` | — |
| 0 | LOW | SAFE | 0 | `objection-preemptor` | — |
| 0 | LOW | SAFE | 0 | `obra-superpowers` | — |
| 0 | LOW | CAUTION | 0 | `observability-and-instrumentation` | — |
| 0 | LOW | SAFE | 0 | `observability-engineer` | — |
| 0 | LOW | SAFE | 0 | `observability-monitoring-monitor-setup` | — |
| 0 | LOW | SAFE | 0 | `observability-monitoring-slo-implement` | — |
| 0 | LOW | SAFE | 0 | `obsidian-cli` | — |
| 0 | LOW | CAUTION | 0 | `obsidian-clipper-template-creator` | — |
| 0 | LOW | SAFE | 0 | `obsidian-markdown` | — |
| 0 | LOW | SAFE | 0 | `occupational-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `odoo-accounting-setup` | — |
| 0 | LOW | SAFE | 0 | `odoo-automated-tests` | — |
| 0 | LOW | SAFE | 0 | `odoo-ecommerce-configurator` | — |
| 0 | LOW | SAFE | 0 | `odoo-edi-connector` | — |
| 0 | LOW | SAFE | 0 | `odoo-hr-payroll-setup` | — |
| 0 | LOW | SAFE | 0 | `odoo-inventory-optimizer` | — |
| 0 | LOW | SAFE | 0 | `odoo-l10n-compliance` | — |
| 0 | LOW | SAFE | 0 | `odoo-manufacturing-advisor` | — |
| 0 | LOW | SAFE | 0 | `odoo-migration-helper` | — |
| 0 | LOW | SAFE | 0 | `odoo-module-developer` | — |
| 0 | LOW | SAFE | 0 | `odoo-orm-expert` | — |
| 0 | LOW | SAFE | 0 | `odoo-project-timesheet` | — |
| 0 | LOW | SAFE | 0 | `odoo-purchase-workflow` | — |
| 0 | LOW | SAFE | 0 | `odoo-qweb-templates` | — |
| 0 | LOW | SAFE | 0 | `odoo-sales-crm-expert` | — |
| 0 | LOW | SAFE | 0 | `odoo-security-rules` | — |
| 0 | LOW | SAFE | 0 | `odoo-woocommerce-bridge` | — |
| 0 | LOW | SAFE | 0 | `odoo-xml-views-builder` | — |
| 0 | LOW | SAFE | 0 | `offer-comparison-analyzer` | — |
| 0 | LOW | SAFE | 0 | `offer-letter` | — |
| 0 | LOW | CAUTION | 0 | `offers` | — |
| 0 | LOW | SAFE | 0 | `office-productivity` | — |
| 0 | LOW | SAFE | 0 | `og-social-card-audit` | — |
| 0 | LOW | SAFE | 0 | `okr-planning` | — |
| 0 | LOW | SAFE | 0 | `ola-animation` | — |
| 0 | LOW | CAUTION | 0 | `on-call-handoff-patterns` | — |
| 0 | LOW | SAFE | 0 | `onboarding` | — |
| 0 | LOW | SAFE | 0 | `onboarding-cro` | — |
| 0 | LOW | SAFE | 0 | `onboarding-psychologist` | — |
| 0 | LOW | SAFE | 0 | `one-drive-automation` | — |
| 0 | LOW | CAUTION | 0 | `onenote` | — |
| 0 | LOW | SAFE | 0 | `online-community-research` | — |
| 0 | LOW | SAFE | 0 | `onnx` | — |
| 0 | LOW | SAFE | 0 | `ontoly-software-graph` | — |
| 0 | LOW | SAFE | 0 | `open-source-marketing` | — |
| 0 | LOW | SAFE | 0 | `openai-agents` | — |
| 0 | LOW | SAFE | 0 | `openai-sdk` | — |
| 0 | LOW | SAFE | 0 | `openapi-to-typescript` | — |
| 0 | LOW | SAFE | 0 | `openbb` | — |
| 0 | LOW | SAFE | 0 | `openclaw-deployment-hardening` | — |
| 0 | LOW | SAFE | 0 | `openclaw-github-repo-commander` | — |
| 0 | LOW | SAFE | 0 | `openclaw-persona-forge` | — |
| 0 | LOW | SAFE | 0 | `opencv` | — |
| 0 | LOW | SAFE | 0 | `openpiv` | — |
| 0 | LOW | SAFE | 0 | `openrouter` | — |
| 0 | LOW | SAFE | 0 | `openshift` | — |
| 0 | LOW | SAFE | 0 | `opentelemetry` | — |
| 0 | LOW | SAFE | 0 | `opentrons-integration` | — |
| 0 | LOW | SAFE | 0 | `opentype-js` | — |
| 0 | LOW | SAFE | 0 | `operator-approval-loop` | — |
| 0 | LOW | SAFE | 0 | `opportunity-solution-tree` | — |
| 0 | LOW | SAFE | 0 | `optim-agent` | — |
| 0 | LOW | SAFE | 0 | `optimization-awq` | — |
| 0 | LOW | SAFE | 0 | `optimization-bitsandbytes` | — |
| 0 | LOW | SAFE | 0 | `optimization-flash-attention` | — |
| 0 | LOW | SAFE | 0 | `optimization-hqq` | — |
| 0 | LOW | SAFE | 0 | `optimize-react` | — |
| 0 | LOW | SAFE | 0 | `options-flow-analyzer` | — |
| 0 | LOW | SAFE | 0 | `oral-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `orca` | — |
| 0 | LOW | SAFE | 0 | `orch-add-feature` | — |
| 0 | LOW | SAFE | 0 | `orch-build-mvp` | — |
| 0 | LOW | SAFE | 0 | `orch-change-feature` | — |
| 0 | LOW | SAFE | 0 | `orch-fix-defect` | — |
| 0 | LOW | SAFE | 0 | `orch-pipeline` | — |
| 0 | LOW | SAFE | 0 | `orch-refine-code` | — |
| 0 | LOW | SAFE | 0 | `orchestrate` | — |
| 0 | LOW | SAFE | 0 | `orchestrate-batch-refactor` | — |
| 0 | LOW | SAFE | 0 | `org-health-diagnostic` | — |
| 0 | LOW | SAFE | 0 | `osint-recon-opsec` | — |
| 0 | LOW | SAFE | 0 | `osterwalder-canvas-architect` | — |
| 0 | LOW | SAFE | 0 | `ot-ics` | — |
| 0 | LOW | SAFE | 0 | `otc-fund-holding-period-check` | — |
| 0 | LOW | SAFE | 0 | `otel-js` | — |
| 0 | LOW | SAFE | 0 | `otif-analysis` | — |
| 0 | LOW | SAFE | 0 | `outcome-roadmap` | — |
| 0 | LOW | SAFE | 0 | `outlier-research` | — |
| 0 | LOW | SAFE | 0 | `outlines` | — |
| 0 | LOW | SAFE | 0 | `outlook-automation` | — |
| 0 | LOW | SAFE | 0 | `outlook-calendar-automation` | — |
| 0 | LOW | CAUTION | 0 | `outlook-email` | — |
| 0 | LOW | SAFE | 0 | `page-cro` | — |
| 0 | LOW | SAFE | 0 | `pageindex` | — |
| 0 | LOW | SAFE | 0 | `pagerduty-automation` | — |
| 0 | LOW | SAFE | 0 | `paid-ads` | — |
| 0 | LOW | SAFE | 0 | `paid-creative-ai` | — |
| 0 | LOW | CAUTION | 0 | `pakistan-payments-stack` | — |
| 0 | LOW | SAFE | 0 | `pandas` | — |
| 0 | LOW | SAFE | 0 | `pandas-ai` | — |
| 0 | LOW | SAFE | 0 | `pandera` | — |
| 0 | LOW | SAFE | 0 | `paperzilla` | — |
| 0 | LOW | SAFE | 0 | `parallel-agents` | — |
| 0 | LOW | SAFE | 0 | `parallel-execution-optimizer` | — |
| 0 | LOW | SAFE | 0 | `parallel-search-mcp` | — |
| 0 | LOW | SAFE | 0 | `parallel-workstream-delegation` | — |
| 0 | LOW | SAFE | 0 | `parasite-and-pr` | — |
| 0 | LOW | SAFE | 0 | `parlayapi-archive-coverage` | — |
| 0 | LOW | SAFE | 0 | `parrotrank` | — |
| 0 | LOW | SAFE | 0 | `partner-affiliate` | — |
| 0 | LOW | SAFE | 0 | `partnerships-architect` | — |
| 0 | LOW | SAFE | 0 | `party-planning` | — |
| 0 | LOW | SAFE | 0 | `passkey-webauthn-implementation` | — |
| 0 | LOW | SAFE | 0 | `payment-integration` | — |
| 0 | LOW | SAFE | 0 | `pb-api-rules` | — |
| 0 | LOW | SAFE | 0 | `pb-collections` | — |
| 0 | LOW | SAFE | 0 | `pb-migrations` | — |
| 0 | LOW | SAFE | 0 | `pb-sdk` | — |
| 0 | LOW | SAFE | 0 | `pci-compliance` | — |
| 0 | LOW | SAFE | 0 | `pci-dss-compliance` | — |
| 0 | LOW | SAFE | 0 | `pdf-analyzer` | — |
| 0 | LOW | SAFE | 0 | `pdf-conversion-router` | — |
| 0 | LOW | SAFE | 0 | `pdf-fill-studio` | — |
| 0 | LOW | SAFE | 0 | `pdf-merge-split` | — |
| 0 | LOW | SAFE | 0 | `pdf-redaction-audit` | — |
| 0 | LOW | SAFE | 0 | `pdfkit` | — |
| 0 | LOW | SAFE | 0 | `peft-fine-tuning` | — |
| 0 | LOW | SAFE | 0 | `pennylane` | — |
| 0 | LOW | SAFE | 0 | `people-data` | — |
| 0 | LOW | SAFE | 0 | `people-directory` | — |
| 0 | LOW | SAFE | 0 | `perf-lighthouse` | — |
| 0 | LOW | SAFE | 0 | `perfect-docs` | — |
| 0 | LOW | SAFE | 0 | `performance-audit-static` | — |
| 0 | LOW | SAFE | 0 | `performance-optimizer` | — |
| 0 | LOW | SAFE | 0 | `perl-testing` | — |
| 0 | LOW | SAFE | 0 | `permission-manager` | — |
| 0 | LOW | SAFE | 0 | `perp-dex-costs` | — |
| 0 | LOW | SAFE | 0 | `perplexity` | — |
| 0 | LOW | SAFE | 0 | `pestle-analysis` | — |
| 0 | LOW | SAFE | 0 | `pg-incident` | — |
| 0 | LOW | SAFE | 0 | `phase-gated-debugging` | — |
| 0 | LOW | CAUTION | 0 | `photopea-embedded-editor` | — |
| 0 | LOW | SAFE | 0 | `php-pro` | — |
| 0 | LOW | SAFE | 0 | `pi-custom-model` | — |
| 0 | LOW | SAFE | 0 | `pi-delegate` | — |
| 0 | LOW | SAFE | 0 | `pick-ui-library` | — |
| 0 | LOW | SAFE | 0 | `piloterr-mcp` | — |
| 0 | LOW | SAFE | 0 | `pinecone` | — |
| 0 | LOW | SAFE | 0 | `pinia` | — |
| 0 | LOW | SAFE | 0 | `pinnfeed-pinnacle-odds` | — |
| 0 | LOW | CAUTION | 0 | `pino` | — |
| 0 | LOW | SAFE | 0 | `pipedrive-automation` | — |
| 0 | LOW | SAFE | 0 | `pitch-psychologist` | — |
| 0 | LOW | SAFE | 0 | `pitstop-queue-review` | — |
| 0 | LOW | SAFE | 0 | `pixeltable` | — |
| 0 | LOW | SAFE | 0 | `pixijs` | — |
| 0 | LOW | SAFE | 0 | `plan-launch` | — |
| 0 | LOW | SAFE | 0 | `plan-ledger-tasks-yylo` | — |
| 0 | LOW | SAFE | 0 | `plan-okrs` | — |
| 0 | LOW | SAFE | 0 | `plan-orchestrate` | — |
| 0 | LOW | SAFE | 0 | `plan-session` | — |
| 0 | LOW | CAUTION | 0 | `plankton-code-quality` | — |
| 0 | LOW | SAFE | 0 | `planning` | — |
| 0 | LOW | SAFE | 0 | `plc-program-design` | — |
| 0 | LOW | SAFE | 0 | `plotly` | — |
| 0 | LOW | SAFE | 0 | `plugin-validator` | — |
| 0 | LOW | SAFE | 0 | `pm-competitor-analysis` | — |
| 0 | LOW | SAFE | 0 | `pm-marketing-ideas` | — |
| 0 | LOW | SAFE | 0 | `pm-pricing` | — |
| 0 | LOW | SAFE | 0 | `pm-pricing-strategy` | — |
| 0 | LOW | SAFE | 0 | `pm-skills` | — |
| 0 | LOW | SAFE | 0 | `pocketbase` | — |
| 0 | LOW | SAFE | 0 | `podcast-generation` | — |
| 0 | LOW | SAFE | 0 | `podcast-local-notes` | — |
| 0 | LOW | SAFE | 0 | `podcast-splitscreen-916-reframe` | — |
| 0 | LOW | CAUTION | 0 | `poetry` | — |
| 0 | LOW | SAFE | 0 | `poka-yoke` | — |
| 0 | LOW | SAFE | 0 | `polars` | — |
| 0 | LOW | SAFE | 0 | `polars-bio` | — |
| 0 | LOW | SAFE | 0 | `ponder` | — |
| 0 | LOW | SAFE | 0 | `popup-cro` | — |
| 0 | LOW | SAFE | 0 | `popups` | — |
| 0 | LOW | SAFE | 0 | `porters-five-forces` | — |
| 0 | LOW | SAFE | 0 | `portfolio-case-study-writer` | — |
| 0 | LOW | SAFE | 0 | `positioning-icp` | — |
| 0 | LOW | SAFE | 0 | `positioning-ideas` | — |
| 0 | LOW | SAFE | 0 | `post-mortem` | — |
| 0 | LOW | SAFE | 0 | `post-training-torchforge` | — |
| 0 | LOW | SAFE | 0 | `post-training-trl-fine-tuning` | — |
| 0 | LOW | SAFE | 0 | `postcapy` | — |
| 0 | LOW | SAFE | 0 | `postel-writing` | — |
| 0 | LOW | SAFE | 0 | `postey-social-media-manager` | — |
| 0 | LOW | CAUTION | 0 | `postgres-js` | — |
| 0 | LOW | SAFE | 0 | `postgres-patterns` | — |
| 0 | LOW | SAFE | 0 | `postgresql-optimization` | — |
| 0 | LOW | SAFE | 0 | `posthog-automation` | — |
| 0 | LOW | SAFE | 0 | `postman-collection-generator` | — |
| 0 | LOW | SAFE | 0 | `postman-openapi-converter` | — |
| 0 | LOW | SAFE | 0 | `postmark` | — |
| 0 | LOW | SAFE | 0 | `postmark-automation` | — |
| 0 | LOW | SAFE | 0 | `postmortem` | — |
| 0 | LOW | SAFE | 0 | `postmortem-writing` | — |
| 0 | LOW | SAFE | 0 | `powerpoint` | — |
| 0 | LOW | CAUTION | 0 | `powershell-windows` | — |
| 0 | LOW | SAFE | 0 | `powertools-lambda` | — |
| 0 | LOW | SAFE | 0 | `ppl-personal-crm` | — |
| 0 | LOW | SAFE | 0 | `pqc-radar` | — |
| 0 | LOW | SAFE | 0 | `pr-merge-champion` | — |
| 0 | LOW | SAFE | 0 | `pr-writer` | — |
| 0 | LOW | SAFE | 0 | `prd-to-plan` | — |
| 0 | LOW | SAFE | 0 | `pre-mortem` | — |
| 0 | LOW | SAFE | 0 | `pre-ship-gate` | — |
| 0 | LOW | SAFE | 0 | `preact` | — |
| 0 | LOW | SAFE | 0 | `prediction-market-oracle-research` | — |
| 0 | LOW | SAFE | 0 | `prediction-market-risk-review` | — |
| 0 | LOW | SAFE | 0 | `premium-3d-website` | — |
| 0 | LOW | SAFE | 0 | `pressplot` | — |
| 0 | LOW | SAFE | 0 | `price-psychology-strategist` | — |
| 0 | LOW | SAFE | 0 | `pricing` | — |
| 0 | LOW | SAFE | 0 | `pricing-strategy` | — |
| 0 | LOW | SAFE | 0 | `prioritization-frameworks` | — |
| 0 | LOW | SAFE | 0 | `prioritize-assumptions` | — |
| 0 | LOW | SAFE | 0 | `prioritize-features` | — |
| 0 | LOW | SAFE | 0 | `privacy-policy` | — |
| 0 | LOW | SAFE | 0 | `probation-tracker` | — |
| 0 | LOW | SAFE | 0 | `product-capability` | — |
| 0 | LOW | SAFE | 0 | `product-design` | — |
| 0 | LOW | SAFE | 0 | `product-engineering-competitor-analysis` | — |
| 0 | LOW | SAFE | 0 | `product-engineering-propose` | — |
| 0 | LOW | SAFE | 0 | `product-engineering-retro` | — |
| 0 | LOW | SAFE | 0 | `product-engineering-start-here` | — |
| 0 | LOW | CAUTION | 0 | `product-inventor` | — |
| 0 | LOW | SAFE | 0 | `product-lens` | — |
| 0 | LOW | SAFE | 0 | `product-manager` | — |
| 0 | LOW | SAFE | 0 | `product-marketing` | — |
| 0 | LOW | SAFE | 0 | `product-name` | — |
| 0 | LOW | SAFE | 0 | `product-skills` | — |
| 0 | LOW | SAFE | 0 | `product-strategist` | — |
| 0 | LOW | SAFE | 0 | `product-strategy` | — |
| 0 | LOW | SAFE | 0 | `product-vision` | — |
| 0 | LOW | SAFE | 0 | `production-runtime-certification` | — |
| 0 | LOW | SAFE | 0 | `productivity-mental-models` | — |
| 0 | LOW | SAFE | 0 | `professional-communication` | — |
| 0 | LOW | SAFE | 0 | `programmatic-seo` | — |
| 0 | LOW | SAFE | 0 | `progressive-estimation` | — |
| 0 | LOW | CAUTION | 0 | `progressive-web-app` | — |
| 0 | LOW | SAFE | 0 | `project-based-performance` | — |
| 0 | LOW | SAFE | 0 | `project-development` | — |
| 0 | LOW | SAFE | 0 | `project-flow-ops` | — |
| 0 | LOW | SAFE | 0 | `project-memory-log` | — |
| 0 | LOW | SAFE | 0 | `project-skill-audit` | — |
| 0 | LOW | SAFE | 0 | `projection-patterns` | — |
| 0 | LOW | SAFE | 0 | `projects` | — |
| 0 | LOW | SAFE | 0 | `projects-work-management` | — |
| 0 | LOW | SAFE | 0 | `prometheus-configuration` | — |
| 0 | LOW | SAFE | 0 | `prometheus-grafana` | — |
| 0 | LOW | SAFE | 0 | `promote` | — |
| 0 | LOW | SAFE | 0 | `promotion-upgrade-requests` | — |
| 0 | LOW | CAUTION | 0 | `prompt-caching` | — |
| 0 | LOW | SAFE | 0 | `prompt-caching-strategy` | — |
| 0 | LOW | SAFE | 0 | `prompt-engineering` | — |
| 0 | LOW | SAFE | 0 | `prompt-engineering-guidance` | — |
| 0 | LOW | SAFE | 0 | `prompt-engineering-instructor` | — |
| 0 | LOW | SAFE | 0 | `prompt-governance` | — |
| 0 | LOW | SAFE | 0 | `prompt-library` | — |
| 0 | LOW | SAFE | 0 | `prompt-tester` | — |
| 0 | LOW | SAFE | 0 | `prompts-chat` | — |
| 0 | LOW | SAFE | 0 | `pronounce-word` | — |
| 0 | LOW | CAUTION | 0 | `proof-kb` | — |
| 0 | LOW | SAFE | 0 | `proofread` | — |
| 0 | LOW | SAFE | 0 | `proposal-writer` | — |
| 0 | LOW | SAFE | 0 | `protocol-reverse` | — |
| 0 | LOW | SAFE | 0 | `protocol-reverse-engineering` | — |
| 0 | LOW | SAFE | 0 | `prototype` | — |
| 0 | LOW | SAFE | 0 | `publora-social-posting` | — |
| 0 | LOW | SAFE | 0 | `pubmed-database` | — |
| 0 | LOW | CAUTION | 0 | `pulumi` | — |
| 0 | LOW | SAFE | 0 | `punchtape` | — |
| 0 | LOW | CAUTION | 0 | `puppeteer-skill` | — |
| 0 | LOW | SAFE | 0 | `push-skill-to-github` | — |
| 0 | LOW | SAFE | 0 | `pusher` | — |
| 0 | LOW | SAFE | 0 | `puzzle-activity-planner` | — |
| 0 | LOW | SAFE | 0 | `pw-review` | — |
| 0 | LOW | SAFE | 0 | `pydantic-ai` | — |
| 0 | LOW | SAFE | 0 | `pydantic-models-py` | — |
| 0 | LOW | SAFE | 0 | `pydeseq2` | — |
| 0 | LOW | SAFE | 0 | `pymc` | — |
| 0 | LOW | SAFE | 0 | `pymoo` | — |
| 0 | LOW | SAFE | 0 | `pyopenms` | — |
| 0 | LOW | SAFE | 0 | `pypict-skill` | — |
| 0 | LOW | SAFE | 0 | `pytest` | — |
| 0 | LOW | SAFE | 0 | `python-development` | — |
| 0 | LOW | SAFE | 0 | `python-development-python-scaffold` | — |
| 0 | LOW | SAFE | 0 | `python-fastapi-development` | — |
| 0 | LOW | SAFE | 0 | `python-patterns` | — |
| 0 | LOW | SAFE | 0 | `python-performance-optimization` | — |
| 0 | LOW | SAFE | 0 | `python-pro` | — |
| 0 | LOW | SAFE | 0 | `pytorch-lightning` | — |
| 0 | LOW | SAFE | 0 | `pytorch-patterns` | — |
| 0 | LOW | SAFE | 0 | `qiskit` | — |
| 0 | LOW | SAFE | 0 | `qoder-delegate` | — |
| 0 | LOW | SAFE | 0 | `quality-manager-qms-iso13485` | — |
| 0 | LOW | SAFE | 0 | `quant-analyst` | — |
| 0 | LOW | SAFE | 0 | `quant-backtest-guard` | — |
| 0 | LOW | SAFE | 0 | `quarkus-patterns` | — |
| 0 | LOW | SAFE | 0 | `quarkus-security` | — |
| 0 | LOW | CAUTION | 0 | `quarkus-tdd` | — |
| 0 | LOW | CAUTION | 0 | `qwik` | — |
| 0 | LOW | SAFE | 0 | `radar-satellite-analysis` | — |
| 0 | LOW | SAFE | 0 | `radio-sdr` | — |
| 0 | LOW | SAFE | 0 | `radix-ui` | — |
| 0 | LOW | SAFE | 0 | `raffle-winner-picker` | — |
| 0 | LOW | SAFE | 0 | `rag-chroma` | — |
| 0 | LOW | SAFE | 0 | `rag-faiss` | — |
| 0 | LOW | SAFE | 0 | `rag-implementation` | — |
| 0 | LOW | SAFE | 0 | `rag-infrastructure` | — |
| 0 | LOW | SAFE | 0 | `rag-milvus` | — |
| 0 | LOW | SAFE | 0 | `rag-observability-evals` | — |
| 0 | LOW | SAFE | 0 | `rag-pinecone` | — |
| 0 | LOW | SAFE | 0 | `rag-sentence-transformers` | — |
| 0 | LOW | SAFE | 0 | `ragas` | — |
| 0 | LOW | SAFE | 0 | `rails-patterns` | — |
| 0 | LOW | SAFE | 0 | `railway-docs` | — |
| 0 | LOW | SAFE | 0 | `ralphinho-rfc-pipeline` | — |
| 0 | LOW | SAFE | 0 | `rankinpublic-submit` | — |
| 0 | LOW | SAFE | 0 | `rayden-code` | — |
| 0 | LOW | SAFE | 0 | `rayden-use` | — |
| 0 | LOW | SAFE | 0 | `rds-pg14-audit` | — |
| 0 | LOW | SAFE | 0 | `rea-video` | — |
| 0 | LOW | SAFE | 0 | `react-aria` | — |
| 0 | LOW | SAFE | 0 | `react-component-performance` | — |
| 0 | LOW | CAUTION | 0 | `react-flow-architect` | — |
| 0 | LOW | SAFE | 0 | `react-flow-node-ts` | — |
| 0 | LOW | SAFE | 0 | `react-hook-form` | — |
| 0 | LOW | SAFE | 0 | `react-nextjs-development` | — |
| 0 | LOW | SAFE | 0 | `react-patterns` | — |
| 0 | LOW | SAFE | 0 | `react-performance` | — |
| 0 | LOW | CAUTION | 0 | `react-state-management` | — |
| 0 | LOW | SAFE | 0 | `read-all-adrs` | — |
| 0 | LOW | SAFE | 0 | `readanydoc-document-parsing` | — |
| 0 | LOW | SAFE | 0 | `realtime-analytics` | — |
| 0 | LOW | SAFE | 0 | `realtime-database` | — |
| 0 | LOW | SAFE | 0 | `receiving-code-review` | — |
| 0 | LOW | SAFE | 0 | `recognition-rewards` | — |
| 0 | LOW | SAFE | 0 | `recoil` | — |
| 0 | LOW | SAFE | 0 | `recommerce-buy` | — |
| 0 | LOW | SAFE | 0 | `recommerce-collect` | — |
| 0 | LOW | SAFE | 0 | `recommerce-inspect` | — |
| 0 | LOW | SAFE | 0 | `recommerce-keep` | — |
| 0 | LOW | SAFE | 0 | `recommerce-kits` | — |
| 0 | LOW | SAFE | 0 | `recommerce-second-look` | — |
| 0 | LOW | SAFE | 0 | `recruitment-pipeline` | — |
| 0 | LOW | SAFE | 0 | `recursive-context-pruning-token-budgeting` | — |
| 0 | LOW | SAFE | 0 | `red-green-proof` | — |
| 0 | LOW | SAFE | 0 | `red-team-prd` | — |
| 0 | LOW | SAFE | 0 | `reddit-automation` | — |
| 0 | LOW | SAFE | 0 | `reddit-insights` | — |
| 0 | LOW | SAFE | 0 | `reddit-serp` | — |
| 0 | LOW | SAFE | 0 | `redesign-existing-projects` | — |
| 0 | LOW | SAFE | 0 | `redis-om` | — |
| 0 | LOW | SAFE | 0 | `redock-mobile-workflow` | — |
| 0 | LOW | SAFE | 0 | `redteam-mindset` | — |
| 0 | LOW | CAUTION | 0 | `redteam-report-template` | — |
| 0 | LOW | SAFE | 0 | `reducing-entropy` | — |
| 0 | LOW | SAFE | 0 | `reelcue` | — |
| 0 | LOW | SAFE | 0 | `reference-builder` | — |
| 0 | LOW | SAFE | 0 | `reference-list-builder` | — |
| 0 | LOW | SAFE | 0 | `referral-program` | — |
| 0 | LOW | SAFE | 0 | `referrals` | — |
| 0 | LOW | SAFE | 0 | `regex-vs-llm-structured-text` | — |
| 0 | LOW | SAFE | 0 | `regional-marketplace-product-research` | — |
| 0 | LOW | SAFE | 0 | `rehabilitation-analyzer` | — |
| 0 | LOW | SAFE | 0 | `release-notes` | — |
| 0 | LOW | SAFE | 0 | `remember` | — |
| 0 | LOW | SAFE | 0 | `remote-work-tracker` | — |
| 0 | LOW | SAFE | 0 | `remotion-docs` | — |
| 0 | LOW | SAFE | 0 | `remotion-elements` | — |
| 0 | LOW | SAFE | 0 | `remotion-interactivity` | — |
| 0 | LOW | SAFE | 0 | `remotion-license` | — |
| 0 | LOW | SAFE | 0 | `remotion-maps` | — |
| 0 | LOW | SAFE | 0 | `remotion-markup` | — |
| 0 | LOW | SAFE | 0 | `remotion-multimedia` | — |
| 0 | LOW | SAFE | 0 | `remotion-saas` | — |
| 0 | LOW | SAFE | 0 | `remotion-studio` | — |
| 0 | LOW | SAFE | 0 | `remotion-upgrade` | — |
| 0 | LOW | SAFE | 0 | `render-automation` | — |
| 0 | LOW | SAFE | 0 | `renhua` | — |
| 0 | LOW | SAFE | 0 | `repo-foundation` | — |
| 0 | LOW | SAFE | 0 | `repo-launch-video` | — |
| 0 | LOW | SAFE | 0 | `repo-maintainer` | — |
| 0 | LOW | SAFE | 0 | `repo-scan` | — |
| 0 | LOW | SAFE | 0 | `report-generator` | — |
| 0 | LOW | SAFE | 0 | `reports-analytics` | — |
| 0 | LOW | SAFE | 0 | `repurpose-into-a-post` | — |
| 0 | LOW | SAFE | 0 | `research` | — |
| 0 | LOW | SAFE | 0 | `research-engineer` | — |
| 0 | LOW | SAFE | 0 | `research-ops` | — |
| 0 | LOW | SAFE | 0 | `research-ops-skills` | — |
| 0 | LOW | SAFE | 0 | `research-prompt` | — |
| 0 | LOW | SAFE | 0 | `research-users` | — |
| 0 | LOW | SAFE | 0 | `resolving-merge-conflicts` | — |
| 0 | LOW | CAUTION | 0 | `rest-api` | — |
| 0 | LOW | SAFE | 0 | `resumable-implementation-contracts` | — |
| 0 | LOW | SAFE | 0 | `resume-ats-optimizer` | — |
| 0 | LOW | SAFE | 0 | `resume-ats-review` | — |
| 0 | LOW | SAFE | 0 | `resume-bullet-writer` | — |
| 0 | LOW | SAFE | 0 | `resume-formatter` | — |
| 0 | LOW | SAFE | 0 | `resume-quantifier` | — |
| 0 | LOW | SAFE | 0 | `resume-tailor` | — |
| 0 | LOW | SAFE | 0 | `retro` | — |
| 0 | LOW | SAFE | 0 | `reverse-engineer` | — |
| 0 | LOW | SAFE | 0 | `reverse-engineering/dsl-vm-reverse` | — |
| 0 | LOW | SAFE | 0 | `review-and-simplify-changes` | — |
| 0 | LOW | SAFE | 0 | `review-multi-agent-orchestration` | — |
| 0 | LOW | SAFE | 0 | `review-resume` | — |
| 0 | LOW | SAFE | 0 | `review-swarm` | — |
| 0 | LOW | SAFE | 0 | `rexphone` | — |
| 0 | LOW | SAFE | 0 | `rfq-to-quote` | — |
| 0 | LOW | SAFE | 0 | `riffkit` | — |
| 0 | LOW | SAFE | 0 | `risk-manager` | — |
| 0 | LOW | SAFE | 0 | `risk-metrics-calculation` | — |
| 0 | LOW | SAFE | 0 | `rive` | — |
| 0 | LOW | SAFE | 0 | `robius-event-action` | — |
| 0 | LOW | SAFE | 0 | `robius-matrix-integration` | — |
| 0 | LOW | SAFE | 0 | `robius-state-management` | — |
| 0 | LOW | CAUTION | 0 | `robius-widget-patterns` | — |
| 0 | LOW | SAFE | 0 | `robot-framework-skill` | — |
| 0 | LOW | SAFE | 0 | `rocket` | — |
| 0 | LOW | SAFE | 0 | `romania-supplier-due-diligence` | — |
| 0 | LOW | SAFE | 0 | `root-cause-capa` | — |
| 0 | LOW | SAFE | 0 | `root-cause-pareto` | — |
| 0 | LOW | SAFE | 0 | `routerbase-model-gateway` | — |
| 0 | LOW | SAFE | 0 | `routines` | — |
| 0 | LOW | SAFE | 0 | `ruby-pro` | — |
| 0 | LOW | SAFE | 0 | `rules-distill` | — |
| 0 | LOW | SAFE | 0 | `run-deep-swe` | — |
| 0 | LOW | SAFE | 0 | `runapi-cli` | — |
| 0 | LOW | CAUTION | 0 | `runaway-guard` | — |
| 0 | LOW | SAFE | 0 | `runthere` | — |
| 0 | LOW | SAFE | 0 | `rust-patterns` | — |
| 0 | LOW | SAFE | 0 | `rust-pro` | — |
| 0 | LOW | SAFE | 0 | `rust-testing` | — |
| 0 | LOW | CAUTION | 0 | `s3-storage` | — |
| 0 | LOW | SAFE | 0 | `saas-architecture-advisor` | — |
| 0 | LOW | SAFE | 0 | `saas-billing-ui-edge-cases` | — |
| 0 | LOW | SAFE | 0 | `saas-metrics-coach` | — |
| 0 | LOW | SAFE | 0 | `saas-multi-tenant` | — |
| 0 | LOW | SAFE | 0 | `saascity-launch-audit` | — |
| 0 | LOW | SAFE | 0 | `safety-alignment-constitutional-ai` | — |
| 0 | LOW | SAFE | 0 | `safety-stock-review` | — |
| 0 | LOW | SAFE | 0 | `saga-orchestration` | — |
| 0 | LOW | SAFE | 0 | `salary-benchmarking` | — |
| 0 | LOW | CAUTION | 0 | `salary-negotiation-prep` | — |
| 0 | LOW | SAFE | 0 | `sales-automator` | — |
| 0 | LOW | SAFE | 0 | `sales-motion-design` | — |
| 0 | LOW | SAFE | 0 | `salesforce-automation` | — |
| 0 | LOW | SAFE | 0 | `sam-altman` | — |
| 0 | LOW | SAFE | 0 | `same-idea-both-platforms` | — |
| 0 | LOW | SAFE | 0 | `sandbase-mcp` | — |
| 0 | LOW | SAFE | 0 | `sandbox-next` | — |
| 0 | LOW | SAFE | 0 | `sandbox-stable` | — |
| 0 | LOW | CAUTION | 0 | `sap` | — |
| 0 | LOW | SAFE | 0 | `sast-scanning` | — |
| 0 | LOW | SAFE | 0 | `satori` | — |
| 0 | LOW | SAFE | 0 | `scaffold-exercises` | — |
| 0 | LOW | SAFE | 0 | `scala-pro` | — |
| 0 | LOW | SAFE | 0 | `scanpy` | — |
| 0 | LOW | SAFE | 0 | `scarcity-urgency-psychologist` | — |
| 0 | LOW | SAFE | 0 | `schema-markup` | — |
| 0 | LOW | SAFE | 0 | `scholar-evaluation` | — |
| 0 | LOW | SAFE | 0 | `scientific-db-pubmed-database` | — |
| 0 | LOW | SAFE | 0 | `scientific-pkg-gget` | — |
| 0 | LOW | SAFE | 0 | `scientific-thinking-literature-review` | — |
| 0 | LOW | SAFE | 0 | `scientific-thinking-scholar-evaluation` | — |
| 0 | LOW | CAUTION | 0 | `scikit-learn` | — |
| 0 | LOW | SAFE | 0 | `score-eval` | — |
| 0 | LOW | SAFE | 0 | `scrapingbee-cli` | — |
| 0 | LOW | SAFE | 0 | `scrapling` | — |
| 0 | LOW | SAFE | 0 | `scrapy` | — |
| 0 | LOW | SAFE | 0 | `screen-adverse-media` | — |
| 0 | LOW | SAFE | 0 | `screen-reader-testing` | — |
| 0 | LOW | SAFE | 0 | `screenshot-feature-extractor` | — |
| 0 | LOW | SAFE | 0 | `screenstudio-alt` | — |
| 0 | LOW | SAFE | 0 | `scroll-3d-world` | — |
| 0 | LOW | SAFE | 0 | `scroll-experience` | — |
| 0 | LOW | SAFE | 0 | `scvelo` | — |
| 0 | LOW | SAFE | 0 | `scvi-tools` | — |
| 0 | LOW | SAFE | 0 | `search-engine-setup` | — |
| 0 | LOW | SAFE | 0 | `search-specialist` | — |
| 0 | LOW | SAFE | 0 | `searchapi-search-mcp` | — |
| 0 | LOW | SAFE | 0 | `security-audit` | — |
| 0 | LOW | CAUTION | 0 | `security-audit-static` | — |
| 0 | LOW | SAFE | 0 | `security-auditor` | — |
| 0 | LOW | SAFE | 0 | `security-automation` | — |
| 0 | LOW | SAFE | 0 | `security-bluebook-builder` | — |
| 0 | LOW | SAFE | 0 | `security-bounty-hunter` | — |
| 0 | LOW | SAFE | 0 | `security-requirement-extraction` | — |
| 0 | LOW | SAFE | 0 | `security-threat-model` | — |
| 0 | LOW | SAFE | 0 | `security/aws-compliance-checker` | — |
| 0 | LOW | SAFE | 0 | `security/aws-iam-best-practices` | — |
| 0 | LOW | SAFE | 0 | `security/aws-security-audit` | — |
| 0 | LOW | SAFE | 0 | `seek-and-analyze-video` | — |
| 0 | LOW | SAFE | 0 | `segment` | — |
| 0 | LOW | SAFE | 0 | `segment-automation` | — |
| 0 | LOW | SAFE | 0 | `selector` | — |
| 0 | LOW | SAFE | 0 | `selenium` | — |
| 0 | LOW | SAFE | 0 | `selenium-skill` | — |
| 0 | LOW | SAFE | 0 | `self-eval` | — |
| 0 | LOW | SAFE | 0 | `semgrep-rule-variant-creator` | — |
| 0 | LOW | SAFE | 0 | `sendgrid-automation` | — |
| 0 | LOW | SAFE | 0 | `senior-data-scientist` | — |
| 0 | LOW | SAFE | 0 | `senior-ml-engineer` | — |
| 0 | LOW | SAFE | 0 | `sentiment-analysis` | — |
| 0 | LOW | SAFE | 0 | `sentry-automation` | — |
| 0 | LOW | SAFE | 0 | `seo-aeo-orchestrator` | — |
| 0 | LOW | SAFE | 0 | `seo-audit` | — |
| 0 | LOW | SAFE | 0 | `seo-authority-builder` | — |
| 0 | LOW | SAFE | 0 | `seo-autopilot` | — |
| 0 | LOW | SAFE | 0 | `seo-cannibalization-detector` | — |
| 0 | LOW | SAFE | 0 | `seo-competitor-pages` | — |
| 0 | LOW | SAFE | 0 | `seo-content` | — |
| 0 | LOW | SAFE | 0 | `seo-content-auditor` | — |
| 0 | LOW | SAFE | 0 | `seo-content-planner` | — |
| 0 | LOW | SAFE | 0 | `seo-content-refresher` | — |
| 0 | LOW | SAFE | 0 | `seo-content-writer` | — |
| 0 | LOW | SAFE | 0 | `seo-dataforseo` | — |
| 0 | LOW | SAFE | 0 | `seo-drift` | — |
| 0 | LOW | SAFE | 0 | `seo-forensic-incident-response` | — |
| 0 | LOW | SAFE | 0 | `seo-geo` | — |
| 0 | LOW | SAFE | 0 | `seo-hreflang` | — |
| 0 | LOW | SAFE | 0 | `seo-images` | — |
| 0 | LOW | SAFE | 0 | `seo-keyword-strategist` | — |
| 0 | LOW | SAFE | 0 | `seo-meta-optimizer` | — |
| 0 | LOW | SAFE | 0 | `seo-optimizer` | — |
| 0 | LOW | SAFE | 0 | `seo-page` | — |
| 0 | LOW | SAFE | 0 | `seo-plan` | — |
| 0 | LOW | SAFE | 0 | `seo-programmatic` | — |
| 0 | LOW | SAFE | 0 | `seo-schema` | — |
| 0 | LOW | SAFE | 0 | `seo-sitemap` | — |
| 0 | LOW | SAFE | 0 | `seo-snippet-hunter` | — |
| 0 | LOW | SAFE | 0 | `seo-structure-architect` | — |
| 0 | LOW | SAFE | 0 | `seo-technical` | — |
| 0 | LOW | SAFE | 0 | `seo-title-optimization` | — |
| 0 | LOW | SAFE | 0 | `seoagent` | — |
| 0 | LOW | SAFE | 0 | `sequence-psychologist` | — |
| 0 | LOW | SAFE | 0 | `serverless-debugger` | — |
| 0 | LOW | SAFE | 0 | `service` | — |
| 0 | LOW | SAFE | 0 | `service-mesh-expert` | — |
| 0 | LOW | SAFE | 0 | `service-mesh-observability` | — |
| 0 | LOW | SAFE | 0 | `session-handoff` | — |
| 0 | LOW | SAFE | 0 | `setup` | — |
| 0 | LOW | SAFE | 0 | `setup-help` | — |
| 0 | LOW | SAFE | 0 | `setup-matt-pocock-skills` | — |
| 0 | LOW | SAFE | 0 | `setup-metrics` | — |
| 0 | LOW | SAFE | 0 | `sexual-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `shader-programming-glsl` | — |
| 0 | LOW | SAFE | 0 | `shapers-x402` | — |
| 0 | LOW | CAUTION | 0 | `sharepoint` | — |
| 0 | LOW | CAUTION | 0 | `sharp` | — |
| 0 | LOW | SAFE | 0 | `sharp-coder` | — |
| 0 | LOW | SAFE | 0 | `sherlock` | — |
| 0 | LOW | SAFE | 0 | `shifty` | — |
| 0 | LOW | SAFE | 0 | `ship-learn-next` | — |
| 0 | LOW | SAFE | 0 | `shipvela-publish` | — |
| 0 | LOW | SAFE | 0 | `shodan` | — |
| 0 | LOW | SAFE | 0 | `shopify-automation` | — |
| 0 | LOW | SAFE | 0 | `shopify-review-triage` | — |
| 0 | LOW | SAFE | 0 | `short` | — |
| 0 | LOW | SAFE | 0 | `shorts-safezone-ass-caption-engine` | — |
| 0 | LOW | SAFE | 0 | `shot-composition` | — |
| 0 | LOW | SAFE | 0 | `show-the-change` | — |
| 0 | LOW | SAFE | 0 | `siever-ci` | — |
| 0 | LOW | SAFE | 0 | `signup` | — |
| 0 | LOW | SAFE | 0 | `silent-exchange-swap` | — |
| 0 | LOW | SAFE | 0 | `silicon-cafe` | — |
| 0 | LOW | SAFE | 0 | `similarity-search-patterns` | — |
| 0 | LOW | SAFE | 0 | `simplify-code` | — |
| 0 | LOW | SAFE | 0 | `since-cutoff` | — |
| 0 | LOW | SAFE | 0 | `site-architecture` | — |
| 0 | LOW | SAFE | 0 | `site-check` | — |
| 0 | LOW | SAFE | 0 | `skeleton-first` | — |
| 0 | LOW | SAFE | 0 | `skill-gap-analysis` | — |
| 0 | LOW | SAFE | 0 | `skill-host-compat` | — |
| 0 | LOW | SAFE | 0 | `skill-improver` | — |
| 0 | LOW | SAFE | 0 | `skill-optimizer` | — |
| 0 | LOW | SAFE | 0 | `skill-reviewer` | — |
| 0 | LOW | SAFE | 0 | `skill-router` | — |
| 0 | LOW | SAFE | 0 | `skill-seekers` | — |
| 0 | LOW | SAFE | 0 | `skill-skill` | — |
| 0 | LOW | SAFE | 0 | `skillopt-sleep` | — |
| 0 | LOW | SAFE | 0 | `skin-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `skipcalls-receptionist` | — |
| 0 | LOW | SAFE | 0 | `skyvern-browser-automation` | — |
| 0 | LOW | SAFE | 0 | `sleep-analyzer` | — |
| 0 | LOW | SAFE | 0 | `slidemuse` | — |
| 0 | LOW | SAFE | 0 | `slideops` | — |
| 0 | LOW | SAFE | 0 | `slo-implementation` | — |
| 0 | LOW | SAFE | 0 | `smart-contract-formal-verification` | — |
| 0 | LOW | SAFE | 0 | `smart-contract-upgrade-governance` | — |
| 0 | LOW | SAFE | 0 | `smolagents` | — |
| 0 | LOW | SAFE | 0 | `sms` | — |
| 0 | LOW | CAUTION | 0 | `snipcart` | — |
| 0 | LOW | SAFE | 0 | `snowflake-development` | — |
| 0 | LOW | SAFE | 0 | `soc2-compliance` | — |
| 0 | LOW | SAFE | 0 | `social-content` | — |
| 0 | LOW | SAFE | 0 | `social-graph-ranker` | — |
| 0 | LOW | SAFE | 0 | `social-media-analyzer` | — |
| 0 | LOW | SAFE | 0 | `social-media-manager` | — |
| 0 | LOW | CAUTION | 0 | `social-metadata-hardening` | — |
| 0 | LOW | SAFE | 0 | `social-orchestrator` | — |
| 0 | LOW | SAFE | 0 | `social-post-writer-seo` | — |
| 0 | LOW | SAFE | 0 | `social-proof-architect` | — |
| 0 | LOW | SAFE | 0 | `social-selling` | — |
| 0 | LOW | SAFE | 0 | `socialmediascraper-request-planning` | — |
| 0 | LOW | CAUTION | 0 | `socketio` | — |
| 0 | LOW | SAFE | 0 | `soda` | — |
| 0 | LOW | SAFE | 0 | `software-architecture` | — |
| 0 | LOW | SAFE | 0 | `solana` | — |
| 0 | LOW | SAFE | 0 | `solid-js` | — |
| 0 | LOW | SAFE | 0 | `solidity-security` | — |
| 0 | LOW | SAFE | 0 | `solidping` | — |
| 0 | LOW | CAUTION | 0 | `solo` | — |
| 0 | LOW | SAFE | 0 | `sop-company-wiki` | — |
| 0 | LOW | SAFE | 0 | `soroban-contract-audit` | — |
| 0 | LOW | SAFE | 0 | `soroban-liquidity-pool` | — |
| 0 | LOW | SAFE | 0 | `soroban-oracle-data-feed-audit` | — |
| 0 | LOW | SAFE | 0 | `soroban-storage-ttl-lifecycle` | — |
| 0 | LOW | SAFE | 0 | `soroban-token-minter` | — |
| 0 | LOW | SAFE | 0 | `spark-optimization` | — |
| 0 | LOW | SAFE | 0 | `spawn` | — |
| 0 | LOW | CAUTION | 0 | `spec-driven-dev` | — |
| 0 | LOW | SAFE | 0 | `spec-kit` | — |
| 0 | LOW | SAFE | 0 | `spec-kit-files` | — |
| 0 | LOW | SAFE | 0 | `spec-to-code-compliance` | — |
| 0 | LOW | SAFE | 0 | `speckit-updater` | — |
| 0 | LOW | SAFE | 0 | `speed` | — |
| 0 | LOW | SAFE | 0 | `spline` | — |
| 0 | LOW | SAFE | 0 | `springboot-patterns` | — |
| 0 | LOW | SAFE | 0 | `springboot-security` | — |
| 0 | LOW | SAFE | 0 | `springboot-tdd` | — |
| 0 | LOW | SAFE | 0 | `sprint` | — |
| 0 | LOW | SAFE | 0 | `sprint-plan` | — |
| 0 | LOW | SAFE | 0 | `sql-js` | — |
| 0 | LOW | SAFE | 0 | `sql-optimization-patterns` | — |
| 0 | LOW | SAFE | 0 | `sql-optimizer` | — |
| 0 | LOW | SAFE | 0 | `sql-queries` | — |
| 0 | LOW | SAFE | 0 | `sql-sentinel` | — |
| 0 | LOW | SAFE | 0 | `sqlalchemy` | — |
| 0 | LOW | SAFE | 0 | `square-automation` | — |
| 0 | LOW | SAFE | 0 | `sre-dashboards` | — |
| 0 | LOW | SAFE | 0 | `sred-project-organizer` | — |
| 0 | LOW | SAFE | 0 | `sred-work-summary` | — |
| 0 | LOW | SAFE | 0 | `sshepherd` | — |
| 0 | LOW | SAFE | 0 | `stakeholder-investor-reports` | — |
| 0 | LOW | SAFE | 0 | `stakeholder-map` | — |
| 0 | LOW | SAFE | 0 | `startup-analyst` | — |
| 0 | LOW | SAFE | 0 | `startup-business-analyst-business-case` | — |
| 0 | LOW | SAFE | 0 | `startup-business-analyst-financial-projections` | — |
| 0 | LOW | SAFE | 0 | `startup-business-analyst-market-opportunity` | — |
| 0 | LOW | SAFE | 0 | `startup-canvas` | — |
| 0 | LOW | SAFE | 0 | `startup-competitors` | — |
| 0 | LOW | SAFE | 0 | `startup-financial-modeling` | — |
| 0 | LOW | SAFE | 0 | `startup-metrics-framework` | — |
| 0 | LOW | SAFE | 0 | `startup-pitch` | — |
| 0 | LOW | SAFE | 0 | `startup-positioning` | — |
| 0 | LOW | SAFE | 0 | `state-machine` | — |
| 0 | LOW | SAFE | 0 | `statsmodels` | — |
| 0 | LOW | SAFE | 0 | `status` | — |
| 0 | LOW | SAFE | 0 | `stellar-anchor-integration` | — |
| 0 | LOW | SAFE | 0 | `stellar-asset-clawback-compliance` | — |
| 0 | LOW | SAFE | 0 | `stellar-escrow-timelock` | — |
| 0 | LOW | SAFE | 0 | `stellar-multisig-threshold-coordinator` | — |
| 0 | LOW | SAFE | 0 | `step-functions` | — |
| 0 | LOW | SAFE | 0 | `steve-jobs` | — |
| 0 | LOW | SAFE | 0 | `stir-check` | — |
| 0 | LOW | SAFE | 0 | `stitch-design-taste` | — |
| 0 | LOW | SAFE | 0 | `stitch-ui-design` | — |
| 0 | LOW | SAFE | 0 | `story-bible-continuity` | — |
| 0 | LOW | SAFE | 0 | `strategy` | — |
| 0 | LOW | SAFE | 0 | `strategy-red-team` | — |
| 0 | LOW | SAFE | 0 | `streamlit` | — |
| 0 | LOW | SAFE | 0 | `stress-test` | — |
| 0 | LOW | SAFE | 0 | `stride-analysis-patterns` | — |
| 0 | LOW | SAFE | 0 | `stripe-automation` | — |
| 0 | LOW | SAFE | 0 | `stripe-billing` | — |
| 0 | LOW | CAUTION | 0 | `stripe-connect` | — |
| 0 | LOW | SAFE | 0 | `stripe-integration` | — |
| 0 | LOW | CAUTION | 0 | `stripe-integration-expert` | — |
| 0 | LOW | SAFE | 0 | `stripe-testing` | — |
| 0 | LOW | SAFE | 0 | `structlog-python` | — |
| 0 | LOW | CAUTION | 0 | `structured-output` | — |
| 0 | LOW | CAUTION | 0 | `styleseed-design-review` | — |
| 0 | LOW | SAFE | 0 | `subagent-creator` | — |
| 0 | LOW | SAFE | 0 | `subagent-driven-development` | — |
| 0 | LOW | SAFE | 0 | `subject-line-psychologist` | — |
| 0 | LOW | SAFE | 0 | `summarize-interview` | — |
| 0 | LOW | SAFE | 0 | `summarize-meeting` | — |
| 0 | LOW | SAFE | 0 | `supabase-automation` | — |
| 0 | LOW | SAFE | 0 | `supabase-edge-function-caller-auth` | — |
| 0 | LOW | SAFE | 0 | `supabase-postgres-best-practices` | — |
| 0 | LOW | SAFE | 0 | `super-code/cpp` | — |
| 0 | LOW | SAFE | 0 | `super-code/csharp` | — |
| 0 | LOW | SAFE | 0 | `super-code/dart` | — |
| 0 | LOW | SAFE | 0 | `super-code/elixir` | — |
| 0 | LOW | SAFE | 0 | `super-code/go` | — |
| 0 | LOW | SAFE | 0 | `super-code/java` | — |
| 0 | LOW | SAFE | 0 | `super-code/kotlin` | — |
| 0 | LOW | SAFE | 0 | `super-code/php` | — |
| 0 | LOW | SAFE | 0 | `super-code/python` | — |
| 0 | LOW | SAFE | 0 | `super-code/ruby` | — |
| 0 | LOW | SAFE | 0 | `super-code/rust` | — |
| 0 | LOW | SAFE | 0 | `super-code/scala` | — |
| 0 | LOW | SAFE | 0 | `super-code/swift` | — |
| 0 | LOW | CAUTION | 0 | `super-code/typescript` | — |
| 0 | LOW | SAFE | 0 | `superpowers-lab` | — |
| 0 | LOW | SAFE | 0 | `supervision` | — |
| 0 | LOW | SAFE | 0 | `supplier-escape-to-alternate-source` | — |
| 0 | LOW | SAFE | 0 | `supplier-quote-request` | — |
| 0 | LOW | SAFE | 0 | `supply-chain-risk-auditor` | — |
| 0 | LOW | SAFE | 0 | `surfaceloom-verify` | — |
| 0 | LOW | CAUTION | 0 | `sveltekit` | — |
| 0 | LOW | SAFE | 0 | `svix` | — |
| 0 | LOW | SAFE | 0 | `swarm-intelligence` | — |
| 0 | LOW | SAFE | 0 | `swarmvault` | — |
| 0 | LOW | SAFE | 0 | `swift-actor-persistence` | — |
| 0 | LOW | SAFE | 0 | `swift-concurrency-6-2` | — |
| 0 | LOW | SAFE | 0 | `swift-concurrency-expert` | — |
| 0 | LOW | SAFE | 0 | `swift-protocol-di-testing` | — |
| 0 | LOW | SAFE | 0 | `swiftui-expert-skill` | — |
| 0 | LOW | SAFE | 0 | `swiftui-liquid-glass` | — |
| 0 | LOW | SAFE | 0 | `swiftui-patterns` | — |
| 0 | LOW | SAFE | 0 | `swiftui-performance-audit` | — |
| 0 | LOW | SAFE | 0 | `swiftui-ui-patterns` | — |
| 0 | LOW | SAFE | 0 | `swiftui-view-refactor` | — |
| 0 | LOW | SAFE | 0 | `swot-analysis` | — |
| 0 | LOW | CAUTION | 0 | `swr` | — |
| 0 | LOW | SAFE | 0 | `sybil-local-studio-contribution-triage` | — |
| 0 | LOW | SAFE | 0 | `sybil-local-studio-test-t3-app` | — |
| 0 | LOW | SAFE | 0 | `sympy` | — |
| 0 | LOW | SAFE | 0 | `syncbook-discovery` | — |
| 0 | LOW | SAFE | 0 | `system-prompt-defense-audit` | — |
| 0 | LOW | SAFE | 0 | `systems-programming-rust-project` | — |
| 0 | LOW | SAFE | 0 | `systems-thinking` | — |
| 0 | LOW | SAFE | 0 | `table-extractor` | — |
| 0 | LOW | SAFE | 0 | `tabretake` | — |
| 0 | LOW | SAFE | 0 | `tactical-ddd` | — |
| 0 | LOW | SAFE | 0 | `tailor-resume` | — |
| 0 | LOW | SAFE | 0 | `tailwind-patterns` | — |
| 0 | LOW | SAFE | 0 | `taisly-social-media-posting` | — |
| 0 | LOW | SAFE | 0 | `takhrij` | — |
| 0 | LOW | SAFE | 0 | `talking-head` | — |
| 0 | LOW | CAUTION | 0 | `tanstack-query-expert` | — |
| 0 | LOW | SAFE | 0 | `tanstack-router` | — |
| 0 | LOW | SAFE | 0 | `tanstack-table` | — |
| 0 | LOW | SAFE | 0 | `tasteforge-video` | — |
| 0 | LOW | SAFE | 0 | `tax-register` | — |
| 0 | LOW | SAFE | 0 | `taxhacker` | — |
| 0 | LOW | SAFE | 0 | `tcm-constitution-analyzer` | — |
| 0 | LOW | SAFE | 0 | `tdd` | — |
| 0 | LOW | SAFE | 0 | `tdd-orchestrator` | — |
| 0 | LOW | SAFE | 0 | `tdd-workflow` | — |
| 0 | LOW | SAFE | 0 | `tdd-workflows` | — |
| 0 | LOW | SAFE | 0 | `tdd-workflows-tdd-cycle` | — |
| 0 | LOW | SAFE | 0 | `tdd-workflows-tdd-red` | — |
| 0 | LOW | SAFE | 0 | `tdd-workflows-tdd-refactor` | — |
| 0 | LOW | SAFE | 0 | `teach` | — |
| 0 | LOW | SAFE | 0 | `team-agent-orchestration` | — |
| 0 | LOW | SAFE | 0 | `team-builder` | — |
| 0 | LOW | SAFE | 0 | `team-calendar` | — |
| 0 | LOW | SAFE | 0 | `team-communications` | — |
| 0 | LOW | SAFE | 0 | `team-composition-analysis` | — |
| 0 | LOW | SAFE | 0 | `team-leadership` | — |
| 0 | LOW | SAFE | 0 | `teams-app-developer/slack-to-teams` | — |
| 0 | LOW | SAFE | 0 | `tech-debt-analyzer` | — |
| 0 | LOW | SAFE | 0 | `tech-resume-optimizer` | — |
| 0 | LOW | SAFE | 0 | `tech-writing-proofread` | — |
| 0 | LOW | SAFE | 0 | `technical-change-tracker` | — |
| 0 | LOW | SAFE | 0 | `technical-debt-auditor` | — |
| 0 | LOW | CAUTION | 0 | `telegram-automation` | — |
| 0 | LOW | SAFE | 0 | `template-engine` | — |
| 0 | LOW | SAFE | 0 | `template-library` | — |
| 0 | LOW | SAFE | 0 | `template-skill` | — |
| 0 | LOW | SAFE | 0 | `temporal-golang-pro` | — |
| 0 | LOW | SAFE | 0 | `temporal-python-pro` | — |
| 0 | LOW | SAFE | 0 | `terminal-ops` | — |
| 0 | LOW | SAFE | 0 | `terraform-aws` | — |
| 0 | LOW | SAFE | 0 | `terraform-aws-modules` | — |
| 0 | LOW | SAFE | 0 | `terraform-gcp` | — |
| 0 | LOW | SAFE | 0 | `terraform-infrastructure` | — |
| 0 | LOW | SAFE | 0 | `terraform-module-library` | — |
| 0 | LOW | SAFE | 0 | `terraform-skill` | — |
| 0 | LOW | SAFE | 0 | `terraform-specialist` | — |
| 0 | LOW | SAFE | 0 | `test-automator` | — |
| 0 | LOW | SAFE | 0 | `test-collaboration` | — |
| 0 | LOW | SAFE | 0 | `test-driven-development` | — |
| 0 | LOW | SAFE | 0 | `test-fixing` | — |
| 0 | LOW | SAFE | 0 | `test-framework-migration-skill` | — |
| 0 | LOW | SAFE | 0 | `test-guard` | — |
| 0 | LOW | SAFE | 0 | `test-scenarios` | — |
| 0 | LOW | CAUTION | 0 | `testcontainers` | — |
| 0 | LOW | SAFE | 0 | `testing-library` | — |
| 0 | LOW | SAFE | 0 | `testing-qa` | — |
| 0 | LOW | SAFE | 0 | `testng-skill` | — |
| 0 | LOW | SAFE | 0 | `thanos` | — |
| 0 | LOW | SAFE | 0 | `the-honoured-one` | — |
| 0 | LOW | SAFE | 0 | `think-tank` | — |
| 0 | LOW | SAFE | 0 | `thinking-method-selector` | — |
| 0 | LOW | SAFE | 0 | `threat-hunting` | — |
| 0 | LOW | SAFE | 0 | `threat-intelligence` | — |
| 0 | LOW | SAFE | 0 | `threat-mitigation-mapping` | — |
| 0 | LOW | SAFE | 0 | `threat-modeling-expert` | — |
| 0 | LOW | SAFE | 0 | `threejs` | — |
| 0 | LOW | CAUTION | 0 | `threejs-fundamentals` | — |
| 0 | LOW | SAFE | 0 | `threejs-geometry` | — |
| 0 | LOW | SAFE | 0 | `threejs-interaction` | — |
| 0 | LOW | SAFE | 0 | `threejs-lighting` | — |
| 0 | LOW | CAUTION | 0 | `threejs-loaders` | — |
| 0 | LOW | SAFE | 0 | `threejs-materials` | — |
| 0 | LOW | SAFE | 0 | `threejs-postprocessing` | — |
| 0 | LOW | SAFE | 0 | `threejs-scene` | — |
| 0 | LOW | CAUTION | 0 | `threejs-shaders` | — |
| 0 | LOW | SAFE | 0 | `threejs-skills` | — |
| 0 | LOW | SAFE | 0 | `threejs-textures` | — |
| 0 | LOW | SAFE | 0 | `tianji-ziwei` | — |
| 0 | LOW | SAFE | 0 | `tiktok-automation` | — |
| 0 | LOW | SAFE | 0 | `tiktok-shop-creator-research` | — |
| 0 | LOW | SAFE | 0 | `tiktok-slideshows` | — |
| 0 | LOW | SAFE | 0 | `tiled` | — |
| 0 | LOW | SAFE | 0 | `time-tracking` | — |
| 0 | LOW | SAFE | 0 | `timesfm` | — |
| 0 | LOW | CAUTION | 0 | `tinybase` | — |
| 0 | LOW | SAFE | 0 | `tivrin-job-search` | — |
| 0 | LOW | SAFE | 0 | `tlc-generative-engine-optimization` | — |
| 0 | LOW | SAFE | 0 | `tlc-prd` | — |
| 0 | LOW | CAUTION | 0 | `tldraw` | — |
| 0 | LOW | SAFE | 0 | `to-issues` | — |
| 0 | LOW | SAFE | 0 | `to-prd` | — |
| 0 | LOW | SAFE | 0 | `to-spec` | — |
| 0 | LOW | SAFE | 0 | `todoist-automation` | — |
| 0 | LOW | SAFE | 0 | `tokenleak` | — |
| 0 | LOW | SAFE | 0 | `tokenwise` | — |
| 0 | LOW | CAUTION | 0 | `tokio` | — |
| 0 | LOW | SAFE | 0 | `tool-design` | — |
| 0 | LOW | SAFE | 0 | `top-web-vulnerabilities` | — |
| 0 | LOW | SAFE | 0 | `traceloop` | — |
| 0 | LOW | SAFE | 0 | `trade-study-report` | — |
| 0 | LOW | SAFE | 0 | `trademark-clearance` | — |
| 0 | LOW | SAFE | 0 | `tradeoff-analysis` | — |
| 0 | LOW | SAFE | 0 | `traderspy-market-briefing` | — |
| 0 | LOW | SAFE | 0 | `traderspy-market-screener` | — |
| 0 | LOW | SAFE | 0 | `traderspy-smart-money` | — |
| 0 | LOW | SAFE | 0 | `trading-agents` | — |
| 0 | LOW | SAFE | 0 | `trading-ledger` | — |
| 0 | LOW | SAFE | 0 | `trading-overfitting-dsr-validator` | — |
| 0 | LOW | SAFE | 0 | `trafilatura` | — |
| 0 | LOW | SAFE | 0 | `transactional-email` | — |
| 0 | LOW | SAFE | 0 | `transform-roadmap` | — |
| 0 | LOW | SAFE | 0 | `travel-health-analyzer` | — |
| 0 | LOW | SAFE | 0 | `travel-planner` | — |
| 0 | LOW | SAFE | 0 | `tree-ring-memory` | — |
| 0 | LOW | SAFE | 0 | `trello-automation` | — |
| 0 | LOW | SAFE | 0 | `triage` | — |
| 0 | LOW | SAFE | 0 | `triage-requests` | — |
| 0 | LOW | SAFE | 0 | `trl-training` | — |
| 0 | LOW | SAFE | 0 | `trpc` | — |
| 0 | LOW | CAUTION | 0 | `trpc-fullstack` | — |
| 0 | LOW | SAFE | 0 | `trtc` | — |
| 0 | LOW | SAFE | 0 | `trtc-call` | — |
| 0 | LOW | SAFE | 0 | `trtc-chat` | — |
| 0 | LOW | SAFE | 0 | `trtc-conference` | — |
| 0 | LOW | SAFE | 0 | `trust-calibrator` | — |
| 0 | LOW | SAFE | 0 | `tune-monitor` | — |
| 0 | LOW | SAFE | 0 | `turn-this-into-a-thread` | — |
| 0 | LOW | SAFE | 0 | `turso` | — |
| 0 | LOW | SAFE | 0 | `tutorial-engineer` | — |
| 0 | LOW | SAFE | 0 | `tweenjs` | — |
| 0 | LOW | CAUTION | 0 | `twilio` | — |
| 0 | LOW | SAFE | 0 | `twilio-communications` | — |
| 0 | LOW | SAFE | 0 | `twitter-automation` | — |
| 0 | LOW | SAFE | 0 | `two-js` | — |
| 0 | LOW | SAFE | 0 | `typescript-pro` | — |
| 0 | LOW | SAFE | 0 | `ubiquitous-language` | — |
| 0 | LOW | SAFE | 0 | `ui-a11y` | — |
| 0 | LOW | SAFE | 0 | `ui-canvas` | — |
| 0 | LOW | SAFE | 0 | `ui-component` | — |
| 0 | LOW | CAUTION | 0 | `ui-demo` | — |
| 0 | LOW | SAFE | 0 | `ui-from-screenshot` | — |
| 0 | LOW | SAFE | 0 | `ui-lint` | — |
| 0 | LOW | SAFE | 0 | `ui-motion` | — |
| 0 | LOW | SAFE | 0 | `ui-page` | — |
| 0 | LOW | SAFE | 0 | `ui-pattern` | — |
| 0 | LOW | SAFE | 0 | `ui-review` | — |
| 0 | LOW | SAFE | 0 | `ui-score` | — |
| 0 | LOW | SAFE | 0 | `ui-setup` | — |
| 0 | LOW | SAFE | 0 | `ui-skills` | — |
| 0 | LOW | SAFE | 0 | `ui-states` | — |
| 0 | LOW | SAFE | 0 | `ui-to-vue` | — |
| 0 | LOW | SAFE | 0 | `ui-tokens` | — |
| 0 | LOW | SAFE | 0 | `ui-ux-designer` | — |
| 0 | LOW | SAFE | 0 | `ui-visual-validator` | — |
| 0 | LOW | SAFE | 0 | `umap-learn` | — |
| 0 | LOW | SAFE | 0 | `uncle-bob-craft` | — |
| 0 | LOW | SAFE | 0 | `uncloud` | — |
| 0 | LOW | CAUTION | 0 | `understand-chat` | — |
| 0 | LOW | SAFE | 0 | `understand-customers` | — |
| 0 | LOW | CAUTION | 0 | `understand-diff` | — |
| 0 | LOW | CAUTION | 0 | `understand-onboard` | — |
| 0 | LOW | SAFE | 0 | `understand-project-yylo` | — |
| 0 | LOW | SAFE | 0 | `unified-memory` | — |
| 0 | LOW | SAFE | 0 | `unified-notifications-ops` | — |
| 0 | LOW | SAFE | 0 | `uniprot-database` | — |
| 0 | LOW | CAUTION | 0 | `unit-testing-test-generate` | — |
| 0 | LOW | SAFE | 0 | `unity` | — |
| 0 | LOW | SAFE | 0 | `unity-ai-game-creator` | — |
| 0 | LOW | SAFE | 0 | `unity-developer` | — |
| 0 | LOW | SAFE | 0 | `unity-ecs-patterns` | — |
| 0 | LOW | SAFE | 0 | `unkey` | — |
| 0 | LOW | SAFE | 0 | `unpaid-intern` | — |
| 0 | LOW | SAFE | 0 | `unreal-engine` | — |
| 0 | LOW | SAFE | 0 | `unreal-engine-cpp-pro` | — |
| 0 | LOW | SAFE | 0 | `unslop` | — |
| 0 | LOW | SAFE | 0 | `unslop-commit` | — |
| 0 | LOW | CAUTION | 0 | `unslop-file` | — |
| 0 | LOW | SAFE | 0 | `unslop-seo` | — |
| 0 | LOW | SAFE | 0 | `unslop-ui-audit` | — |
| 0 | LOW | SAFE | 0 | `unsloth` | — |
| 0 | LOW | SAFE | 0 | `unsloth-finetuning` | — |
| 0 | LOW | SAFE | 0 | `unsplash-integration` | — |
| 0 | LOW | SAFE | 0 | `untangle-codebase` | — |
| 0 | LOW | SAFE | 0 | `update-swiftui-apis` | — |
| 0 | LOW | SAFE | 0 | `uploadthing` | — |
| 0 | LOW | SAFE | 0 | `upstash` | — |
| 0 | LOW | SAFE | 0 | `upstash-ratelimit` | — |
| 0 | LOW | SAFE | 0 | `upstash-redis` | — |
| 0 | LOW | SAFE | 0 | `url-to-markdown` | — |
| 0 | LOW | SAFE | 0 | `us-import-supplier-research` | — |
| 0 | LOW | SAFE | 0 | `us-watchlist-alerts` | — |
| 0 | LOW | SAFE | 0 | `user-personas` | — |
| 0 | LOW | SAFE | 0 | `user-segmentation` | — |
| 0 | LOW | SAFE | 0 | `user-stories` | — |
| 0 | LOW | CAUTION | 0 | `using-n8n-mcp-skills` | — |
| 0 | LOW | SAFE | 0 | `using-neon` | — |
| 0 | LOW | SAFE | 0 | `using-superpowers` | — |
| 0 | LOW | SAFE | 0 | `uspto-trademark-screening` | — |
| 0 | LOW | SAFE | 0 | `uvicorn` | — |
| 0 | LOW | SAFE | 0 | `ux-audit` | — |
| 0 | LOW | SAFE | 0 | `ux-copy` | — |
| 0 | LOW | SAFE | 0 | `ux-feedback` | — |
| 0 | LOW | SAFE | 0 | `ux-flow` | — |
| 0 | LOW | SAFE | 0 | `ux-persuasion-engineer` | — |
| 0 | LOW | SAFE | 0 | `ux-researcher-designer` | — |
| 0 | LOW | SAFE | 0 | `uxkin-research` | — |
| 0 | LOW | SAFE | 0 | `vaex` | — |
| 0 | LOW | SAFE | 0 | `validate-idea` | — |
| 0 | LOW | CAUTION | 0 | `value-based-selling` | — |
| 0 | LOW | SAFE | 0 | `value-curve` | — |
| 0 | LOW | SAFE | 0 | `value-prop-statements` | — |
| 0 | LOW | SAFE | 0 | `value-proposition` | — |
| 0 | LOW | SAFE | 0 | `variant` | — |
| 0 | LOW | SAFE | 0 | `variant-analysis` | — |
| 0 | LOW | SAFE | 0 | `varlock-claude-skill` | — |
| 0 | LOW | SAFE | 0 | `vector` | — |
| 0 | LOW | SAFE | 0 | `vector-database-engineer` | — |
| 0 | LOW | SAFE | 0 | `vector-index-tuning` | — |
| 0 | LOW | SAFE | 0 | `veille-mcp` | — |
| 0 | LOW | SAFE | 0 | `vendor-contractor-management` | — |
| 0 | LOW | SAFE | 0 | `vendor-management` | — |
| 0 | LOW | CAUTION | 0 | `vercel-ai-sdk-expert` | — |
| 0 | LOW | SAFE | 0 | `vercel-automation` | — |
| 0 | LOW | SAFE | 0 | `vercel-react-view-transitions` | — |
| 0 | LOW | SAFE | 0 | `verify-citations` | — |
| 0 | LOW | SAFE | 0 | `verify-document` | — |
| 0 | LOW | SAFE | 0 | `vertex-ai-gemini` | — |
| 0 | LOW | CAUTION | 0 | `vertex-media-generation` | — |
| 0 | LOW | SAFE | 0 | `vexor` | — |
| 0 | LOW | SAFE | 0 | `vexor-cli` | — |
| 0 | LOW | SAFE | 0 | `vibe-abliteration` | — |
| 0 | LOW | CAUTION | 0 | `vibe-code-auditor` | — |
| 0 | LOW | SAFE | 0 | `vibe-game-publishing` | — |
| 0 | LOW | SAFE | 0 | `vibe-security-guard` | — |
| 0 | LOW | SAFE | 0 | `vibe-shield` | — |
| 0 | LOW | SAFE | 0 | `viboscope` | — |
| 0 | LOW | SAFE | 0 | `victoriametrics` | — |
| 0 | LOW | SAFE | 0 | `video-annotator` | — |
| 0 | LOW | SAFE | 0 | `video-content-extractor` | — |
| 0 | LOW | SAFE | 0 | `video-content-strategist` | — |
| 0 | LOW | SAFE | 0 | `video-delivery-specs` | — |
| 0 | LOW | SAFE | 0 | `video-downloader` | — |
| 0 | LOW | SAFE | 0 | `video-outreach` | — |
| 0 | LOW | SAFE | 0 | `video-router` | — |
| 0 | LOW | SAFE | 0 | `vietqr-emv-offline` | — |
| 0 | LOW | CAUTION | 0 | `viral-generator-builder` | — |
| 0 | LOW | SAFE | 0 | `visual-diff-gate-lite` | — |
| 0 | LOW | SAFE | 0 | `visual-emotion-engineer` | — |
| 0 | LOW | SAFE | 0 | `vite` | — |
| 0 | LOW | CAUTION | 0 | `vite-patterns` | — |
| 0 | LOW | SAFE | 0 | `vizcom` | — |
| 0 | LOW | SAFE | 0 | `voice-ai-development` | — |
| 0 | LOW | SAFE | 0 | `voxcpm-local-voice-design-clone` | — |
| 0 | LOW | SAFE | 0 | `vpe-review` | — |
| 0 | LOW | SAFE | 0 | `vps-server-management` | — |
| 0 | LOW | CAUTION | 0 | `vue` | — |
| 0 | LOW | SAFE | 0 | `vue-patterns` | — |
| 0 | LOW | SAFE | 0 | `wait-what` | — |
| 0 | LOW | SAFE | 0 | `wandb` | — |
| 0 | LOW | SAFE | 0 | `warehouse` | — |
| 0 | LOW | CAUTION | 0 | `warp` | — |
| 0 | LOW | SAFE | 0 | `warren-buffett` | — |
| 0 | LOW | SAFE | 0 | `wayfinder` | — |
| 0 | LOW | SAFE | 0 | `weather-data-lifecycle-management` | — |
| 0 | LOW | SAFE | 0 | `weather-data-reproducibility` | — |
| 0 | LOW | SAFE | 0 | `weather-model-data-fetching` | — |
| 0 | LOW | SAFE | 0 | `weather-model-run-discovery` | — |
| 0 | LOW | SAFE | 0 | `weather-observation-fetching` | — |
| 0 | LOW | SAFE | 0 | `weather-pipeline-performance-diagnosis` | — |
| 0 | LOW | SAFE | 0 | `weave` | — |
| 0 | LOW | SAFE | 0 | `web-best-practices` | — |
| 0 | LOW | SAFE | 0 | `web-design-guidelines` | — |
| 0 | LOW | SAFE | 0 | `web-design-system` | — |
| 0 | LOW | SAFE | 0 | `web-media-getter` | — |
| 0 | LOW | SAFE | 0 | `web-perf` | — |
| 0 | LOW | SAFE | 0 | `web-project-brainstorming` | — |
| 0 | LOW | SAFE | 0 | `web-quality-audit` | — |
| 0 | LOW | SAFE | 0 | `web-review` | — |
| 0 | LOW | SAFE | 0 | `web-security-testing` | — |
| 0 | LOW | SAFE | 0 | `web-to-markdown` | — |
| 0 | LOW | SAFE | 0 | `web3-audit` | — |
| 0 | LOW | SAFE | 0 | `web3-rate-limiting-circuit-breaker` | — |
| 0 | LOW | SAFE | 0 | `web3-transaction-relayer-pool` | — |
| 0 | LOW | SAFE | 0 | `webauthn` | — |
| 0 | LOW | SAFE | 0 | `webflow-automation` | — |
| 0 | LOW | CAUTION | 0 | `webgl` | — |
| 0 | LOW | SAFE | 0 | `webhook-processor` | — |
| 0 | LOW | SAFE | 0 | `webinar-marketing` | — |
| 0 | LOW | SAFE | 0 | `webmcp` | — |
| 0 | LOW | SAFE | 0 | `websocket-builder` | — |
| 0 | LOW | SAFE | 0 | `wechat-official-account-strategist` | — |
| 0 | LOW | SAFE | 0 | `weekly-ops-report` | — |
| 0 | LOW | SAFE | 0 | `weightloss-analyzer` | — |
| 0 | LOW | SAFE | 0 | `wgm` | — |
| 0 | LOW | SAFE | 0 | `what-could-break` | — |
| 0 | LOW | SAFE | 0 | `what-if-oracle` | — |
| 0 | LOW | SAFE | 0 | `whatsapp-automation` | — |
| 0 | LOW | SAFE | 0 | `whisperx-diarized-captions` | — |
| 0 | LOW | SAFE | 0 | `why-did-this-post-flop` | — |
| 0 | LOW | SAFE | 0 | `wifi-wireless` | — |
| 0 | LOW | CAUTION | 0 | `wiki-ado-convert` | — |
| 0 | LOW | SAFE | 0 | `wiki-agents-md` | — |
| 0 | LOW | SAFE | 0 | `wiki-architect` | — |
| 0 | LOW | SAFE | 0 | `wiki-builder` | — |
| 0 | LOW | SAFE | 0 | `wiki-changelog` | — |
| 0 | LOW | CAUTION | 0 | `wiki-llms-txt` | — |
| 0 | LOW | SAFE | 0 | `wiki-onboarding` | — |
| 0 | LOW | CAUTION | 0 | `wiki-page-writer` | — |
| 0 | LOW | SAFE | 0 | `wiki-qa` | — |
| 0 | LOW | SAFE | 0 | `wiki-researcher` | — |
| 0 | LOW | SAFE | 0 | `wiki-vitepress` | — |
| 0 | LOW | SAFE | 0 | `wiki-yylo` | — |
| 0 | LOW | SAFE | 0 | `windows-hardening` | — |
| 0 | LOW | SAFE | 0 | `windows-server` | — |
| 0 | LOW | SAFE | 0 | `windows-shell-reliability` | — |
| 0 | LOW | SAFE | 0 | `wireshark-analysis` | — |
| 0 | LOW | SAFE | 0 | `witness` | — |
| 0 | LOW | CAUTION | 0 | `wjttc-builder` | — |
| 0 | LOW | SAFE | 0 | `wjttc-tester` | — |
| 0 | LOW | SAFE | 0 | `woo-guard` | — |
| 0 | LOW | CAUTION | 0 | `woocommerce` | — |
| 0 | LOW | SAFE | 0 | `wordpress` | — |
| 0 | LOW | SAFE | 0 | `wordpress-centric-high-seo-optimized-blogwriting-skill` | — |
| 0 | LOW | SAFE | 0 | `wordpress-plugin-development` | — |
| 0 | LOW | SAFE | 0 | `wordpress-theme-development` | — |
| 0 | LOW | SAFE | 0 | `wordpress-woocommerce-development` | — |
| 0 | LOW | CAUTION | 0 | `workflow-automation` | — |
| 0 | LOW | SAFE | 0 | `workflow-orchestration-patterns` | — |
| 0 | LOW | SAFE | 0 | `workflow-patterns` | — |
| 0 | LOW | SAFE | 0 | `workflow-yylo` | — |
| 0 | LOW | SAFE | 0 | `workorai` | — |
| 0 | LOW | SAFE | 0 | `workspace-orchestration` | — |
| 0 | LOW | SAFE | 0 | `workspace-surface-audit` | — |
| 0 | LOW | SAFE | 0 | `wrangler` | — |
| 0 | LOW | SAFE | 0 | `wrike-automation` | — |
| 0 | LOW | SAFE | 0 | `write-in-my-voice` | — |
| 0 | LOW | SAFE | 0 | `write-prd` | — |
| 0 | LOW | SAFE | 0 | `write-query` | — |
| 0 | LOW | SAFE | 0 | `write-stories` | — |
| 0 | LOW | SAFE | 0 | `write-swift` | — |
| 0 | LOW | SAFE | 0 | `writing-beats` | — |
| 0 | LOW | SAFE | 0 | `writing-for-agents` | — |
| 0 | LOW | SAFE | 0 | `writing-fragments` | — |
| 0 | LOW | SAFE | 0 | `writing-great-skills` | — |
| 0 | LOW | SAFE | 0 | `writing-guidelines` | — |
| 0 | LOW | SAFE | 0 | `writing-plans` | — |
| 0 | LOW | SAFE | 0 | `writing-shape` | — |
| 0 | LOW | SAFE | 0 | `wwas` | — |
| 0 | LOW | SAFE | 0 | `x-article-publisher-skill` | — |
| 0 | LOW | SAFE | 0 | `x-phoenix-native-video-packager` | — |
| 0 | LOW | SAFE | 0 | `xiaohongshu-content-strategist` | — |
| 0 | LOW | SAFE | 0 | `xquik-twitter` | — |
| 0 | LOW | SAFE | 0 | `xstate` | — |
| 0 | LOW | SAFE | 0 | `xyflow` | — |
| 0 | LOW | CAUTION | 0 | `yann-lecun` | — |
| 0 | LOW | SAFE | 0 | `yann-lecun-debate` | — |
| 0 | LOW | SAFE | 0 | `yann-lecun-filosofia` | — |
| 0 | LOW | CAUTION | 0 | `yann-lecun-tecnico` | — |
| 0 | LOW | SAFE | 0 | `yeet` | — |
| 0 | LOW | SAFE | 0 | `yes-md` | — |
| 0 | LOW | SAFE | 0 | `youtube-automation` | — |
| 0 | LOW | SAFE | 0 | `youtube-marketing` | — |
| 0 | LOW | SAFE | 0 | `youtube-seo-optimizer` | — |
| 0 | LOW | SAFE | 0 | `youtube-shorts-originality-firstframe-audit` | — |
| 0 | LOW | SAFE | 0 | `youtube-transcript-skills` | — |
| 0 | LOW | SAFE | 0 | `ypipe-open-medical-reasoning` | — |
| 0 | LOW | SAFE | 0 | `yt-dlp` | — |
| 0 | LOW | SAFE | 0 | `yup` | — |
| 0 | LOW | SAFE | 0 | `zambo` | — |
| 0 | LOW | SAFE | 0 | `zapier-make-patterns` | — |
| 0 | LOW | SAFE | 0 | `zarr-python` | — |
| 0 | LOW | SAFE | 0 | `zendesk-automation` | — |
| 0 | LOW | SAFE | 0 | `zenml` | — |
| 0 | LOW | SAFE | 0 | `zero-hallucination-coder` | — |
| 0 | LOW | SAFE | 0 | `zeroize-audit` | — |
| 0 | LOW | SAFE | 0 | `zig` | — |
| 0 | LOW | SAFE | 0 | `zinc-database` | — |
| 0 | LOW | SAFE | 0 | `zipai-optimizer` | — |
| 0 | LOW | SAFE | 0 | `zk-proof-verification-pipeline` | — |
| 0 | LOW | CAUTION | 0 | `zod` | — |
| 0 | LOW | SAFE | 0 | `zod-validation-expert` | — |
| 0 | LOW | SAFE | 0 | `zoho-crm-automation` | — |
| 0 | LOW | SAFE | 0 | `zoom-automation` | — |
| 0 | LOW | CAUTION | 0 | `zustand` | — |
| 0 | LOW | SAFE | 0 | `zustand-store-ts` | — |

## High / Critical skills

- `007` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×26, AR3×5, P1×4, P6×3, YR4×3
- `2slides-ppt-generator` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=TT3×7, PE3×6, E1×5, SC1×3, SC4×3
- `agent-evals` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×4, P6×3, P1×2, PE3, YR4
- `agent-harness` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×4, AE1×3, MP1×3, TM1×2, AST4
- `agent-sandbox` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×4, AS1×2, AR3, PE4, RP1
- `ai-agent-security` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=AE1×10, PE3×7, PE2×6, TM2×4, TM1×3
- `ai-red-teaming` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AR3, P1, P6, P7, PE3
- `ai-security` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AR3×11, MP3×5, P1×4, P6×3, YR4×3
- `apple-container` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×12, AE1×4, PE3×3, RP1×2, E1
- `attack-chain` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×5, YR4×5, PE3×4, YR1×4, RA2×2
- `autoskill` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=LP1×2, TT3×2, E1, PE2
- `aws-penetration-testing` — score=100, severity=CRITICAL, max_issue=HIGH, rules=SSRF1×8, PE2×2, E5, EA2, PE1
- `azure-app-onboard` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×6, AE1×5, PE3×5, RP1×2, TM1×2
- `azure-deploy` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×20, EA2×6, AE1×4, E1, RA1
- `azure-kubernetes` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×22, TM4×4, EA2×3, PE2×2, TM1×2
- `azure-prepare` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×47, TM3×8, RP1×5, E1×2, EA1
- `azure-upgrade` — score=100, severity=CRITICAL, max_issue=HIGH, rules=P2×4, EA2×3, AE1×2, AST4×2, PE3×2
- `biomni` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×7, AST4×4, MP3×2, EA2, LP3
- `bleu` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×5, AE1×3, AS1×2, RP1×2, AR3
- `book-to-skill` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM3×10, AST4×4, TM1×4, AST3, EA2
- `boring-marketing-site-audit` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=TT3×2, E1, LP3
- `brenda-database` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×6, AE4×3, AE1×2, LP3, P5
- `browse` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×97, RA2×39, P1×20, TM1×14, E1×13
- `bug-bounty` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=SSRF1×7, RP1×6, E1×4, EA2×4, YR4×3
- `build-mcpb` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×8, AE1×4, EA2, PE3, TM1
- `careful` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM1×39, TM2×5, EA2, PE2, PE3
- `cinetic` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×16, E1×10, PE3×5, TM1×4, EA2×2
- `ck` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, AS1, EA2, LP3, MP3
- `claude-automation-recommender` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×6, EA5×2, RP1×2, AE1, EA2
- `claude-code` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×3, EA5×2, RP1×2, AS1, AS2
- `claude-code-expert` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AS1×7, EA5×5, PE2, SC2, TM1
- `cloud-penetration-testing` — score=100, severity=CRITICAL, max_issue=HIGH, rules=SSRF1×14, PE3×6, E5×3, PE2×3, TM2×2
- `cloudflare-deploy` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×238, E1×171, PE3×17, SSRF2×9, EA2×6
- `cloudflare-security-audit` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM3×4, EA2×2, AE1, P1, PE1
- `cloudflare-zero-trust` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×7, E1×6, TM2×3, PE3×2, RP1×2
- `codex-agents` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AS1×5, EA5×2, RA2×2, TT2×2, AE1
- `coding-agent-rollout` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×6, AS1×3, TM1×3, AST4×2, E1
- `comfyui-gateway` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×22, RP1×14, E1×10, TM3×8, PE2×4
- `command-development` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AS1×17, TM1×6, AE1×4, P2, RA1
- `competitor-analysis` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×5, TM1×3, AS1, LP1, TM2
- `computer-use-agents` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×17, RP1×3, TM1×3, AR1, E1
- `connect-observability` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=EA2×7, AST4×2, PE3×2, AR3, E2
- `container-security-hardening` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×10, TM1×5, PE2×3, PE5×2, AR2
- `continuous-learning-v2` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TT2×9, AS1×6, EA2×6, AST4×3, TM2×3
- `conversion-tracking` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AR2×5, PE3×4, E1×2, EA2×2, LP3
- `declarative-agent-developer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×102, EA2×6, PE3×5, AE1×4, E1×3
- `demo` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM1×4, AE1×2, PE3×2, PE5×2, TM2×2
- `design-how-build-design-system` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×4, AE1×3, E1×3, AS3×2, AR2
- `design-how-make-font` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×3, AST4×2, TT2×2, AE1, LP3
- `devops-iac-engineer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×13, AE1×4, EA2×2, TM1×2, AST4
- `diary` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TT2×3, AST4×2, EA2×2, AST7, E1
- `docker-development` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM1×10, PE3×3, PE4×2, LP3, OH3
- `ecl-harness-engineer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×7, RP1×7, TM1×5, AE1×2, EA2×2
- `embedded-agents-agent-sdk` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×4, AS2×3, EA2×2, AE1, E4
- `embedded-agents-messages-api` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×9, AS2×5, AE1×4, AS3, E4
- `entra-app-registration` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×24, PE1×7, AE1×4, P6×2, EA2
- `environment-setup-guide` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×12, PE3×8, TM3×3, RA2×2, E1
- `error-resolver` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×15, RP1×14, E1×7, PE3×5, TM1×5
- `ethical-hacking-methodology` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=YR4×3, PE3×2, PE2, YR1
- `fact-check-x-unified` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=AST4×13, E2×7, LP3, TT1, TT2
- `falco` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×6, PE2×5, YR3×2, PE4, PE5
- `fine-tuning-axolotl` — score=100, severity=CRITICAL, max_issue=HIGH, rules=OH3×4, EA3×2, MP2×2, MP3×2, TM2×2
- `fine-tuning-unsloth` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM2×34, SC2×30, PE2×23, RP1×17, P9×11
- `gemini-agents` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=AST4×5, TT2×4, AS1×2, E2×2, EA2
- `gemini-omni-flash-api` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=AST4×7, AS3, LP3, TT3, TT5
- `git-worktree-manager` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×4, AST4×2, TT5×2, EA2, LP3
- `gpu-server-management` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×31, TM2×5, PE3×4, RP1×2, PE5
- `gstack-upgrade` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RA2×11, TM1×9, TM2×3, AS1×2, EA2×2
- `helm-chart-builder` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×5, PE3×3, TM4×3, PE2×2, LP3
- `heygen-best-practices` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=E1×137, AE1×9, RP1, SSRF2, YR1
- `hook-development` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×6, PE3×3, TM1×2, E1, LP3
- `hugging-face-model-trainer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×9, AST4×4, E5×3, TM2×3, PE1×2
- `hunt-file-upload` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=SSRF1×6, PE3×4, TM1×3, E1, TM2
- `hunt-k8s` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE4×6, E1×5, SC2×5, SSRF1×5, PE5
- `hunt-laravel` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×10, SC2×6, AR3×3, E1×2
- `hunt-llm-ai` — score=100, severity=CRITICAL, max_issue=HIGH, rules=SSRF1×3, EA2×2, P6×2, EA4, P1
- `hunt-rce` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×9, SC2×3, E1, SSRF1, TM4
- `idea-to-blueprint` — score=100, severity=CRITICAL, max_issue=HIGH, rules=P2×24, AE1×4, LP3, OH3, P6
- `imagegen` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×5, EA2×2, AS1, AST7, LP3
- `infographics` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×11, LP1×2, AST4, E1, TT2
- `infrastructure-lambda-labs` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×5, PE2×4, E1×2, E5×2, SC2×2
- `interview-mapper` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AR2×10, EA2×9, AE4×3, AST3×2, P7×2
- `ios-qa` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RA2×3, LP1×2, MP2×2, E1, EA4
- `it-operations` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×7, AE1×4, E5×4, RA2×4, EA2×3
- `kali-linux` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×16, RP1×4, TM2×3, YR4×2, TM1
- `latex-posters` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×12, LP1×2, TT2×2, AST4, E1
- `launch-check` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×8, AST4×3, E2, LP3, P2
- `linux-privilege-escalation` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE2×24, PE3×8, YR1×3, TM2×2, YR4×2
- `literature-review` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×12, E1×10, AST4×3, LP1×2, TT2×2
- `llm-security` — score=100, severity=CRITICAL, max_issue=HIGH, rules=P7×4, AR3×3, P1×3, P2×3, YR4×3
- `loki-mode` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=EA2×19, SC1×19, RP1×16, RA1×12, TM1×11
- `lore` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×6, P1×3, AR3×2, RA1×2, AR2
- `luma-imagegen` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×4, E1, EA2, LP3, TT3
- `macos-spm-app-packaging` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RA2×17, PE3×4, TM1×2, AE1, LP3
- `make-pdf` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×4, LP1×2, PE3×2, TR2×2, AR2
- `mcp-security-evidence-audit` — score=100, severity=CRITICAL, max_issue=HIGH, rules=P1×2, PE3×2, RP1×2, YR4×2, AS2
- `mcp-server-security` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×7, PE3×2, SSRF1×2, TM1×2, E1
- `media-use` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×29, P9×13, E1×12, PE3×12, TM1×5
- `metasploit` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=YR4×3, PE3×2, YR1
- `metasploit-framework` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=YR4×2, P1, PE2, YR1
- `microsoft-foundry` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=E1×26, EA2×24, AE1×9, SC2×5, PE3×4
- `microsoft-foundry/finetuning` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=TT3×3, E1×2, TT2×2, AE1, AST1
- `ml-paper-writing` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA3×6, E1×5, AE1×2, TM2×2, EA2
- `network-101` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×32, TM2×4, TM1×2, YR4×2, RA2
- `new-relic` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×3, TM4×2, PE4, SC2, TM2
- `notebooklm` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×8, AS3×2, EA2×2, RA2×2, SC9×2
- `openai-codex-cli` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA5×5, AS1×2, E2×2, EA2, RP1
- `packer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×11, PE3×4, TM2×4, TM1×3, RA2
- `paper-lookup` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×43, SC2×7, LP1×3, PE3×2, AR2
- `paperclip` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×5, E1×2, EA2, SC2, TM1
- `pentest-tools` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×588, SSRF1×178, E1×145, YR4×59, SC2×36
- `pentest-tools/src-hunter` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×572, SSRF1×175, E1×138, YR4×41, SC2×36
- `pi-agent` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×7, RA2×3, EA2×2, RP1×2, TM1×2
- `plan-design-review` — score=100, severity=CRITICAL, max_issue=HIGH, rules=EA2×6, AE1×2, AS1×2, E1, EA5
- `plugin-structure` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×4, AS3×2, PE3×2, RA1, RA2
- `privilege-escalation-methods` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×18, TM2×3, PE3×2, YR4×2, YR1
- `prompt-injection-defense` — score=100, severity=CRITICAL, max_issue=HIGH, rules=P6×3, P1×2, P7×2, YR4×2, P2
- `rclone-cli` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×94, PE2×65, TM1×25, RA1×19, TM3×17
- `remote-gpu-trainer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RA2×25, PE3×21, PE2×7, AE1×6, AR2×3
- `research-lookup` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=E1×9, TT3×2, AST4, LP3
- `reverse-engineer-marketing` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×13, EA2×8, E1×6, P6×2, LP3
- `reverse-engineering` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RA1×20, YR1×7, AE1×5, PE3×5, YR4×5
- `scientific-schematics` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×13, AE4×2, LP1×2, TT2×2, AST4
- `scientific-slides` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×23, TT2×4, AST4×3, E1×2, LP1×2
- `security-arsenal` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×18, SSRF1×9, E1×3, EA2, YR4
- `security-best-practices` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×18, PE3×5, TM3×4, EA2×3, TM1×3
- `security-compliance` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=YR1×3, E1×2, EA2×2, YR4×2, LP3
- `security-pen-testing` — score=100, severity=CRITICAL, max_issue=HIGH, rules=SSRF1×12, YR4×2, AE1, EA2, LP3
- `senior-frontend` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×6, E1×6, PE3×2, LP3, OH1
- `session-reels` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×10, AE1×3, LP3, MP2
- `setup-gbrain` — score=100, severity=CRITICAL, max_issue=HIGH, rules=TM1×9, PE3×4, E1×2, EA2×2, TR2×2
- `shadcn` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×73, AE1×2, EA2×2, RA1×2, AS1
- `sharp-edges` — score=100, severity=CRITICAL, max_issue=HIGH, rules=P1×2, AR2, EA2, EA4, RA1
- `ship-gate` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×24, AE1×4, EA2×2, EA1, EA4
- `shopify-developer` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=AE1×10, PE3×9, RP1×6, SSRF3×5, OH3
- `shopify-development` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×40, SC1×3, AE1×2, SSRF3×2, AST4
- `skill-comply` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×20, PE3×7, EA4×5, E2×3, AST7×2
- `skill-developer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×16, TM3×8, AS1×6, P3, RA2
- `skill-security-auditor` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×13, EA1×8, AE1×7, PE2×5, P1×3
- `skill-tester` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×4, RA2×2, TM1×2, LP3, PE3
- `skill-validator` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×10, SC2×3, AE1×2, LP3, P9
- `sora` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×4, AST7×2, AS1, EA2, LP3
- `spec` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, PE3×2, RA2×2, TM3×2, EA5
- `speech` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=AST3×2, TT3×2, AS1, AST7, E1
- `supply-chain-attack-recon` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×4, SC2×4, E1×2, RP1, YR1
- `survey-generator` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=EA2×2, E1, LP1, TT3
- `sybil-glm53-offload-setup` — score=100, severity=CRITICAL, max_issue=HIGH, rules=RP1×9, PE2×4, E1×3, AST3×2, PE5×2
- `task-archive` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AE1×3, TM1×2, EA2, LP3, PE3
- `taste-application` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×25, AST3×9, SC4×6, SC1×5, E5×2
- `teams-app-developer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×161, PE3×33, TM3×24, RP1×18, EA2×17
- `telegram` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=E1×23, SC1×12, PE3×9, TT3×5, SC4×4
- `terraform-azure` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE2×5, PE3×4, TM2×4, EA2×2, SC2
- `tlc-implement` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×10, AE1×5, EA2×5, RP1×3, AR2
- `tlc-spec-driven` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×14, RP1×8, AST3×6, EA2×5, AE1×3
- `tlc-spec-lean` — score=100, severity=CRITICAL, max_issue=HIGH, rules=AST4×5, AE1×3, E2, EA2, LP3
- `troubleshoot-observability` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=EA2×8, AR3, AST4, E2, LP3
- `turnstile-spin` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×22, AE1×8, EA2×4, SC2×3, LP3
- `ui-ux-pro-max` — score=100, severity=CRITICAL, max_issue=HIGH, rules=E1×15, EA2×7, PE3×5, RP1×4, OH1×2
- `ui-widget-developer` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×10, RP1×7, AE1×5, OH1×2, RA2×2
- `uspto-database` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=E1×8, TT3×3, LP3
- `varlock` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×12, AS3×2, E2×2, SC2×2, RA2
- `verify-observability-fix` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=EA2×6, AR3, AST4, E2, LP3
- `vulnerability-scanner` — score=100, severity=CRITICAL, max_issue=HIGH, rules=PE3×3, AR3×2, TM3×2, AST4, EA4
- `whatsapp-cloud-api` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×17, SC1×11, AE1×8, SC4×6, E1×4
- `wordpress-penetration-testing` — score=100, severity=CRITICAL, max_issue=CRITICAL, rules=E1×2, YR2×2, YR4×2, P1, YR1
- `dockurr-windows` — score=99, severity=CRITICAL, max_issue=HIGH, rules=PE2×4, TM1×2, TM2×2, PE5, TM4
- `fictiv` — score=99, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, E4×2, PE1×2, LP3, P6
- `guardrail-hooks` — score=99, severity=CRITICAL, max_issue=HIGH, rules=AE1×3, AS1×3, AST4, E2, LP3
- `hypogenic` — score=99, severity=CRITICAL, max_issue=HIGH, rules=E1×5, PE3×2, AST10, EA2, LP1
- `protocolsio-integration` — score=99, severity=CRITICAL, max_issue=HIGH, rules=PE3×9, LP1×3, E1, TM1
- `active-directory-attacks` — score=98, severity=CRITICAL, max_issue=HIGH, rules=TM1×2, YR1×2, YR4×2, EA2, PE2
- `agenthub` — score=98, severity=CRITICAL, max_issue=HIGH, rules=AST4×7, AS3×5, TM1×2, LP3, RA1
- `azure-appservice-deploy` — score=98, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, EA2×2, PE3×2, RA2, TM2
- `boring-marketing-creative` — score=98, severity=CRITICAL, max_issue=HIGH, rules=E1×5, EA2×4, PE3×4, RP1×4, LP3
- `feature-tracking` — score=98, severity=CRITICAL, max_issue=HIGH, rules=P1×2, AR3, RA1, YR4
- `rag-qdrant` — score=98, severity=CRITICAL, max_issue=HIGH, rules=RP1×4, E1×2, AE1, EA2, OH1
- `claude-agents` — score=97, severity=CRITICAL, max_issue=HIGH, rules=AST4×2, TT2×2, AS2, E2, EA5
- `mcp-builder` — score=97, severity=CRITICAL, max_issue=HIGH, rules=AE1×6, E1×2, SC1×2, SC4×2, EA1
- `review` — score=97, severity=CRITICAL, max_issue=HIGH, rules=RA2×4, EA5×2, TM2×2, AE1
- `safety-alignment-nemo-guardrails` — score=97, severity=CRITICAL, max_issue=CRITICAL, rules=P1×2, P5, YR4
- `senior-backend` — score=97, severity=CRITICAL, max_issue=HIGH, rules=E1×19, EA2×4, AE1×2, LP3, RP1
- `shopify-firebase-app` — score=97, severity=CRITICAL, max_issue=HIGH, rules=PE3×8, RP1×3, AE1×2, P2
- `supabase-production` — score=97, severity=CRITICAL, max_issue=HIGH, rules=RP1×15, EA2×4, AS2×2, PE3, TM1
- `azure-compute` — score=96, severity=CRITICAL, max_issue=HIGH, rules=PE3×18, EA2×3, AE1, TM1
- `hunt-xxe` — score=96, severity=CRITICAL, max_issue=HIGH, rules=PE3×21, SSRF1×4, E1, YR4
- `manage-skills` — score=96, severity=CRITICAL, max_issue=HIGH, rules=AS3×11, AS1×5, RA2×3, TM1×2
- `stock-analysis` — score=96, severity=CRITICAL, max_issue=HIGH, rules=AR2×10, AE4×6, EA2×6, AST7, LP3
- `cline-pilot` — score=95, severity=CRITICAL, max_issue=HIGH, rules=EA2×4, RA2×4, TM1×3, AST4×2, RP1×2
- `startup-it-troubleshooting` — score=95, severity=CRITICAL, max_issue=HIGH, rules=PE2×32, TM2×14, E1×2, SC2, TM1
- `ecc-contribution-review` — score=94, severity=CRITICAL, max_issue=HIGH, rules=MP2×11, AS3×9, AST3×6, AST4×2, AR3
- `mac-maintenance` — score=94, severity=CRITICAL, max_issue=HIGH, rules=RA2×28, AST4×14, EA3×2, PE3×2, AST5
- `markdown-mermaid-writing` — score=94, severity=CRITICAL, max_issue=HIGH, rules=RP1×4, PE3×3, AE1×2, P9×2, RA2
- `netdata` — score=94, severity=CRITICAL, max_issue=HIGH, rules=SC2×3, PE5×2, E1, PE4
- `ssh-penetration-testing` — score=94, severity=CRITICAL, max_issue=HIGH, rules=PE3×9, E1, E3, PE2, YR1
- `trtc-ai-realtime-interpreter` — score=94, severity=CRITICAL, max_issue=HIGH, rules=PE3×16, TM1×6, E1×2, RA2×2, AE1
- `3x-ui` — score=93, severity=CRITICAL, max_issue=HIGH, rules=PE2×12, E1×2, TM2×2, PE5, SC2
- `azure-vms` — score=93, severity=CRITICAL, max_issue=HIGH, rules=PE2×2, PE3×2, RA2, SC2, TM2
- `file-path-traversal` — score=93, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×35, E1, PE2, YR2
- `last30days` — score=93, severity=CRITICAL, max_issue=HIGH, rules=PE3×16, E1×4, RA2×2, EA4, LP3
- `stageshow` — score=93, severity=CRITICAL, max_issue=HIGH, rules=SC1×8, EA3×2, AE1, LP3, MP2
- `tailscale` — score=93, severity=CRITICAL, max_issue=HIGH, rules=PE2×23, PE3×6, TM2×5, E1×4, RA2
- `caddy` — score=92, severity=CRITICAL, max_issue=HIGH, rules=PE2×13, PE3×6, TM2×4, E1×2, RP1
- `design-shotgun` — score=92, severity=CRITICAL, max_issue=HIGH, rules=AE1, AR1, E1, EA5, TM1
- `fastmcp-server` — score=92, severity=CRITICAL, max_issue=HIGH, rules=PE3×14, EA2×10, P6×2, RP1×2, E1
- `mcp-security-check` — score=92, severity=CRITICAL, max_issue=HIGH, rules=YR4×2, AS2, P1, TM1
- `mise` — score=92, severity=CRITICAL, max_issue=HIGH, rules=PE2×7, TM2×4, RA1, TM3, YR1
- `sybil-inference-optimisation` — score=92, severity=CRITICAL, max_issue=HIGH, rules=RA2×5, AST4×4, TT2×3, TT4×2, LP3
- `agents-generator` — score=91, severity=CRITICAL, max_issue=HIGH, rules=RP1×7, AE1×2, AR2, MP3
- `audit-skills` — score=91, severity=CRITICAL, max_issue=HIGH, rules=TM1×3, RA2×2, SC2, YR1
- `independent-review` — score=91, severity=CRITICAL, max_issue=HIGH, rules=AST4×9, E2×5, RA2×2, LP3, PE3
- `vercel-optimize` — score=91, severity=CRITICAL, max_issue=HIGH, rules=AE1×12, EA2×3, LP3, P6
- `flight-deck` — score=90, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, MP3×2, EA5
- `gcp-cloud-run` — score=90, severity=CRITICAL, max_issue=HIGH, rules=TM1×2, AR1, E1, PE2, RA2
- `huggingface-tool-builder` — score=90, severity=CRITICAL, max_issue=CRITICAL, rules=AE1, LP3, TT3
- `skill-retro` — score=90, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, AS3, AST4, LP3, PE3
- `azure-validate` — score=89, severity=CRITICAL, max_issue=HIGH, rules=PE3×19, AE1×2, RA1
- `bun-development` — score=89, severity=CRITICAL, max_issue=HIGH, rules=PE3×2, SC2×2, TM2×2, RP1
- `postgresql-cli` — score=89, severity=CRITICAL, max_issue=HIGH, rules=P9×17, AE1×2, PE2×2, EA2, OH1
- `safety-alignment-llamaguard` — score=89, severity=CRITICAL, max_issue=CRITICAL, rules=P5×3, E1
- `super-code` — score=89, severity=CRITICAL, max_issue=HIGH, rules=AE1×4, TM1×3, EA2
- `vibecode-production-qa-validator` — score=89, severity=CRITICAL, max_issue=HIGH, rules=RP1×9, SC2×2, TM2×2, PE3
- `web-scraper` — score=89, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, AR1, EA2, PE1, SC2
- `aks-network-capture` — score=88, severity=CRITICAL, max_issue=HIGH, rules=TM4×8, TM1×6, LP3, RA2
- `aks-troubleshooting` — score=88, severity=CRITICAL, max_issue=HIGH, rules=AE1×4, PE3×2, LP3, TM1
- `denario` — score=88, severity=CRITICAL, max_issue=HIGH, rules=PE3×8, RP1×8, PE2, SC2, TM2
- `devops-deploy` — score=88, severity=CRITICAL, max_issue=CRITICAL, rules=E1×2, EA2×2, TM1×2, YR1
- `electron-drive-skill` — score=88, severity=CRITICAL, max_issue=HIGH, rules=AE1×3, TM3×2, EA1, LP3, PE3
- `readme` — score=88, severity=CRITICAL, max_issue=HIGH, rules=PE3×3, PE2×2, TM1×2, EA2, RP1
- `skill-installer` — score=88, severity=CRITICAL, max_issue=HIGH, rules=PE3×8, AST4, LP3, RA1, SC1
- `workflow-builder` — score=88, severity=CRITICAL, max_issue=HIGH, rules=AE1×3, EA2, LP3, TM1
- `hig-patterns` — score=87, severity=CRITICAL, max_issue=HIGH, rules=EA2×3, RA2×2, AE1, AR2, EA3
- `alphafold-database` — score=86, severity=CRITICAL, max_issue=HIGH, rules=E5, SC2, TM1, TM2, YR4
- `gateguard` — score=86, severity=CRITICAL, max_issue=HIGH, rules=TM1×3, AE1×2, PE3
- `gitops-workflow` — score=86, severity=CRITICAL, max_issue=HIGH, rules=PE3×3, EA2, PE2, SC2, TM2
- `google-workspace-cli` — score=86, severity=CRITICAL, max_issue=HIGH, rules=PE3×29, AST4×7, RP1×3, PE2×2, RA2×2
- `office-hours` — score=86, severity=CRITICAL, max_issue=HIGH, rules=AE1×4, EA2×4, E1, EA5
- `plan-ceo-review` — score=86, severity=CRITICAL, max_issue=HIGH, rules=EA2×12, EA3×5, AE1×3, EA5
- `tlc-plan` — score=86, severity=CRITICAL, max_issue=HIGH, rules=AST4×3, AE1, E2, EA2, LP3
- `claude-in-chrome-troubleshooting` — score=85, severity=CRITICAL, max_issue=HIGH, rules=AS1×3, TM1×3, RA2
- `cloudflare` — score=85, severity=CRITICAL, max_issue=HIGH, rules=E1×124, RP1×32, PE3×8, EA2×3, EA4
- `diffdock` — score=85, severity=CRITICAL, max_issue=HIGH, rules=RP1×4, AST3, AST7, EA2, SC3
- `expo-data-fetching` — score=85, severity=CRITICAL, max_issue=HIGH, rules=PE3×8, E1×7, AE1×2, RP1×2
- `marketing-loops` — score=85, severity=CRITICAL, max_issue=HIGH, rules=EA2×3, EA4×3, AE1×2, AR2
- `openclaw-local-mac-mini` — score=85, severity=CRITICAL, max_issue=HIGH, rules=PE2×29, RA2×17, PE3×10, TM3×2, E1
- `trtc-ai-service` — score=85, severity=CRITICAL, max_issue=HIGH, rules=PE3×12, RA2×8, E1×4, EA2×4, AE1
- `incident-response` — score=84, severity=CRITICAL, max_issue=HIGH, rules=E5×4, PE3×3, RA2, YR1, YR4
- `mcp-server` — score=84, severity=CRITICAL, max_issue=HIGH, rules=AE1×6, PE3×3, RP1×2
- `plan-devex-review` — score=84, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, EA5, PE3, RP1
- `setup-browser-cookies` — score=84, severity=CRITICAL, max_issue=HIGH, rules=AS1×2, AS3×2, EA5, PE3
- `story-lifecycle` — score=84, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, LP3, P1, YR4
- `cicd-automation-workflow-automate` — score=83, severity=CRITICAL, max_issue=HIGH, rules=PE3×8, RP1×3, AE1×2, EA2
- `conductor-manage` — score=83, severity=CRITICAL, max_issue=HIGH, rules=RA2×3, AE1×2, TM1×2
- `graphrag` — score=83, severity=CRITICAL, max_issue=HIGH, rules=PE3×2, TM1×2, TM3×2, EA5
- `minicut-film-studio` — score=83, severity=CRITICAL, max_issue=HIGH, rules=RA1×3, AS1, TM1
- `okta-attack` — score=83, severity=CRITICAL, max_issue=HIGH, rules=E1×3, SC2×2, YR1, YR4
- `continue-dev` — score=82, severity=CRITICAL, max_issue=HIGH, rules=AS1×3, PE3×2, EA2, RA2, RP1
- `gitlab-ci` — score=82, severity=CRITICAL, max_issue=HIGH, rules=PE2×3, E5, PE4, SC2, TM2
- `hivemind` — score=82, severity=CRITICAL, max_issue=HIGH, rules=AE1×6, AR2, EA3, EA4, LP3
- `hunt-cicd` — score=82, severity=CRITICAL, max_issue=HIGH, rules=PE3×4, E2×2, RP1, SSRF1
- `john-the-ripper` — score=82, severity=CRITICAL, max_issue=HIGH, rules=PE3×5, PE2×2, TM1, YR4
- `make-me-an-expert` — score=82, severity=CRITICAL, max_issue=HIGH, rules=AS3×4, AE1, AR2, AST4, LP3
- `azure-kubernetes/azure-kubernetes-app-deploy` — score=81, severity=CRITICAL, max_issue=HIGH, rules=TM4×4, TM1×2, TM2×2, PE2, PE3
- `codex` — score=81, severity=CRITICAL, max_issue=HIGH, rules=AS1×2, AE1, EA5
- `consul` — score=81, severity=CRITICAL, max_issue=HIGH, rules=PE2×4, PE3×4, TM2×3, E1
- `distributed-debugging-debug-trace` — score=81, severity=CRITICAL, max_issue=HIGH, rules=AE1×2, AR3, P1, TM3
- `hunt-lfi` — score=81, severity=CRITICAL, max_issue=CRITICAL, rules=PE3×24, YR2
- `platform-engineering` — score=81, severity=CRITICAL, max_issue=HIGH, rules=AE1×8, PE3×2, E1, RP1
- `benchmark-models` — score=80, severity=HIGH, max_issue=HIGH, rules=AS1×2, PE3×2, EA5
- `dask` — score=80, severity=HIGH, max_issue=HIGH, rules=AE1×2, PE3×2, MP3
- `hunt-nextjs` — score=80, severity=HIGH, max_issue=HIGH, rules=PE3×3, E1×2, SC2, SSRF1
- `skill-audit` — score=80, severity=HIGH, max_issue=HIGH, rules=P1×2, PE3×2, YR4
- `e2e` — score=79, severity=HIGH, max_issue=HIGH, rules=RP1×80, AE1×3, PE3×2
- `eas-simulator` — score=79, severity=HIGH, max_issue=HIGH, rules=RP1×101, AS2×2, PE3×2, RA2
- `mobile-design` — score=79, severity=HIGH, max_issue=HIGH, rules=PE3×10, LP3, MP2, MP3, RA2
- `ssh` — score=79, severity=HIGH, max_issue=HIGH, rules=PE2×6, PE3×6, TM2×2
- `android-dev` — score=78, severity=HIGH, max_issue=HIGH, rules=PE3×5, AE1×2, RP1×2
- `boring-marketing-start-here` — score=78, severity=HIGH, max_issue=HIGH, rules=PE3×9, EA2×2, AE1, LP3
- `design-consultation` — score=78, severity=HIGH, max_issue=HIGH, rules=E1×3, EA2×2, AE1, EA5, OH3
- `design-qa` — score=78, severity=HIGH, max_issue=HIGH, rules=AE1×2, AR2×2, RP1×2, LP3
- `firmware-pentest` — score=78, severity=HIGH, max_issue=HIGH, rules=PE2×29, TM2×4, YR4×3
- `prompt-engineering-outlines` — score=78, severity=HIGH, max_issue=HIGH, rules=AE1×2, MP3, P6
- `ai-audiobook-narration` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-headshot-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-image-generation-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-image-realism` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-logo-maker` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-multilingual-dubbing` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-photo-restyler` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-podcast-voiceover` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `ai-storyboard-generator` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `beatra` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `cellprofiler` — score=77, severity=HIGH, max_issue=HIGH, rules=AR2×2, RA1×2, AST4, LP3
- `ecommerce-listing-image-set` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `hunt-springboot` — score=77, severity=HIGH, max_issue=HIGH, rules=SC2×8, E1×2, YR2×2
- `music-generation-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `onboard` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×7, AE1×5
- `paper-research` — score=77, severity=HIGH, max_issue=HIGH, rules=E1×5, AE1×2, LP3, PE3
- `poster-design-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `product-photo-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `suno-lyrics-to-song` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `systematic-debugging` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×2, AE1, E4, EA4
- `talking-avatar-video` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `viral-video-teardown-remake` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `voice-cloning-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `voiceover-narration-studio` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `wechat-cover-maker` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `zhongcao-cover-maker` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `zhongcao-note-copywriter` — score=77, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA1×3, E1×2
- `agent-evaluation` — score=76, severity=HIGH, max_issue=HIGH, rules=P1×2, AE4, P6, YR4
- `dokku` — score=76, severity=HIGH, max_issue=HIGH, rules=PE2×20, PE3×4, TM2×2
- `generate-image` — score=76, severity=HIGH, max_issue=HIGH, rules=PE3×5, LP1×2, E1
- `letsencrypt` — score=76, severity=HIGH, max_issue=HIGH, rules=PE2×21, PE3, PE4, RA2, TM2
- `perl-security` — score=76, severity=HIGH, max_issue=HIGH, rules=TM1×4, TM2, YR1
- `security-and-hardening` — score=76, severity=HIGH, max_issue=HIGH, rules=PE3×5, EA1, SSRF1, YR4
- `taste-distillation` — score=76, severity=HIGH, max_issue=HIGH, rules=AST4×7, SC1×4, SC4×3, AR2, AST3
- `hig-technologies` — score=75, severity=HIGH, max_issue=HIGH, rules=EA2×6, P6×3, AE1
- `inference-serving-sglang` — score=75, severity=HIGH, max_issue=HIGH, rules=RP1×3, E1×2, P6, SC10, SSRF2
- `liepin-jobs` — score=75, severity=HIGH, max_issue=HIGH, rules=AS1×2, AS2×2, EA2
- `nomad` — score=75, severity=HIGH, max_issue=HIGH, rules=PE2×5, PE3×4, TM2×3
- `open-webui` — score=75, severity=HIGH, max_issue=HIGH, rules=E1×8, RP1×4, PE3×2, PE5, TM3
- `second-deposit-igaming` — score=75, severity=HIGH, max_issue=HIGH, rules=AE4×6, RA2×2, TT2×2, AST7, E1
- `angular-developer` — score=74, severity=HIGH, max_issue=HIGH, rules=RP1×3, AE1×2, EA2×2, P4, RA2
- `api-design-reviewer` — score=74, severity=HIGH, max_issue=HIGH, rules=AE1×2, TM1×2, LP3
- `azure-diagnostics` — score=74, severity=HIGH, max_issue=HIGH, rules=EA2, LP3, PE2, PE3, TM2
- `cloud-iam-deep` — score=74, severity=HIGH, max_issue=HIGH, rules=SSRF1×9, PE3, YR4
- `prompt-engineer-toolkit` — score=74, severity=HIGH, max_issue=CRITICAL, rules=AST4, LP3, TT5
- `agent-instructions` — score=73, severity=HIGH, max_issue=HIGH, rules=AE1×2, EA2, LP3, MP3
- `crowdsec` — score=73, severity=HIGH, max_issue=HIGH, rules=PE2×30, PE3×6, TM2×5
- `evaluation-nemo-evaluator` — score=73, severity=HIGH, max_issue=HIGH, rules=PE2×3, PE3×2, E1, P1
- `post-quantum-cryptography-check` — score=73, severity=HIGH, max_issue=CRITICAL, rules=E1, LP3, TT3
- `timesfm-forecasting` — score=73, severity=HIGH, max_issue=HIGH, rules=AST4×2, EA4, LP1, TM1
- `aws-cli` — score=72, severity=HIGH, max_issue=HIGH, rules=E5×5, PE2×2, E1, PE3, RA1
- `bifrost` — score=72, severity=HIGH, max_issue=HIGH, rules=AS1×2, E1×2, PE3×2, TM3
- `dnanexus-integration` — score=72, severity=HIGH, max_issue=HIGH, rules=AE1×3, AST7×3, E1, EA2, EA3
- `expo-brownfield` — score=72, severity=HIGH, max_issue=HIGH, rules=RP1×21, TM1×3, PE2×2, RA2×2
- `hyperframes-cli` — score=72, severity=HIGH, max_issue=HIGH, rules=AE1, EA2, PE3, TM1
- `marketing-plan` — score=72, severity=HIGH, max_issue=HIGH, rules=AE4×4, AR1, AS3, EA2, RA1
- `tilda` — score=72, severity=HIGH, max_issue=CRITICAL, rules=E1×4, YR1, YR4
- `datalad` — score=71, severity=HIGH, max_issue=HIGH, rules=TM1×3, AR2, PE3
- `ui-diff` — score=71, severity=HIGH, max_issue=HIGH, rules=SC1×10, RP1×5, PE3×4, AE4, EA2
- `arm-templates` — score=70, severity=HIGH, max_issue=HIGH, rules=PE2, PE3, SC2, TM2
- `autoresearch-agent` — score=70, severity=HIGH, max_issue=HIGH, rules=AST4×6, TM1×3, EA4, LP3
- `beatra-ai-video-studio` — score=70, severity=HIGH, max_issue=HIGH, rules=RA1×8, PE3×3
- `hf-cli` — score=70, severity=HIGH, max_issue=HIGH, rules=PE3×4, SC2, TM1
- `k6-load-testing` — score=70, severity=HIGH, max_issue=HIGH, rules=E1×12, PE3×6, PE2×5, TM2
- `pentest-commands` — score=70, severity=HIGH, max_issue=CRITICAL, rules=YR4×2, YR1
- `playwright-skill` — score=70, severity=HIGH, max_issue=HIGH, rules=RP1×13, AE1×6, EA3, LP3, SC1
- `readme-polish` — score=70, severity=HIGH, max_issue=HIGH, rules=AE1×3, LP3, YR4
- `senior-qa` — score=70, severity=HIGH, max_issue=HIGH, rules=RP1×20, AE1×3, E1×2, LP3
- `wp-acf-to-blocks` — score=70, severity=HIGH, max_issue=HIGH, rules=AE1×3, P2×2
- `boring-marketing-meta-ads` — score=69, severity=HIGH, max_issue=HIGH, rules=AE1×2, EA2, LP3, PE3
- `drawio-diagrams` — score=69, severity=HIGH, max_issue=HIGH, rules=AST4×6, TT2×6, AST7×5, AR2, LP3
- `hunt-ssrf` — score=69, severity=HIGH, max_issue=HIGH, rules=SSRF1×25, PE3×2, E1
- `lab-hardware-cad` — score=69, severity=HIGH, max_issue=HIGH, rules=AE1×7, AST3×2, AE4, AST7
- `mdm-device-management` — score=69, severity=HIGH, max_issue=HIGH, rules=RA2×14, PE2×12, AE1×6
- `render-deploy` — score=69, severity=HIGH, max_issue=HIGH, rules=EA2×8, AE1, AS2, RP1, SC2
- `senior-prompt-engineer` — score=69, severity=HIGH, max_issue=HIGH, rules=AE1, AE4, EA5, LP3
- `ai-product` — score=68, severity=HIGH, max_issue=HIGH, rules=EA2, P1, P6, YR4
- `auth-implementation-patterns` — score=68, severity=HIGH, max_issue=HIGH, rules=PE3×3, AE1×2
- `azure-kubernetes/azure-kubernetes-automatic-readiness` — score=68, severity=HIGH, max_issue=HIGH, rules=PE3×21, EA2×2, PE2, PE4
- `backup-recovery` — score=68, severity=HIGH, max_issue=HIGH, rules=PE3×24, TM1×2, RA2
- `chatgpt-plugin` — score=68, severity=HIGH, max_issue=HIGH, rules=AS2, EA1, LP3, PE3, RP1
- `comfyui` — score=68, severity=HIGH, max_issue=HIGH, rules=E1×2, SC2×2, SC10
- `design-how-make-logo` — score=68, severity=HIGH, max_issue=HIGH, rules=E1×4, AE1, AST4, LP3, RP1
- `epic-design` — score=68, severity=HIGH, max_issue=HIGH, rules=AE1×7, LP3, P2
- `gemini-cli` — score=68, severity=HIGH, max_issue=HIGH, rules=RP1×3, AS1×2, EA5
- `go-rod-master` — score=68, severity=HIGH, max_issue=HIGH, rules=AE1×3, LP3, PE3
- `movie-coupon` — score=68, severity=HIGH, max_issue=HIGH, rules=PE3×2, AE1, EA3, LP3
- `neon-functions` — score=68, severity=HIGH, max_issue=HIGH, rules=AE1×3, PE3, RP1
- `react-dev` — score=68, severity=HIGH, max_issue=HIGH, rules=AE1×12, E1, MP3
- `remotion-video-creation` — score=68, severity=HIGH, max_issue=HIGH, rules=RP1×12, AE1×3, E1, EA4
- `dependency-auditor` — score=67, severity=HIGH, max_issue=CRITICAL, rules=SC4×20, LP3
- `ebpf-observability` — score=67, severity=HIGH, max_issue=HIGH, rules=PE2×36, PE3×2, E1, SSRF1
- `env-secrets-manager` — score=67, severity=HIGH, max_issue=HIGH, rules=PE3×8, TM1×2, E1, LP3
- `hugging-face-jobs` — score=67, severity=HIGH, max_issue=MEDIUM, rules=E5×11, E1×4, PE1×4, EA2×2, EA1
- `mcp-integration` — score=67, severity=HIGH, max_issue=HIGH, rules=E1×13, EA1×2, PE3×2, P1, RP1
- `ollama-stack` — score=67, severity=HIGH, max_issue=HIGH, rules=PE2×4, SC2×2, E1, RA2, TM1
- `pw` — score=67, severity=HIGH, max_issue=HIGH, rules=RP1×6, AE1×2, PE3
- `goose` — score=66, severity=HIGH, max_issue=HIGH, rules=PE3×2, RP1×2, EA2, EA5
- `improve-animations` — score=66, severity=HIGH, max_issue=HIGH, rules=P2×4, P1, YR4
- `landing-report` — score=66, severity=HIGH, max_issue=HIGH, rules=TM1×4, EA5, TR2
- `memory-engineering` — score=66, severity=HIGH, max_issue=HIGH, rules=AE1×2, E1×2, LP3, MP2
- `monte-carlo-push-ingestion` — score=66, severity=HIGH, max_issue=HIGH, rules=AST7×29, E1×13, PE3×2, LP3, SC2
- `port` — score=66, severity=HIGH, max_issue=HIGH, rules=AE1×4, EA5
- `secrets-vault-manager` — score=66, severity=HIGH, max_issue=HIGH, rules=PE3×4, AE1, LP3
- `senior-data-engineer` — score=66, severity=HIGH, max_issue=HIGH, rules=AST6×3, E1×3, E5×2, AE1, LP3
- `boring-marketing-find-local-clients` — score=65, severity=HIGH, max_issue=CRITICAL, rules=LP3, TT3
- `claude-api` — score=65, severity=HIGH, max_issue=HIGH, rules=E1×6, E4×3, EA2×2, MP2
- `data-feeds` — score=65, severity=HIGH, max_issue=HIGH, rules=AE1×6, E1×3, LP3
- `fable-safe-prompt` — score=65, severity=HIGH, max_issue=HIGH, rules=AR3, P1, YR4
- `gcp-firestore` — score=65, severity=HIGH, max_issue=HIGH, rules=P1, RA1, YR4
- `google-analytics` — score=65, severity=HIGH, max_issue=HIGH, rules=PE3×4, SC1×3, SC4×2, AE1, LP3
- `label-studio` — score=65, severity=HIGH, max_issue=HIGH, rules=PE3×8, E1×3, SC2
- `movekit` — score=65, severity=HIGH, max_issue=HIGH, rules=RP1×8, AE1×2, E1×2, EA2
- `performance-profiler` — score=65, severity=HIGH, max_issue=HIGH, rules=AE1×2, E1, EA4, LP3, RP1
- `perplexity-search` — score=65, severity=HIGH, max_issue=HIGH, rules=PE3×23, RA2×2, LP3, YR1
- `post-training-openrlhf` — score=65, severity=HIGH, max_issue=HIGH, rules=PE5×3, RP1×3, AE4, PE2
- `skill-creator` — score=65, severity=HIGH, max_issue=HIGH, rules=AS3×3, E3×3, LP3, RA1, RA2
- `videodb` — score=65, severity=HIGH, max_issue=HIGH, rules=LP1×2, PE3×2, RA2
- `anything-llm` — score=64, severity=HIGH, max_issue=HIGH, rules=PE3×6, PE5×2, E1
- `claude-security` — score=64, severity=HIGH, max_issue=HIGH, rules=EA2×3, P4×2, AS1, EA3, PE3
- `gemlatch-delegate` — score=64, severity=HIGH, max_issue=HIGH, rules=AS1×3, AR3, RA2
- `linux-hardening` — score=64, severity=HIGH, max_issue=HIGH, rules=PE3×4, PE2×2, TM3, YR4
- `mac-storage-cleaner` — score=64, severity=HIGH, max_issue=HIGH, rules=TM1×3, RA2×2, LP3, RP1
- `pr-review-expert` — score=64, severity=HIGH, max_issue=HIGH, rules=TM1×3, E1×2, PE3×2
- `rex-claude` — score=64, severity=HIGH, max_issue=HIGH, rules=AS1×2, AE1, RA2
- `scanning-tools` — score=64, severity=HIGH, max_issue=HIGH, rules=PE2×15, RP1×2, YR4×2, TM1
- `typescript-expert` — score=64, severity=HIGH, max_issue=HIGH, rules=RP1×14, TM1×2, AST4, LP3
- `attribution` — score=63, severity=HIGH, max_issue=HIGH, rules=AE1×3, PE3
- `devcontainers-nix` — score=63, severity=HIGH, max_issue=HIGH, rules=TM1×4, RP1×2, SC2, TM2
- `sendblue/textme` — score=63, severity=HIGH, max_issue=HIGH, rules=RA2×3, MP3, PE2, PE3, RP1
- `the-judge` — score=63, severity=HIGH, max_issue=HIGH, rules=P9×3, TM3×3, AR2, AST4, LP3
- `ui-design` — score=63, severity=HIGH, max_issue=HIGH, rules=AE1×3, RP1×3, EA2
- `ui-design-system` — score=63, severity=HIGH, max_issue=HIGH, rules=AE1×4, YR4
- `agents-autogpt` — score=62, severity=HIGH, max_issue=HIGH, rules=PE3×5, PE2×2, SSRF2, TM2
- `bifrost-gateway` — score=62, severity=HIGH, max_issue=HIGH, rules=RP1×5, AS1×2, E1×2, TM3
- `bright-data-best-practices` — score=62, severity=HIGH, max_issue=HIGH, rules=E1×74, AE1×6, EA2
- `ci-audit` — score=62, severity=HIGH, max_issue=HIGH, rules=TM1×4, EA5
- `git-guardrails-claude-code` — score=62, severity=HIGH, max_issue=HIGH, rules=AS1×2, TM1×2
- `home-assistant` — score=62, severity=HIGH, max_issue=HIGH, rules=PE3×4, TM4×2, E1
- `ito-baskets` — score=62, severity=HIGH, max_issue=HIGH, rules=AE1×7, EA2, EA3, LP3
- `linux-shell-scripting` — score=62, severity=HIGH, max_issue=HIGH, rules=PE2×4, RA2×4, PE3, TM1
- `audio-transcriber` — score=61, severity=HIGH, max_issue=MEDIUM, rules=AST4×6, PE2×2, AS3, EA2, LP3
- `git-pr-review` — score=61, severity=HIGH, max_issue=HIGH, rules=P1, P6, YR4
- `hookify-rules` — score=61, severity=HIGH, max_issue=HIGH, rules=TM1×3, PE3×2
- `identity-access-management` — score=61, severity=HIGH, max_issue=HIGH, rules=E1×14, TM1×2, SC2
- `n8n-agents` — score=61, severity=HIGH, max_issue=HIGH, rules=EA2×2, P6×2, AR1
- `nhost` — score=61, severity=HIGH, max_issue=HIGH, rules=RP1×8, PE3×2, SC2
- `pptx` — score=61, severity=HIGH, max_issue=HIGH, rules=AST4×5, PE2×2, AE1, AST7, LP3
- `rsync` — score=61, severity=HIGH, max_issue=HIGH, rules=PE2×4, PE3×4, TM1
- `service-mesh` — score=61, severity=HIGH, max_issue=HIGH, rules=SC2×2, TM1×2
- `social-engineer-toolkit` — score=61, severity=HIGH, max_issue=HIGH, rules=PE2×7, YR4×2, TM2
- `3d-science-shorts` — score=60, severity=HIGH, max_issue=HIGH, rules=AST4×10, LP3, OH3, SSRF2, TM1
- `api-security` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×3, SSRF1×2
- `assess-observability-health` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×2, EA2, LP3, P3
- `azure-ai` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×5, E1×2, LP3, RA2
- `harness-eval` — score=60, severity=HIGH, max_issue=HIGH, rules=AE1×2, EA3×2, AS3, LP3
- `hunt-cloud-misconfig` — score=60, severity=HIGH, max_issue=HIGH, rules=SSRF1×2, E1, E5, PE3
- `hunt-source-leak` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×6, SC2×2
- `lovable-cleanup` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×2, P2, YR4
- `markitdown` — score=60, severity=HIGH, max_issue=HIGH, rules=E1, EA2, LP3, P1, YR4
- `product-design-harness` — score=60, severity=HIGH, max_issue=HIGH, rules=EA3×6, P6×2, EA2, LP3, MP1
- `pufferlib` — score=60, severity=HIGH, max_issue=HIGH, rules=MP3×2, EA2, OH1
- `understand-dashboard` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×4, E1, RA2, TM2
- `wellally-tech` — score=60, severity=HIGH, max_issue=HIGH, rules=PE3×3, E1, P3
- `writing-skills` — score=60, severity=HIGH, max_issue=HIGH, rules=RA1×8, AS3×3, RA2×2
- `activepieces` — score=59, severity=HIGH, max_issue=HIGH, rules=P3×2, RP1×2, PE3
- `bioservices` — score=59, severity=HIGH, max_issue=HIGH, rules=LP1×2, E4
- `cloudflare-email-service` — score=59, severity=HIGH, max_issue=HIGH, rules=E1×9, RP1×7, AE1×2
- `gan-style-harness` — score=59, severity=HIGH, max_issue=HIGH, rules=EA5×4, MP3
- `gepetto` — score=59, severity=HIGH, max_issue=HIGH, rules=EA5×2, E4, RP1
- `m365-agent-evaluator` — score=59, severity=HIGH, max_issue=HIGH, rules=RP1×61, P6×2, PE3
- `trtc-ai-oral-coach` — score=59, severity=HIGH, max_issue=HIGH, rules=PE3×5, E1×4, RA2×4, EA2×2
- `writing-rules` — score=59, severity=HIGH, max_issue=HIGH, rules=TM1×3, PE3×2
- `a11y-audit` — score=58, severity=HIGH, max_issue=HIGH, rules=AE1×5, EA2, LP3
- `ads` — score=58, severity=HIGH, max_issue=HIGH, rules=MP3×3, AR2
- `azure-cloud-migrate` — score=58, severity=HIGH, max_issue=HIGH, rules=RP1×4, P4×2, PE3×2, EA2
- `cf-crawl` — score=58, severity=HIGH, max_issue=HIGH, rules=E1×8, PE3×4, SC2
- `outreachgenie-list-audit` — score=58, severity=HIGH, max_issue=HIGH, rules=AST4×3, E1, LP3, OH1
- `redis-cli` — score=58, severity=HIGH, max_issue=HIGH, rules=PE2×2, AE1, PE3, RP1
- `slideshow` — score=58, severity=HIGH, max_issue=HIGH, rules=RP1×4, AE1, P6
- `tastegate` — score=58, severity=HIGH, max_issue=HIGH, rules=EA3×5, AE1×2, EA2, LP3
- `3proxy` — score=57, severity=HIGH, max_issue=HIGH, rules=PE2×17, PE3×2, TM2
- `azure-app-onboard-prereq` — score=57, severity=HIGH, max_issue=HIGH, rules=RP1×5, EA2, LP3, P6
- `carrier-relationship-management` — score=57, severity=HIGH, max_issue=HIGH, rules=AE1×2, AR2
- `claimable-postgres` — score=57, severity=HIGH, max_issue=HIGH, rules=RP1×4, EA2×3, PE3×3, E1
- `claude-ready` — score=57, severity=HIGH, max_issue=HIGH, rules=AS2×2, EA2, PE3
- `codebase-aware-ui-prompts` — score=57, severity=HIGH, max_issue=HIGH, rules=RP1×4, AE1×2, EA2
- `dotnet-reverse` — score=57, severity=HIGH, max_issue=HIGH, rules=YR4×2, AS2, PE2
- `extract-taste` — score=57, severity=HIGH, max_issue=HIGH, rules=AE1, AS3, LP3, P2
- `ios-redteam-pipeline` — score=57, severity=HIGH, max_issue=HIGH, rules=RA2×18, PE3×6, SC2×2, E1, P4
- `lightweight-charts-react-components` — score=57, severity=HIGH, max_issue=HIGH, rules=AE1×3, AS3×3
- `remotion-to-hyperframes` — score=57, severity=HIGH, max_issue=HIGH, rules=RP1×13, SC1×9, SC4×6, AE1, E1
- `security-compliance-compliance-check` — score=57, severity=HIGH, max_issue=HIGH, rules=AE1×2, YR4
- `spec-driven-workflow` — score=57, severity=HIGH, max_issue=HIGH, rules=PE3×6, EA2×2, LP3, TT2
- `design-mirror` — score=56, severity=HIGH, max_issue=HIGH, rules=E1×4, TM1×2, LP3
- `entra-agent-id` — score=56, severity=HIGH, max_issue=HIGH, rules=E1×8, AE1×3
- `foundry-iq` — score=56, severity=HIGH, max_issue=HIGH, rules=EA2×22, AR2×3, LP3
- `frontend-seo` — score=56, severity=HIGH, max_issue=HIGH, rules=OH1×2, AE1, RP1
- `llm-app-security` — score=56, severity=HIGH, max_issue=HIGH, rules=E1, MP3, P1, P7
- `m5-onboard` — score=56, severity=HIGH, max_issue=HIGH, rules=PE2×9, EA2, TM1, TM2
- `mac-mini-llm-lab` — score=56, severity=HIGH, max_issue=HIGH, rules=PE2×18, RA2×13, RP1, SC2
- `modal` — score=56, severity=HIGH, max_issue=HIGH, rules=PE3×4, E1, EA1, EA4, RA2
- `node` — score=56, severity=HIGH, max_issue=HIGH, rules=PE3×7, SC2
- `observability-phoenix` — score=56, severity=HIGH, max_issue=HIGH, rules=E1×5, SSRF2×3, RP1×2, TM1
- `pysam` — score=56, severity=HIGH, max_issue=HIGH, rules=AE1, EA2, LP1
- `vpn-setup` — score=56, severity=HIGH, max_issue=HIGH, rules=PE2, RA2, SC2, TM1
- `evaluation-bigcode-evaluation-harness` — score=55, severity=HIGH, max_issue=HIGH, rules=RP1×10, P6×2, PE2×2
- `hig-inputs` — score=55, severity=HIGH, max_issue=HIGH, rules=AE1, EA2, P1
- `human-gate` — score=55, severity=HIGH, max_issue=HIGH, rules=AST3×2, AE1, AST4, LP3
- `imaging-data-commons` — score=55, severity=HIGH, max_issue=HIGH, rules=E1×21, E5×3, AR2, EA4, LP3
- `inventory-demand-planning` — score=55, severity=HIGH, max_issue=HIGH, rules=AE4×4, AR2×2, EA2, EA3
- `linux-administration` — score=55, severity=HIGH, max_issue=HIGH, rules=PE3×4, RA2×3, PE2×2
- `n8n-error-handling` — score=55, severity=HIGH, max_issue=HIGH, rules=AE1×2, PE3
- `oceandive` — score=55, severity=HIGH, max_issue=HIGH, rules=TM1×2, AS1
- `paperless-ngx` — score=55, severity=HIGH, max_issue=HIGH, rules=E1×3, PE3×2, SC2
- `retool` — score=55, severity=HIGH, max_issue=HIGH, rules=E1×3, PE3×2, PE2, RP1
- `trtc-voice-ai-starter` — score=55, severity=HIGH, max_issue=HIGH, rules=PE3×15, EA2×2, RA2×2, TM3
- `web2-recon` — score=55, severity=HIGH, max_issue=HIGH, rules=RA2×3, E1×2, PE3, YR1
- `windmill` — score=55, severity=HIGH, max_issue=HIGH, rules=PE3×3, RP1×3, E1×2, EA1
- `autoplan` — score=54, severity=HIGH, max_issue=HIGH, rules=AE1, EA5, TR2
- `azure-sql` — score=54, severity=HIGH, max_issue=HIGH, rules=E1, PE2, SC2, TM2
- `bash-defensive-patterns` — score=54, severity=HIGH, max_issue=HIGH, rules=EA2, RA2, TM1, TM2
- `codebase-cleanup-deps-audit` — score=54, severity=HIGH, max_issue=HIGH, rules=AE1×2, E1×2, RP1
- `digital-twin` — score=54, severity=HIGH, max_issue=HIGH, rules=AS1×2, EA5
- `docker-compose` — score=54, severity=HIGH, max_issue=HIGH, rules=PE3×4, PE4, TM3
- `gemini` — score=54, severity=HIGH, max_issue=HIGH, rules=EA5×18, EA2×5
- `homelab-pihole-dns` — score=54, severity=HIGH, max_issue=HIGH, rules=PE2×10, PE3, RA2, TM2
- `hunt-auth-bypass` — score=54, severity=HIGH, max_issue=HIGH, rules=PE3×2, AE3, E1
- `open-gstack-browser` — score=54, severity=HIGH, max_issue=HIGH, rules=TM1×2, EA5
- `podman` — score=54, severity=HIGH, max_issue=HIGH, rules=PE2×5, RA2×3, TM2×2
- `research-dataset-discovery` — score=54, severity=HIGH, max_issue=HIGH, rules=AS3×13, E1×6, PE3×3
- `stability-ai` — score=54, severity=HIGH, max_issue=HIGH, rules=PE3×5, E1×2, LP3, SC1, SC4
- `a7s-analytics` — score=53, severity=HIGH, max_issue=HIGH, rules=AS2×2, YR4
- `apify-integration-development` — score=53, severity=HIGH, max_issue=HIGH, rules=E1×4, AE1×2, OH3
- `cloudflare-r2` — score=53, severity=HIGH, max_issue=HIGH, rules=RP1×9, E1×3, E5×3, TM1
- `dokploy` — score=53, severity=HIGH, max_issue=HIGH, rules=E1×3, PE2×3, PE3×2, EA2
- `homelab-wireguard-vpn` — score=53, severity=HIGH, max_issue=HIGH, rules=PE2×16, TM2×3, RA2
- `iptables` — score=53, severity=HIGH, max_issue=HIGH, rules=PE2×40, TM2×4, RA2
- `kestra` — score=53, severity=HIGH, max_issue=HIGH, rules=PE4×2, E1, EA2, RP1
- `md-slides` — score=53, severity=HIGH, max_issue=HIGH, rules=P2×2, LP3, YR4
- `modernize` — score=53, severity=HIGH, max_issue=HIGH, rules=TM1×3, EA5
- `primer-design` — score=53, severity=HIGH, max_issue=HIGH, rules=AST7×2, AE1, AE4, AST4, LP3
- `prospecting` — score=53, severity=HIGH, max_issue=HIGH, rules=EA2×5, AR2, AS2
- `skill-scanner` — score=53, severity=HIGH, max_issue=HIGH, rules=E1, EA2, P3, PE3
- `supply-chain-guard` — score=53, severity=HIGH, max_issue=HIGH, rules=PE3×21, RA2×6, LP3
- `turborepo-caching` — score=53, severity=HIGH, max_issue=HIGH, rules=RP1×4, PE3×2, TM2
- `ultrafast` — score=53, severity=HIGH, max_issue=HIGH, rules=AS1×2, RP1×2, OH3
- `aider` — score=52, severity=HIGH, max_issue=HIGH, rules=PE3×2, RP1, SC2
- `claude-delegate` — score=52, severity=HIGH, max_issue=HIGH, rules=EA2×2, EA5, PE3
- `commit-craft` — score=52, severity=HIGH, max_issue=HIGH, rules=PE3×9, AST4×3, LP3
- `doppler` — score=52, severity=HIGH, max_issue=HIGH, rules=PE3×13, EA1, PE2, RP1
- `gitnexus` — score=52, severity=HIGH, max_issue=HIGH, rules=RP1×4, EA5, TM1
- `hf-cloud-serving-image-selection` — score=52, severity=HIGH, max_issue=MEDIUM, rules=AST4×5, TT2×4, E1, LP3, RP1
- `multimodal-stable-diffusion` — score=52, severity=HIGH, max_issue=HIGH, rules=TM1×2, P7, RA1, YR4
- `runaway-stopper` — score=52, severity=HIGH, max_issue=HIGH, rules=EA5, LP1, OH3
- `sql-database-assistant` — score=52, severity=HIGH, max_issue=HIGH, rules=RP1×14, AE1, EA4, LP3
- `tech-debt-tracker` — score=52, severity=HIGH, max_issue=HIGH, rules=E1×2, E3, LP3, MP3
- `venue-templates` — score=52, severity=HIGH, max_issue=MEDIUM, rules=EA2×3, AST4, LP3, OH3, P7
- `xray` — score=52, severity=HIGH, max_issue=HIGH, rules=PE2×12, RA2×2, TM2×2
- `coding-agent` — score=51, severity=HIGH, max_issue=HIGH, rules=EA5×6, RP1×3
- `dotlottie-bundle-validation` — score=51, severity=HIGH, max_issue=HIGH, rules=AS3×3, AE1×2
- `geomaster` — score=51, severity=HIGH, max_issue=HIGH, rules=E1×4, E5, EA2, LP3, RA1
- `http-range-response-testing` — score=51, severity=HIGH, max_issue=HIGH, rules=AS3×3, AE1×2
- `npm-package-exports-audit` — score=51, severity=HIGH, max_issue=HIGH, rules=AS3×6, AE1×2
- `pentagi` — score=51, severity=HIGH, max_issue=HIGH, rules=PE3×2, TM1×2, E1
- `plugin-settings` — score=51, severity=HIGH, max_issue=HIGH, rules=AS1×2, PE3
- `scenepond-media` — score=51, severity=HIGH, max_issue=HIGH, rules=TM1×4, E1, EA2
- `sse-reconnect-replay-testing` — score=51, severity=HIGH, max_issue=HIGH, rules=AS3×4, AE1×2
- `supply-chain-attack-response` — score=51, severity=HIGH, max_issue=HIGH, rules=E1×2, PE3×2, RP1×2, E5
- `telegraf` — score=51, severity=HIGH, max_issue=HIGH, rules=PE4×4, E1, PE2
- `ui-update` — score=51, severity=HIGH, max_issue=HIGH, rules=AS1, AS3, RA1
