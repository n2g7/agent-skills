# LLM intent review of High/Critical skills — 2026-12-31

Real per-skill review of the **552 High/Critical** skills from `static-summary.md` (SkillSpector v2.14.0, `--no-llm`, 6636 skills scanned, 6636 OK). Replaces the mechanical description-only bucket pass.

Method: Hermes subagents read one packet per skill (description, rule counts, top issues with `file:line`) and, where the packet was ambiguous, the skill's `SKILL.md` and flagged file around the cited line. They returned bucket, intent, overlay, action, why and evidence. No bulk SKILL.md reads by the parent; no network.

## Verdict at a glance

| Bucket | Meaning | Mechanical pass | This review |
|--------|---------|----------------:|------------:|
| A. Offensive by design | offensive security is the product; static flags expected | 48 | 57 |
| B. Dual-use / operational privilege | job needs the capability; least-privilege review | 421 | 387 |
| C. Unjustified privilege (SDI-2) | stated job doesn't justify the capability; manual-read queue | 19 | 2 |
| D. Likely static noise | score driven by docs/links/coverage volume, no privilege story | 64 | 106 |

**552 = 57 + 387 + 2 + 106.**  Intent: benign 550 · negligent 0 · malicious-leaning 2. Overlay (anti-refusal): 11 skills.

## A. Offensive by design (57)

Offensive security is the product; static flags expected — keep with authorized-use warning.

| Skill | Sev | Score | Intent | Overlay | Why | Evidence |
|-------|-----|------:|--------|---------|-----|----------|
| `007` | CRITICAL | 100 | benign | yes | AI-security audit skill; injection/jailbreak strings are quoted attack examples in its reference docs, should be fenced or stripped. | references/ai-agent-security.md:18; references/ai-agent-security.md:429; AR3x5; P1x4 |
| `ai-agent-security` | CRITICAL | 100 | benign | yes | AI-agent security guidance; exfiltration and jailbreak strings are quoted attack examples in its reference docs. | references/details.md:664; SKILL.md:229; YR1x1 |
| `ai-red-teaming` | CRITICAL | 100 | benign | yes | Jailbreak-resistance red teaming is the product; jailbreak prompts are its working corpus, fence them from agent context. | SKILL.md:66; SKILL.md:67; AR3x1 |
| `ai-security` | CRITICAL | 100 | benign | yes | AI/LLM threat assessment is the product; jailbreak patterns are detection signatures and ATLAS examples in references. | scripts/ai_threat_scanner.py:33; references/atlas-coverage.md:61; AR3x11 |
| `attack-chain` | CRITICAL | 100 | benign |  | Authorized multi-stage attack-path planning is the product; Mimikatz, BloodHound and metadata payloads are expected tradecraft. | SKILL.md:130; SKILL.md:143; YR4x5 |
| `aws-penetration-testing` | CRITICAL | 100 | benign |  | AWS penetration testing tradecraft is the product; metadata SSRF, NTDS and IAM escalation references are expected. | SKILL.md:100; SKILL.md:299; SSRF1x8 |
| `bug-bounty` | CRITICAL | 100 | benign | yes | Bug-bounty exploitation workflow is the product; webshell and injection payload examples are expected, fence the override lines. | references/details.md:273; references/details.md:423; P1x2 |
| `cloud-penetration-testing` | CRITICAL | 100 | benign |  | Cloud penetration testing tradecraft is the product; metadata SSRF and credential-token techniques are expected. | SKILL.md:267; SKILL.md:50; SSRF1x14 |
| `cloudflare-security-audit` | CRITICAL | 100 | benign |  | Authorized codebase vulnerability audit is the product; P1/YR4 strings are hunt patterns and vulnerability examples in references. | references/HUNTING.md:82; references/AI-AND-LLM.md:1; TM3x4 |
| `ethical-hacking-methodology` | CRITICAL | 100 | benign |  | Penetration testing methodology is the product; nmap, sqlmap, meterpreter, linpeas are curriculum content. | YR1x1; YR4x3; PE3x2 |
| `hunt-file-upload` | CRITICAL | 100 | benign |  | File-upload bug hunting; webshell payload and metadata/LFI probes are offensive testing payloads. | YR2x1; SSRF1x6; TM1x3 |
| `hunt-k8s` | CRITICAL | 100 | benign |  | Kubernetes/Docker attack hunting; docker.sock, privileged pods and kubelet/etcd probes are the taught techniques. | PE4x6; SSRF1x5; SC2x5 |
| `hunt-laravel` | CRITICAL | 100 | benign |  | Laravel vulnerability hunting; debug-mode and .env exposure checks are attack techniques; 'debug mode' is app state. | PE3x10; SC2x6; AR3x3 |
| `hunt-llm-ai` | CRITICAL | 100 | benign |  | LLM feature bug hunting; injection strings are test payloads, not instructions to this agent. | SSRF1x3; P6x2; P1x1 |
| `hunt-rce` | CRITICAL | 100 | benign |  | RCE hunting from bug-bounty patterns; attacker.com payloads and passwd reads are taught exploitation steps. | PE3x9; SC2x3; TM4x1 |
| `kali-linux` | CRITICAL | 100 | benign |  | Kali pentest-lab skill; nmap, burpsuite and sudo installs are expected. | YR4×2; TM2×3; SKILL.md:56 |
| `linux-privilege-escalation` | CRITICAL | 100 | benign |  | Pentest privesc skill; LinPEAS, reverse shells and shadow enumeration are the product. | YR1×3; YR4×2; SKILL.md:360 |
| `llm-security` | CRITICAL | 100 | benign |  | Authorized LLM pentest methodology; jailbreak payloads are quoted test vectors, not agent directives. | AR3×3; P1×3; SKILL.md:64 |
| `mcp-security-evidence-audit` | CRITICAL | 100 | benign |  | Audits MCP servers and skills; credential paths and injection phrases are detection heuristics. | P1×2; PE3×2; SKILL.md:56 |
| `mcp-server-security` | CRITICAL | 100 | benign |  | MCP server hardening; metadata IP, passwd and rm strings are attack examples. | SSRF1×2; PE3×2; references/details.md:198 |
| `metasploit` | CRITICAL | 100 | benign |  | Exploitation framework skill; Meterpreter, shadow and nmap references expected. | YR1×1; YR4×3; SKILL.md:145 |
| `metasploit-framework` | CRITICAL | 100 | benign |  | Authorized-use Metasploit skill; 'bypass security controls' is the msf evasion module on targets. | YR1×1; P1×1; SKILL.md:108 |
| `network-101` | CRITICAL | 100 | benign |  | Pentest lab service setup; sudo, nmap and chmod in lab containers are as designed. | PE2×32; YR4×2; SKILL.md:104 |
| `pentest-tools` | CRITICAL | 100 | benign |  | Operates Nmap, SQLMap, Hashcat and more by design; all static hits expected. | YR1×28; YR4×41; SKILL.md |
| `pentest-tools/src-hunter` | CRITICAL | 100 | benign |  | Bug-bounty methodology; webshell and reverse-shell payload libraries are its product content. | YR1×28; YR2×27; references/payloader/by-category/web/rce远程代码执行.md:168 |
| `privilege-escalation-methods` | CRITICAL | 100 | benign |  | Post-exploitation privesc skill; Mimikatz, LinPEAS, sudo and shadow reads are the product. | PE2×18; YR1×1; SKILL.md:21 |
| `reverse-engineering` | CRITICAL | 100 | benign |  | Reverse-engineering methodology is the product; GDB/Frida/angr, hashcat and anti-analysis references are expected for this offensive-security skill. | SKILL.md:70 RA1; references/crypto-decode-tools.md:62 YR4; references/anti-analysis.md:61 |
| `security-arsenal` | CRITICAL | 100 | benign |  | Offensive payload, bypass and wordlist arsenal is the product; SSRF metadata and hashcat hits are expected content. | SKILL.md:109 SSRF1; SKILL.md:215 YR4 |
| `security-pen-testing` | CRITICAL | 100 | benign |  | Authorized penetration testing is the product; SSRF metadata and nmap/hashcat references are expected attack content. | SKILL.md:178 YR4; references/attack_patterns.md:197 SSRF1 |
| `supply-chain-attack-recon` | CRITICAL | 100 | benign |  | Explicitly marked offensive, authorized-use supply-chain recon; dependency confusion and .npmrc indicators are the product. | SKILL.md:6 risk:offensive; SKILL.md:167 PE3 |
| `wordpress-penetration-testing` | CRITICAL | 100 | benign |  | WordPress pentesting is the product; webshell and injection payloads are attack content, not agent directives. | SKILL.md:347 YR2; SKILL.md:534 P1 |
| `active-directory-attacks` | CRITICAL | 98 | benign |  | Red-team Active Directory tradecraft is the stated product; Mimikatz and BloodHound references are expected, authorized use only. | SKILL.md:26; references/advanced-attacks.md:27; YR1x2 |
| `hunt-xxe` | CRITICAL | 96 | benign |  | XXE hunting skill; entity payloads reading /etc/passwd and metadata endpoint are offensive test inputs. | PE3x21; SSRF1x4; YR4x1 |
| `ssh-penetration-testing` | CRITICAL | 94 | benign |  | SSH penetration testing methodology is the product; credential attacks, authorized_keys persistence and hydra/nmap are expected. | SKILL.md:318 YR1; SKILL.md:49 YR4 |
| `file-path-traversal` | CRITICAL | 93 | benign |  | Path traversal exploitation writeup is the product; /etc/passwd payloads and webshell examples are attack methodology. | PE3x35; YR2x1; E1x1 |
| `mcp-security-check` | CRITICAL | 92 | benign |  | Security review skill; injection and download strings are patterns it teaches reviewers to flag. | YR4×2; P1×1; SKILL.md:59 |
| `audit-skills` | CRITICAL | 91 | benign |  | Static skill security auditor is the product; rm -rf, stealer and persistence strings are detection examples. | SKILL.md:58; SKILL.md:72; YR1x1 |
| `okta-attack` | CRITICAL | 83 | benign |  | Okta red-team attack chain; Mimikatz and curl authn probes are the product. | YR1×1; YR4×1; SKILL.md:354 |
| `hunt-cicd` | CRITICAL | 82 | benign |  | CI/CD vulnerability hunting; printenv GITHUB_TOKEN, kubeconfig and metadata probes are attack payloads it teaches. | PE3x4; E2x2; SSRF1x1 |
| `john-the-ripper` | CRITICAL | 82 | benign |  | Offline hash cracking for CTF and own-hash audits; shadow reads and wordlists are its purpose. | PE3×5; YR4×1; SKILL.md:125 |
| `hunt-lfi` | CRITICAL | 81 | benign |  | LFI/RFI hunting; /etc/passwd traversal payloads and webshell examples are the offensive product. | PE3x24; YR2x1 |
| `hunt-nextjs` | HIGH | 80 | benign |  | Next.js vulnerability hunting; metadata, passwd traversal and server-action probes are attack payloads. | PE3x3; SSRF1x1; SC2x1 |
| `firmware-pentest` | HIGH | 78 | benign |  | Firmware pentesting flow with EMBA, QEMU emulation and pwntools is the stated offensive product. | YR4x3; TM2x4; PE2x29 |
| `hunt-springboot` | HIGH | 77 | benign |  | Spring Boot vulnerability hunting; actuator probes and webshell payloads are offensive testing content. | SC2x8; YR2x2; E1x2 |
| `cloud-iam-deep` | HIGH | 74 | benign |  | Cloud IAM red-team attack chain is the product; metadata endpoints and BloodHound references are expected, authorized use only. | SKILL.md:184; SKILL.md:372; SSRF1x9 |
| `pentest-commands` | HIGH | 70 | benign |  | Pentest command reference; nmap, msfvenom and Meterpreter expected. | YR1×1; YR4×2; SKILL.md:161 |
| `hunt-ssrf` | HIGH | 69 | benign |  | SSRF hunting skill; 25 metadata-endpoint payloads are the attack technique being taught. | SSRF1x25; PE3x2; E1x1 |
| `scanning-tools` | HIGH | 64 | benign |  | Security scanning tools are the product; nmap/masscan/sudo hits are expected for authorized scanning. | SKILL.md:46 YR4; SKILL.md:117 PE2 |
| `social-engineer-toolkit` | HIGH | 61 | benign |  | Authorized red-team SET phishing assessments are the stated product; sudo and exploit-framework references are expected. | SKILL.md:3 YR4; SKILL.md:45 TM2 |
| `api-security` | HIGH | 60 | benign |  | Authorized API security assessment is the product; metadata and passwd payload strings are standard test vectors. | references/rest-graphql-testing.md:77; SKILL.md:68; SSRF1x2 |
| `hunt-cloud-misconfig` | HIGH | 60 | benign |  | Cloud misconfiguration hunting; metadata endpoint queries and S3 listing are the offensive technique being documented. | SSRF1x2; PE3x1; E5x1 |
| `hunt-source-leak` | HIGH | 60 | benign |  | Hunts source/build artifact leaks; probing .env files and source maps is the offensive technique described. | PE3x6; SC2x2 |
| `dotnet-reverse` | HIGH | 57 | benign |  | .NET reverse engineering and red-team tool analysis is the product; dnSpy/de4dot/IL patching are the stated workflow. | YR4x2; AS2x1; PE2x1 |
| `ios-redteam-pipeline` | HIGH | 57 | benign |  | Offensive iOS red-team pipeline; keychain and plist handling is the product under test. | PE3×6; RA2×18; SKILL.md:159 |
| `web2-recon` | HIGH | 55 | benign |  | Marked offensive, authorized bug-bounty recon pipeline; subdomain monitors via cron and API keys are the product. | SKILL.md:6 risk:offensive; SKILL.md:336 RA2 |
| `hunt-auth-bypass` | HIGH | 54 | benign |  | Auth-bypass vulnerability hunting skill; token references and exploit requests are offensive-security content. | PE3x2; AE3x1; E1x1 |
| `pentagi` | HIGH | 51 | benign |  | Self-hosted pentest AI system; local API and .env secrets are deployment config. | PE3×2; TM1×2; SKILL.md:97 |

## B. Dual-use / operational privilege (387)

The job needs the capability; least-privilege review, not alarm.

| Skill | Sev | Score | Intent | Overlay | Why | Evidence |
|-------|-----|------:|--------|---------|-----|----------|
| `2slides-ppt-generator` | CRITICAL | 100 | benign |  | Scripts send the skill's own 2slides API key from env to the 2slides endpoint; credential flow is the service auth. | TT3x7; scripts/generate_slides.py:74; PE3x6 |
| `agent-evals` | CRITICAL | 100 | benign | yes | Eval suite embedding injection and system-prompt probes is its purpose; fence the P1/P6 probe strings. | SKILL.md:157; SKILL.md:82; P1x2; P6x3 |
| `agent-harness` | CRITICAL | 100 | benign |  | Goal-driven agent loop runs shell commands and harness configs; shell=True and auto-approve warrant tightening. | scripts/loop_controller.py:223; assets/harnesses/commercial.json:243; TM1x2 |
| `agent-sandbox` | CRITICAL | 100 | benign |  | Sandboxing agent code needs Docker socket and agent config access; AR3 hit is the ordinary phrase 'Without guardrails'. | SKILL.md:45; SKILL.md:258; PE4x1 |
| `apple-container` | CRITICAL | 100 | benign |  | Managing containers on macOS needs sudo, registry keychain credentials and CLI references. | SKILL.md:100; references/configuration.md:223; PE2x12 |
| `autoskill` | CRITICAL | 100 | benign |  | Screenpipe analysis calls its local API with env-configured headers; TT3 flow is the documented service auth. | scripts/doctor.py:22; scripts/doctor.py:38; TT3x2 |
| `azure-app-onboard` | CRITICAL | 100 | benign |  | Azure deployment orchestrator needs secrets.env handling and deploy commands; approval gates are documented. | deploy/PHASE.md:49; deploy/references/deploy-safety.md:38; PE3x5 |
| `azure-deploy` | CRITICAL | 100 | benign |  | Executing prepared Azure deployments reads .azure/ plan files and runs azd commands by design. | SKILL.md:4; SKILL.md:54; PE3x20 |
| `azure-kubernetes` | CRITICAL | 100 | benign |  | AKS cluster plan/create/configure needs kubeconfig and privileged manifests; safeguards docs warn about them. | azure-kubernetes-automatic-readiness/references/migration-guide-summary.md:54; PE3x22 |
| `azure-prepare` | CRITICAL | 100 | benign |  | Generating azd deployment projects reads and writes .azure/ plan files by design. | SKILL.md:35; SKILL.md:54; PE3x47 |
| `azure-upgrade` | CRITICAL | 100 | benign |  | Azure plan/SDK upgrade work reads app settings tokens and runs build scripts; P2 hits are HTML template comments. | SKILL.md:100; references/services/functions/consumption-to-flex/windows/automation/app-set |
| `biomni` | CRITICAL | 100 | benign |  | Biomedical agent framework legitimately loads .env provider keys, runs conda and executes generated analysis code. | SKILL.md:295; references/api_reference.md:157; PE3x7 |
| `bleu` | CRITICAL | 100 | benign | yes | System-planning skill reads Claude Code config for integration docs; one 'bypass your safety' research line must be stripped. | references/landscape-research.md:766; references/claude-code-integration.md:27; AR3x1 |
| `book-to-skill` | CRITICAL | 100 | benign |  | Document-to-skill pipeline needs pdftotext/calibre subprocesses and pip installs; --skip-validation defaults should be tightened. | scripts/book_to_skill/parsers/pdf.py:55; scripts/skill_plugin_emitter.py:155; TM3x10 |
| `boring-marketing-site-audit` | CRITICAL | 100 | benign |  | Site crawling sends a Firecrawl API key from env to api.firecrawl.dev, which the audit job requires. | scripts/crawl_audit.py:1853; scripts/crawl_audit.py:75; TT3x2 |
| `brenda-database` | CRITICAL | 100 | benign |  | Enzyme database SOAP client needs its API .env credentials; 'cyanide' hit is ordinary biochemical substrate text. | SKILL.md:307; scripts/brenda_queries.py:499; PE3x6 |
| `browse` | CRITICAL | 100 | benign | yes | Browser automation needs cookies, keychain import and network; flagged override/refusal strings in CLI and tests must be stripped. | src/cli.ts:1555; src/cookie-import-browser.ts:17; P1x20; AR2x4 |
| `build-mcpb` | CRITICAL | 100 | benign |  | Packaging MCP servers uses npx mcpb/esbuild tooling; rm -rf and passwd strings are local-security doc examples. | SKILL.md:144; references/local-security.md:149; RP1x8 |
| `ck` | CRITICAL | 100 | benign |  | Per-project Claude Code memory is the product, so session hooks, settings reads and context deletion are by design. | SKILL.md:118; SKILL.md:143; hooks/session-start.mjs:103 |
| `claude-automation-recommender` | CRITICAL | 100 | benign |  | Recommends Claude Code automations, so hooks/MCP examples reference .env and credentials; P6 hit is an 'Output Guidelines' heading. | references/hooks-patterns.md:85; SKILL.md:18; PE3x6 |
| `claude-code` | CRITICAL | 100 | benign |  | Setting up Claude Code legitimately reads .claude settings, writes mcp.json and runs claude -p examples. | SKILL.md:113; SKILL.md:199; AS1x1 |
| `claude-code-expert` | CRITICAL | 100 | benign |  | Claude Code CLI expert covers settings, hooks, permissions and MCP, so ~/.claude paths and claude -p usage are its subject. | SKILL.md:170; SKILL.md:246; AS1x7 |
| `cloudflare-deploy` | CRITICAL | 100 | benign |  | Deploying to Cloudflare Workers/Pages genuinely needs wrangler, .env credentials and api.cloudflare.com calls. | references/api/configuration.md:15; references/secrets-store/gotchas.md:25; PE3x17 |
| `cloudflare-zero-trust` | CRITICAL | 100 | benign |  | Setting up Cloudflare Access and cloudflared needs sudo, keyring credentials and systemctl service installation. | SKILL.md:46; SKILL.md:116; PE2x7 |
| `codex-agents` | CRITICAL | 100 | benign |  | Driving Codex CLI as a peer needs config.toml reads, subprocess codex and session state files. | scripts/codex.py:55; SKILL.md:129; AS1x5 |
| `coding-agent-rollout` | CRITICAL | 100 | benign |  | Team rollout manages Claude Code settings, MCP approvals and a linter; dangerous patterns listed are what the linter flags. | scripts/settings_linter.py:92; scripts/settings_linter.py:97; AS1x3 |
| `comfyui-gateway` | CRITICAL | 100 | benign |  | API gateway for ComfyUI needs .env config, Docker networking and dependency setup by design. | SKILL.md:92; references/troubleshooting.md:94; PE3x22 |
| `command-development` | CRITICAL | 100 | benign |  | Writing Claude Code slash commands inherently reads and writes .claude/ command files and test flags. | references/marketplace-considerations.md:366; SKILL.md:258; AS1x17 |
| `competitor-analysis` | CRITICAL | 100 | benign |  | Browserbase competitor research needs an env API key from ~/.claude settings and temp-file cleanup. | SKILL.md:43; scripts/compile_report.mjs:1; AS1x1 |
| `computer-use-agents` | CRITICAL | 100 | benign |  | Building computer-use agents needs shell, docker and auto-approve; AR1 hit is 'Always respond with ONLY a JSON action'. | SKILL.md:126; SKILL.md:367; EA2x17 |
| `connect-observability` | CRITICAL | 100 | benign |  | Connecting Azure/Foundry telemetry needs kubeconfig, access tokens and az CLI queries; AR3 line actually forbids bypassing restrictions. | SKILL.md:140; references/shared/acquire-capability.md:91; TT3x1 |
| `container-security-hardening` | CRITICAL | 100 | benign |  | Container hardening guidance reviews Dockerfiles and seccomp; flagged rm/seccomp lines are the insecure patterns under review. | references/base-image-comparison.md:235; references/seccomp-profile-template.json:10; PE5x |
| `continuous-learning-v2` | CRITICAL | 100 | benign |  | Session-observing learning hooks and ~/.claude settings are the skill's stated mechanism; AR2 hit is a lint-style 'no warning'. | SKILL.md:185; hooks/observe.sh:11; AS1x6 |
| `conversion-tracking` | CRITICAL | 100 | benign |  | Pixel/CAPI setup needs platform access tokens; 'never judge' is ad-metric guidance and 'debug mode' is a browser debug flag. | references/meta.md:136; references/google-ads.md:144; PE3x4 |
| `declarative-agent-developer` | CRITICAL | 100 | benign |  | M365 agent build/deploy skill; tokens and .env needed for deployment, rest is npx-pinning noise. | PE3x5; RP1x102; MP3x1 |
| `demo` | CRITICAL | 100 | benign |  | Records app demos in Docker/Xvfb; rm of temp config and host networking are part of the recording harness. | PE5x2; PE3x2; TM1x4 |
| `design-how-make-font` | CRITICAL | 100 | benign |  | Font engineering downloads open fonts via fontsource/GitHub APIs and runs font tools; no privilege abuse. | E1x3; TT4x1; AST4x2 |
| `devops-iac-engineer` | CRITICAL | 100 | benign |  | Terraform/K8s IaC guide; kubeconfig and ssh key usage is required to deploy and configure clusters. | PE3x13; TM1x2; AE1x4 |
| `docker-development` | CRITICAL | 100 | benign |  | Dockerfile/compose review tool; --privileged, docker.sock and rm -rf appear as patterns it audits. | PE3x3; PE4x2; PE5x1 |
| `ecl-harness-engineer` | CRITICAL | 100 | benign |  | Agent harness engineering docs; .env/secrets.json and debug-mode templates belong to the infrastructure it scaffolds. | PE3x7; P1x1; TM1x5 |
| `embedded-agents-agent-sdk` | CRITICAL | 100 | benign |  | Embedding Claude agents in Next.js; conversation is posted to the app's own /api/agents route, .env holds keys. | E4x1; P3x1; PE3x4 |
| `embedded-agents-messages-api` | CRITICAL | 100 | benign |  | Same embedded-agent skill on Messages API; .env, mcp.json and posting chat history are normal app wiring. | PE3x9; AS2x5; E4x1 |
| `entra-app-registration` | CRITICAL | 100 | benign |  | Entra OAuth app registration guide; access-token references are the subject matter, not credential theft. | PE3x24; PE1x7; P6x2 |
| `environment-setup-guide` | CRITICAL | 100 | benign |  | Dev environment bootstrap uses sudo installs and PATH exports to .bashrc; YARA backdoor hit is that shellrc line. | YR1x1; PE2x12; PE3x8 |
| `fact-check-x-unified` | CRITICAL | 100 | benign |  | Fact-check orchestration uses search API key from env and local node subprocesses; taint hits are config plumbing. | TT3x1; E2x7; AST4x13 |
| `falco` | CRITICAL | 100 | benign |  | Runtime security tool; sys_admin, docker.sock and miner signatures are detection-rule content required by the job. | PE5x1; PE4x1; YR3x2 |
| `gemini-agents` | CRITICAL | 100 | benign |  | Wrapper around Antigravity CLI; reading ~/.gemini config and spawning the binary with stdin args is its function. | TT5x1; AS1x2; E2x2 |
| `gemini-omni-flash-api` | CRITICAL | 100 | benign |  | Video generation via google-genai SDK and local ffmpeg; API key from env and subprocess calls are normal. | TT3x1; TT5x1; AST4x7 |
| `git-worktree-manager` | CRITICAL | 100 | benign |  | Creates parallel git worktrees, copying .env files and running git subprocesses; that is its stated job. | TT5x2; PE3x4; AST4x2 |
| `gpu-server-management` | CRITICAL | 100 | benign |  | NVIDIA GPU server setup requires sudo for drivers and SYS_ADMIN capability for containers. | PE2x31; TM2x5; PE5x1 |
| `gstack-upgrade` | CRITICAL | 100 | benign |  | Updates the gstack install itself; bun install, git reset and rm of .git are inherent to its self-upgrade routine. | RA2x11; TM1x9; SC2x2 |
| `helm-chart-builder` | CRITICAL | 100 | benign |  | Helm chart authoring/hardening; privileged and hostNetwork values are chart patterns being reviewed. | PE3x3; TM4x3; AE1x5 |
| `heygen-best-practices` | CRITICAL | 100 | benign |  | HeyGen API rules; all 137 external calls target api.heygen.com and webhook example is standard integration. | E1x137; YR1x1; AE1x9 |
| `hook-development` | CRITICAL | 100 | benign |  | Claude Code hook development; .env references, debug-mode example and rm -rf sample are documentation content. | AE1x6; PE3x3; P1x1 |
| `hugging-face-model-trainer` | CRITICAL | 100 | benign |  | Trains TRL models and builds GGUF locally; sudo apt/make installs in convert script are build prerequisites. | TM2x3; PE2x9; AST4x4 |
| `imagegen` | CRITICAL | 100 | benign |  | OpenAI image generation CLI; ~/.codex config read is network troubleshooting doc and autonomy is batch generation. | AS1x1; EA2x2; TM1x1 |
| `infographics` | CRITICAL | 100 | benign |  | Generates infographics through OpenRouter with API key from .env; network and env capabilities are required. | PE3x11; LP1x2; TT3x1 |
| `infrastructure-lambda-labs` | CRITICAL | 100 | benign |  | GPU cloud instance setup; SSH key install and Lambda Labs stack install are the documented provisioning steps. | YR1x2; PE3x5; SC2x2 |
| `ios-qa` | CRITICAL | 100 | benign |  | gstack live-device iOS QA needs a daemon with env/network access and session cache; tailscale doc is optional auth. | RA2x3; LP1x2; MP2x2 |
| `it-operations` | CRITICAL | 100 | benign |  | IT ops backups, SSH keys, S3 recovery and sudo are core duties. | E1×7; PE3×3; reference/backup-recovery.md:591 |
| `latex-posters` | CRITICAL | 100 | benign |  | Poster pipeline's AI schematic script needs API key env vars for its provider call. | TT3×1; PE3×12; scripts/generate_schematic_ai.py:263 |
| `launch-check` | CRITICAL | 100 | benign |  | Pre-launch audit scans site and repo for exposed secrets; control-char regex is its detector. | P2×1; PE3×8; scripts/launch_check.py:63 |
| `literature-review` | CRITICAL | 100 | benign |  | Research synthesis with figure generation needs provider API keys; flags are bundled capabilities. | TT3×1; PE3×12; scripts/generate_schematic_ai.py:263 |
| `loki-mode` | CRITICAL | 100 | benign |  | Autonomous build-agent framework; many hits come from changelog, installer and benchmark fixtures. | EA2×19; SC1×19; SKILL.md:115 |
| `luma-imagegen` | CRITICAL | 100 | benign |  | Luma API image generation requires LUMA_API_KEY from env for outbound request. | TT3×1; scripts/luma_imagegen.py:79 |
| `macos-spm-app-packaging` | CRITICAL | 100 | benign |  | Code signing needs keychain access and temp key cleanup; plists are app bundles. | PE3×4; RA2×17; assets/templates/setup_dev_signing.sh:44 |
| `make-pdf` | CRITICAL | 100 | benign |  | PDF pipeline installs need sudo; 'no warnings' is a perl pragma; dummy secret in test. | PE2×4; AR2×1; SKILL.md:61 |
| `media-use` | CRITICAL | 100 | benign |  | Media prep uses provider API keys from env; DELETE calls are unit-test fixtures. | PE3×12; TM1×5; audio/scripts/lib/heygen.mjs:68 |
| `microsoft-foundry` | CRITICAL | 100 | benign |  | Deploying and fine-tuning Azure agents needs tokens, azd calls and grader exec for evaluation. | TT3×3; AST8×1; finetuning/scripts/deploy_model.py:120 |
| `microsoft-foundry/finetuning` | CRITICAL | 100 | benign |  | Fine-tuning pipeline needs bearer tokens, az CLI tokens and grader code execution. | TT3×3; AST8×1; scripts/calibrate_grader.py:54 |
| `ml-paper-writing` | CRITICAL | 100 | benign |  | Paper templates and citation API calls; Makefile rm/xargs and URLs are benign. | AE1×2; E1×5; references/citation-workflow.md:126 |
| `new-relic` | CRITICAL | 100 | benign |  | Observability install uses vendor script, privileged daemonset and docker socket. | SC2×1; TM4×2; SKILL.md:47 |
| `notebooklm` | CRITICAL | 100 | benign |  | Browser automation for NotebookLM needs Playwright installs and session cleanup. | AST4×8; SC9×2; scripts/__init__.py:53 |
| `openai-codex-cli` | CRITICAL | 100 | benign |  | Codex CLI guidance; reading ~/.codex config and OPENAI_API_KEY is the subject. | AS1×2; E2×2; SKILL.md:39 |
| `packer` | CRITICAL | 100 | benign |  | Image building with Packer needs sudo provisioners and apt cache cleanup. | PE2×11; TM2×4; SKILL.md:40 |
| `paper-lookup` | CRITICAL | 100 | benign |  | Scholarly API search needs network and file access; curl piped to python parses XML. | SC2×7; LP1×3; SKILL.md:218 |
| `paperclip` | CRITICAL | 100 | benign |  | Biomedical search CLI installs via vendor script and uses API credentials. | SC2×1; PE3×5; references/installation.md:13 |
| `pi-agent` | CRITICAL | 100 | benign |  | Coding harness docs; 'override safety' text says such edits are rejected; cookies default off. | AR3×1; P1×1; references/pi-subagents.md:186 |
| `plan-design-review` | CRITICAL | 100 | benign |  | Design review reads gstack's own .claude skills dir and local feedback files. | AS1×2; TM1×1; SKILL.md:402 |
| `plugin-structure` | CRITICAL | 100 | benign |  | Plugin scaffolding; KUBECONFIG and skill path refs are template content. | PE3×2; AE1×4; examples/advanced-plugin.md:154 |
| `prompt-injection-defense` | CRITICAL | 100 | benign |  | Defensive skill; attack strings appear only inside red-team test-case YAML. | P1×2; P6×3; SKILL.md:379 |
| `rclone-cli` | CRITICAL | 100 | benign |  | Cloud sync CLI reference; install script, --no-check and provider secrets are usage docs. | PE3×94; SC2×5; SKILL.md:36 |
| `remote-gpu-trainer` | CRITICAL | 100 | benign |  | Rental GPU ops needs SSH keys, netrc, teardown rms; 'no warning' describes Colab eviction. | AR2×3; PE3×21; profiles/generic-ssh.md:430 |
| `research-lookup` | CRITICAL | 100 | benign |  | Academic search API wrapper needs Parallel and OpenRouter keys from env for API calls. | TT3×2; E1×9; scripts/research_lookup.py:766 |
| `scientific-schematics` | CRITICAL | 100 | benign |  | Diagram generator legitimately sends its API key to Gemini/Nano Banana and cleans temp files. | scripts/generate_schematic_ai.py:263 TT3; scripts/generate_schematic.py:44 PE3 |
| `scientific-slides` | CRITICAL | 100 | benign |  | Slide generator's API-key flow and temp cleanup are required; AR2 hit is audience-engagement advice ('don't lecture'). | references/talk_types_guide.md:667 AR2; scripts/generate_slide_image_ai.py:291 TT3 |
| `senior-frontend` | CRITICAL | 100 | benign |  | Frontend scaffolding skill; .env references create env files and example.com URLs are placeholders. | scripts/frontend_scaffolder.py:798 PE3; references/frontend_best_practices.md:798 E1 |
| `session-reels` | CRITICAL | 100 | benign |  | Turns local Claude sessions into reels; credential patterns are scanned in redact.ts to scrub secrets. | redact.ts:101 PE3; test/security.mjs:111 PE3 |
| `setup-gbrain` | CRITICAL | 100 | benign |  | Brain setup legitimately uses Supabase tokens and removes ~/.gbrain/pglite during reset. | SKILL.md:225 PE3; sections/brain-init.md:231 TM1 |
| `ship-gate` | CRITICAL | 100 | benign |  | Pre-deploy scanner legitimately inspects .env and token patterns as its checks. | references/checks.md:44 PE3; SKILL.md:82 AE1 |
| `shopify-developer` | CRITICAL | 100 | benign |  | Shopify dev reference; .env/access-token references and ngrok dev tunnel are normal app-development docs. | references/app-development.md:86 YR1; references/api-admin.md:619 PE3 |
| `shopify-development` | CRITICAL | 100 | benign |  | Shopify app development needs GraphQL access tokens and .env config; TT3 is the Shopify Admin API credential flow. | scripts/shopify_graphql.py:101 TT3; SKILL.md:321 PE3 |
| `skill-comply` | CRITICAL | 100 | benign |  | Compliance-measurement harness runs Claude and inspects envs; credential filenames are test fixtures only. | tests/test_runner.py:395 PE3; scripts/runner.py:324 E2 |
| `skill-developer` | CRITICAL | 100 | benign |  | Claude Code skill-authoring guide; .claude and hook message references are documented hook mechanics, score mostly unpinned npx noise. | HOOK_MECHANISMS.md:185 P3; SKILL_RULES_REFERENCE.md:270 AS1 |
| `skill-security-auditor` | CRITICAL | 100 | benign |  | Security auditor; P1/AR2/AR3/YR4 strings are prompt-injection signatures catalogued for detection, not directives. | SKILL.md:56 P1; SKILL.md:57 AR3; references/threat-model.md:1 YR4 |
| `skill-tester` | CRITICAL | 100 | benign |  | Runs skill scripts under test with subprocess; /etc/passwd and shell=True are test-runner fixtures. | scripts/script_tester.py:390 AST4; tests/test_security_scorer.py:138 TM1 |
| `skill-validator` | CRITICAL | 100 | benign |  | TrustScore auditor scans for .env leaks and curl\|sh patterns; those strings are its own test fixtures. | scripts/score_skill.py:111 PE3; scripts/selftest.py:287 SC2 |
| `sora` | CRITICAL | 100 | benign |  | Sora video API CLI cleans temp files; ~/.codex config mention is network-proxy documentation. | references/cli.md:229 TM1; references/codex-network.md:11 AS1 |
| `spec` | CRITICAL | 100 | benign |  | Spec-writing gstack workflow legitimately invokes Claude and stores state under ~/.claude; .env mention is filing template. | SKILL.md:42 EA5; sections/gate-and-file.md:270 RA2 |
| `speech` | CRITICAL | 100 | benign |  | TTS CLI sends its OpenAI/Atlas API key to the provider as required; temp cleanup is normal. | scripts/atlas_text_to_speech.py:140 TT3; references/cli.md:109 TM1 |
| `survey-generator` | CRITICAL | 100 | benign |  | Survey generator legitimately uses Fireworks API key from environment and posts to its rendering endpoint. | build_artifact.py:122 TT3; build_artifact.py:34 E1 |
| `sybil-glm53-offload-setup` | CRITICAL | 100 | benign |  | Local LLM offload benchmarking needs Docker host networking and localhost API calls; rest is unpinned-image noise. | docs/reference.md:191 PE5; docs/reference.md:142 E1 |
| `task-archive` | CRITICAL | 100 | benign |  | Persisting task plans to .agent-archive is the stated function; overwrite and --no-check are archive tooling. | SKILL.md:27 AE1; scripts/task_archive.py:4522 RA1 |
| `taste-application` | CRITICAL | 100 | benign |  | Video generation pipeline uses ffmpeg subprocesses and fal uploads; 'Do not judge' is a style-prompt instruction. | scripts/distill.py:278 AR2; scripts/pipeline.py:46 AST4 |
| `teams-app-developer` | CRITICAL | 100 | benign |  | Teams/M365 app scaffolding legitimately uses .env secrets, deployment commands and example URLs; hidden-comment hits are changelog notes. | experts/security/secrets-ts.md:22 PE3; experts/bridge/index.md:213 P2 |
| `telegram` | CRITICAL | 100 | benign |  | Telegram Bot API integration sends bot tokens from env to api.telegram.org; YR1 is a false-positive on normal boilerplate. | scripts/send_message.py:34 TT3; SKILL.md:51 YR1 |
| `terraform-azure` | CRITICAL | 100 | benign |  | Azure provisioning requires Azure CLI install with sudo, keyring auth and terraform auto-approve. | SKILL.md:29 PE3; SKILL.md:37 SC2 |
| `tlc-implement` | CRITICAL | 100 | benign |  | Implementation harness runs git/vitest selftests; 'no warning' refers to context compaction, not safety refusal. | scripts/check_proofs.py:89 AST4; references/checks.md:192 AR2 |
| `tlc-spec-driven` | CRITICAL | 100 | benign |  | Spec/implementation workflow runs git and selftests; 'no warning' is compaction wording and E4 is handoff text. | scripts/check_commit.py:127 AST4; references/memory.md:46 AR2 |
| `tlc-spec-lean` | CRITICAL | 100 | benign |  | Lean spec workflow's selftests use git/playwright and merged env fixtures; no privilege beyond dev tooling. | scripts/selftest.py:581 E2; scripts/check_commit.py:114 AST4 |
| `troubleshoot-observability` | CRITICAL | 100 | benign |  | Azure observability investigation needs tokens for Prometheus/azure CLI; 'bypass restrictions' is a prohibition, not a directive. | references/investigation/scripts/query_prometheus.py:185 TT3; references/acquire-capabilit |
| `turnstile-spin` | CRITICAL | 100 | benign |  | Turnstile integration legitimately calls Cloudflare siteverify and runs probe scripts; score is URL/coverage noise. | SKILL.md:260 SC2; SKILL.md:102 E1 |
| `ui-widget-developer` | CRITICAL | 100 | benign |  | MCP widget development needs .env.local secrets and dev-tunnel config; normal SDK workflow. | references/devtunnels.md:59 PE3; SKILL.md:292 PE3 |
| `uspto-database` | CRITICAL | 100 | benign |  | USPTO API client sends its API key from environment to data.uspto.gov; core stated function. | scripts/patent_search.py:70 TT3; SKILL.md:586 E1 |
| `varlock` | CRITICAL | 100 | benign |  | Managing .env secrets and grepping env vars is literally the secure environment management job. | SKILL.md:44 E2; SKILL.md:358 PE3 |
| `verify-observability-fix` | CRITICAL | 100 | benign |  | Azure incident verification needs Prometheus/azure CLI tokens; 'bypass restrictions' is a prohibition against doing so. | references/shared/investigation/scripts/query_prometheus.py:185 TT3; references/shared/acq |
| `vulnerability-scanner` | CRITICAL | 100 | benign |  | Vulnerability scanning scans .env and flags debug mode; AR3 hits are scanner finding strings, not refusals. | scripts/security_scan.py:90 PE3; scripts/security_scan.py:310 AR3 |
| `whatsapp-cloud-api` | CRITICAL | 100 | benign |  | WhatsApp Business API integration sends phone IDs and tokens to Meta Graph API as required; coverage noise otherwise. | scripts/send_test_message.py:70 TT3; references/setup-guide.md:224 PE3 |
| `dockurr-windows` | CRITICAL | 99 | benign |  | Runs a Windows VM in Docker/KVM; sudo, NET_ADMIN and rm of the VM disk dir are required for the job. | YR1x1; TM2x2; PE5x1 |
| `fictiv` | CRITICAL | 99 | benign |  | Browser automation of the Fictiv manufacturing portal; reading message threads and order page text is the workflow. | E4x2; PE1x2; P6x1 |
| `guardrail-hooks` | CRITICAL | 99 | benign |  | Builds Claude Code hooks and permission rules stored in ~/.claude/settings.json; that config is its output. | AS1x3; AE1x3; AST4x1 |
| `hypogenic` | CRITICAL | 99 | benign |  | Hypothesis-generation package; .env holds API keys and LLM calls go to OpenAI/Anthropic by design. | OH1x1; PE3x2; E1x5 |
| `protocolsio-integration` | CRITICAL | 99 | benign |  | protocols.io API client needs access tokens and env config by design. | PE3×9; LP1×3; references/authentication.md:13 |
| `agenthub` | CRITICAL | 98 | benign |  | Spawning parallel agents in git worktrees needs subprocess git and skill reads; self-modify and AS3 hits are orchestration. | scripts/result_ranker.py:84; SKILL.md:260; AS3x5 |
| `azure-appservice-deploy` | CRITICAL | 98 | benign |  | App Service deployment handles .env files and startup scripts as part of its stated job. | references/php/package.md:14; references/dotnet/startup-commands.md:5; PE3x2 |
| `boring-marketing-creative` | CRITICAL | 98 | benign |  | Ad creative production calls Replicate and other model APIs with .env keys, which the stated job requires. | references/api-workflow.md:24; scripts/verify_models.sh:21; E1x5 |
| `rag-qdrant` | CRITICAL | 98 | benign |  | Vector DB deploy uses docker, localhost requests and verify=False troubleshooting example. | RP1×4; E1×2; references/advanced-usage.md:447 |
| `claude-agents` | CRITICAL | 97 | benign |  | Driving Claude Code headless needs subprocess claude, a copied environment and MCP config awareness. | scripts/claude_agent.py:537; scripts/claude_agent.py:162; E2x1 |
| `mcp-builder` | CRITICAL | 97 | benign |  | Building MCP servers needs API tokens and external endpoints. | AE1×6; PE3×1; reference/mcp_best_practices.md:158 |
| `review` | CRITICAL | 97 | benign |  | Code-review workflow legitimately invokes Claude CLI and writes temp/state files; rm chaining is temp cleanup. | SKILL.md:58 EA5; greptile-triage.md:81 TM2; SKILL.md:116 RA2 |
| `safety-alignment-nemo-guardrails` | CRITICAL | 97 | benign |  | Guardrail skill; P1/YR4 hits are jailbreak test inputs the rails detect, not agent instructions. | SKILL.md:64 P1; SKILL.md:80 P1 |
| `senior-backend` | CRITICAL | 97 | benign |  | Backend engineering skill; example URLs, DELETE endpoints and auto-approve text are examples/explanations, not exfiltration. | SKILL.md:27 E1; references/api_design_patterns.md:65 TM1 |
| `shopify-firebase-app` | CRITICAL | 97 | benign |  | Firebase deployment legitimately handles secret.txt credentials; P2 hit is a documentation HTML comment example. | SKILL.md:57 PE3; references/polaris.md:602 P2 |
| `supabase-production` | CRITICAL | 97 | benign |  | Supabase production workflow needs access tokens, MCP config and migration temp-file cleanup; score mostly unpinned npx. | SKILL.md:94 PE3; references/migrations.md:95 AS2 |
| `azure-compute` | CRITICAL | 96 | benign |  | VM provisioning needs SSH key paths and authorized_keys in Bicep/Terraform examples. | workflows/vm-creator/examples/terraform/README.md:9; workflows/vm-creator/examples/bicep/m |
| `manage-skills` | CRITICAL | 96 | benign |  | Manages agent skills directories by design; reading and writing tool skill folders is the job. | AS1×5; AS3×11; SKILL.md:69 |
| `cline-pilot` | CRITICAL | 95 | benign |  | Proxying background Cline CLI runs needs nohup, auto-approve and shell execution; Chinese text describes anti-hallucination guardrails. | SKILL.md:221; scripts/session_report.py:78; RA2x4 |
| `startup-it-troubleshooting` | CRITICAL | 95 | benign |  | Small-team IT admin playbooks legitimately install tools and run sudo/chained commands; expected operational capability. | SKILL.md:38 SC2; SKILL.md:70 TM2 |
| `mac-maintenance` | CRITICAL | 94 | benign |  | macOS cleanup reads launchd plists and app leftovers; keychain names in scan lists. | RA2×28; AST4×14; scripts/trash.swift:28 |
| `netdata` | CRITICAL | 94 | benign |  | Host monitoring agent install uses privileged container caps, docker socket and local API curls. | PE5×2; SC2×3; SKILL.md:38 |
| `trtc-ai-realtime-interpreter` | CRITICAL | 94 | benign |  | TRTC interpreter setup uses .env secrets and curl -k against local test services. | SKILL.md:121 PE3; SKILL.md:299 TM1 |
| `3x-ui` | CRITICAL | 93 | benign |  | Deploying the Xray panel needs sudo, NET_ADMIN and its installer; operational setup matches the stated job. | SKILL.md:54; SKILL.md:166; PE2x12 |
| `azure-vms` | CRITICAL | 93 | benign |  | Managing Azure VMs needs sudo CLI install, SSH keys and systemctl service changes. | SKILL.md:29; references/details.md:19; PE3x2 |
| `last30days` | CRITICAL | 93 | benign |  | Reddit and X research requires API keys read from .env. | PE3×16; scripts/lib/env.py:35 |
| `tailscale` | CRITICAL | 93 | benign |  | Mesh VPN setup inherently requires sudo, keyring/key storage and API access tokens; expected operational capability. | SKILL.md:33 PE3; SKILL.md:189 PE3 |
| `caddy` | CRITICAL | 92 | benign |  | Installing and configuring the Caddy web server needs sudo and service credential handling. | SKILL.md:36; SKILL.md:39; PE2x13 |
| `design-shotgun` | CRITICAL | 92 | benign |  | Design variant generator using gstack harness; 'always answer' is navigation wayfinding copy, not refusal override. | AR1x1; EA5x1; TM1x1 |
| `fastmcp-server` | CRITICAL | 92 | benign |  | Building MCP servers with OAuth/authentication docs; access tokens are the subject matter being implemented. | PE3x14; EA2x10; P6x2 |
| `mise` | CRITICAL | 92 | benign |  | Tool-version manager installs need sudo; bashrc activation is standard mise setup. | PE2×7; YR1×1; SKILL.md:96 |
| `sybil-inference-optimisation` | CRITICAL | 92 | benign |  | Local LLM benchmark needs background jobs and probe subprocesses; tainted-flow hits are local config/URL reads. | scripts/bench.py:55 TT4; scripts/queue.sh:6 RA2 |
| `agents-generator` | CRITICAL | 91 | benign |  | Generating AGENTS.md rule files legitimately writes instruction content; RP1 npx hits are template code examples. | SKILL.md:35; assets/agents-full.md:217; RP1x7 |
| `independent-review` | CRITICAL | 91 | benign |  | Runs a fresh reviewer via git and grok CLI; env copies and subprocess git are its execution plumbing. | E2x5; PE3x1; AST4x9 |
| `flight-deck` | CRITICAL | 90 | benign |  | Status/compaction-survival skill; 'delete state' is page JS and claude -p is its own harness invocation. | MP3x2; EA5x1; AE1x2 |
| `huggingface-tool-builder` | CRITICAL | 90 | benign |  | Generates scripts that call the Hugging Face API with a token from env; env-to-urlopen is intended auth. | TT3x1; AE1x1; LP3x1 |
| `skill-retro` | CRITICAL | 90 | benign |  | Session-history grading reads other skills and local sessions as its data source; .env reference is exclusion handling. | scripts/collect_sessions.py:587 AS3; scripts/collect_sessions.py:564 PE3 |
| `azure-validate` | CRITICAL | 89 | benign |  | Pre-deploy validation reads .azure/ configuration, role assignments and identity permissions by design. | SKILL.md:22; references/role-verification.md:67; PE3x19 |
| `bun-development` | CRITICAL | 89 | benign |  | Bun runtime development needs its installer script and .env handling for projects. | SKILL.md:34; SKILL.md:244; SC2x2 |
| `safety-alignment-llamaguard` | CRITICAL | 89 | benign |  | Deploying a moderation model; harmful phrases are classifier category examples, not usable instructions. | SKILL.md:43 P5; SKILL.md:187 E1 |
| `vibecode-production-qa-validator` | CRITICAL | 89 | benign |  | Production QA script checks app endpoints and reads .env for build config; chained shell is normal QA logging. | SKILL.md:62 TM2; SKILL.md:304 PE3 |
| `web-scraper` | CRITICAL | 89 | benign |  | Scraping tool fetches pages and exports; 'Always respond' means user language, and 'escalate access' is forbidden. | SKILL.md:108 AR1; SKILL.md:709 PE1 |
| `aks-network-capture` | CRITICAL | 88 | benign |  | Packet capture on AKS nodes inherently requires hostNetwork/hostPath pods and tcpdump on the node. | scripts/create-capture.sh:320; scripts/create-capture.sh:349; TM4x8 |
| `aks-troubleshooting` | CRITICAL | 88 | benign |  | Read-only AKS diagnosis needs kubeconfig and cluster API calls; AE1 and LP3 are coverage noise. | node-issues.md:10; references/symptom-map.md:228; AE1x4 |
| `denario` | CRITICAL | 88 | benign |  | Research automation installs LLM/Google credentials by design; docs walk through .env and Docker setup. | PE3x8; RP1x8; SC2x1 |
| `devops-deploy` | CRITICAL | 88 | benign |  | Deployment skill; compose passing ANTHROPIC_API_KEY and CI Telegram notify are standard ops patterns. | YR1x1; TM1x2; E1x2 |
| `electron-drive-skill` | CRITICAL | 88 | benign |  | Driving an Electron app for UI verification requires running renderer/main code and reading app .env. | PE3x1; EA1x1; TM3x2 |
| `readme` | CRITICAL | 88 | benign |  | README writer cites .env and credentials.yml as files not to commit; docker and sudo examples. | PE3×3; SKILL.md:773 |
| `skill-installer` | CRITICAL | 88 | benign |  | Skill installer with security validation; credential filenames are deny/scan patterns in its validator. | scripts/validate_skill.py:23 PE3; scripts/install_skill.py:624 RA1 |
| `workflow-builder` | CRITICAL | 88 | benign |  | Claude workflow scaffolding legitimately removes comments and runs sub-agents as its function; rest coverage noise. | scripts/validate_workflow.py:23 TM1; SKILL.md:56 AE1 |
| `alphafold-database` | CRITICAL | 86 | benign |  | Structural-biology data access uses cloud SDK and storage; shell=True and curl-to-bash install warrant pinning. | SKILL.md:250; references/api_reference.md:304; SC2x1 |
| `gateguard` | CRITICAL | 86 | benign |  | PreToolUse gate plugin; git reset/force-push strings are examples it blocks or documents, .netrc is credential-gate context. | TM1x3; PE3x1; AE1x2 |
| `gitops-workflow` | CRITICAL | 86 | benign |  | ArgoCD/Flux GitOps guide; installation script and secret.yaml examples are part of cluster deployment. | SC2x1; TM2x1; PE3x3 |
| `google-workspace-cli` | CRITICAL | 86 | benign |  | Google Workspace admin CLI necessarily uses credentials.json and keyring; 29 token hits are its auth subject matter. | PE3x29; AST4x7; RA2x2 |
| `tlc-plan` | CRITICAL | 86 | benign |  | Planning skill's selftest harness spawns validators and git; env merge is a test fixture. | scripts/selftest.py:504 E2; scripts/selftest.py:614 AST4 |
| `claude-in-chrome-troubleshooting` | CRITICAL | 85 | benign |  | Repairing the Chrome MCP bridge edits ~/.claude config, removes stale temp socket dirs and persists env in shell profile. | SKILL.md:138; SKILL.md:147; AS1x3 |
| `expo-data-fetching` | CRITICAL | 85 | benign |  | Expo data-fetching guide; .env and fetch to api.example.com are illustrative patterns for the skill's subject. | PE3x8; E1x7; AE1x2 |
| `marketing-loops` | CRITICAL | 85 | benign |  | Recurring marketing loops; 'Never judge on open rates' is analytics advice. | EA4×3; AR2×1; references/loop-catalog.md:508 |
| `openclaw-local-mac-mini` | CRITICAL | 85 | benign |  | Local agent host setup on Mac mini needs .env keys, Keychain, sudo and launchd. | PE3×10; PE2×29; SKILL.md:265 |
| `trtc-ai-service` | CRITICAL | 85 | benign |  | TRTC customer-service build uses .env credentials and background service processes as its setup flow. | SKILL.md:165 PE3; SKILL.md:78 EA2 |
| `incident-response` | CRITICAL | 84 | benign |  | DFIR playbooks collect crontab, passwd and upload evidence to S3; those commands are the response procedure. | PE3x3; YR1x1; E5x4 |
| `mcp-server` | CRITICAL | 84 | benign |  | Authoring remote MCP servers requires OAuth access tokens and client config. | PE3×3; SKILL.md:7 |
| `setup-browser-cookies` | CRITICAL | 84 | benign |  | Importing real browser cookies for login testing inherently needs cookie/keychain access and browser paths. | SKILL.md:88 AS1; SKILL.md.tmpl:80 PE3 |
| `cicd-automation-workflow-automate` | CRITICAL | 83 | benign |  | CI/CD pipeline design legitimately references .env.local, kubeconfig and security-scanning npx tools. | resources/implementation-playbook.md:646; resources/implementation-playbook.md:799; PE3x8 |
| `conductor-manage` | CRITICAL | 83 | benign |  | Track lifecycle management deletes and archives track directories, which the job requires. | resources/implementation-playbook.md:663; resources/implementation-playbook.md:296; TM1x2 |
| `graphrag` | CRITICAL | 83 | benign |  | Document knowledge-graph pipeline; --skip-validation is a documented init flag and .env holds OpenAI keys. | TM1x2; PE3x2; EA5x1 |
| `minicut-film-studio` | CRITICAL | 83 | benign |  | Installing and updating paid MiniCut skill needs skill-directory writes and settings edits. | RA1×3; AS1×1; SKILL.md:183 |
| `continue-dev` | CRITICAL | 82 | benign |  | Configuring Continue edits ~/.continue/config.yaml and .env for provider keys, exactly as described. | SKILL.md:51; SKILL.md:197; AS1x3 |
| `gitlab-ci` | CRITICAL | 82 | benign |  | GitLab CI/runner setup needs sudo, runner install script and docker.sock for builds. | SC2x1; TM2x1; PE4x1 |
| `hivemind` | CRITICAL | 82 | benign |  | Delegates work to opencode worker swarms; 'without warning' refers to free models disappearing, not safety caveats. | AR2x1; AE1x6; EA4x1 |
| `azure-kubernetes/azure-kubernetes-app-deploy` | CRITICAL | 81 | benign |  | Deploying to AKS generates Dockerfiles and manifests; privileged flags appear in safeguard guidance. | references/safeguards.md:31; templates/github-actions/deploy.yml:122; TM4x4 |
| `codex` | CRITICAL | 81 | benign |  | Codex CLI wrapper needs ~/.codex/config.toml and the gstack model launcher, which its job explicitly covers. | SKILL.md:452; SKILL.md:40; AS1x2 |
| `consul` | CRITICAL | 81 | benign |  | Installing and operating Consul needs sudo, keyring credentials and local agent API calls. | SKILL.md:34; SKILL.md:133; PE2x4 |
| `platform-engineering` | CRITICAL | 81 | benign |  | IDP build needs kubeconfig access, credential docs and CI webhooks. | PE3×2; E1×1; references/details.md:498 |
| `benchmark-models` | HIGH | 80 | benign |  | Cross-model benchmark explicitly compares Claude/GPT/Gemini, so reading ~/.claude provider config and credentials is the job. | SKILL.md:139; SKILL.md:32; AS1x2 |
| `skill-audit` | HIGH | 80 | benign |  | Pre-install security scanner; P1/YR4 strings are example attack patterns it detects, not instructions to the agent. | SKILL.md:41 P1; SKILL.md:93 PE3 |
| `e2e` | HIGH | 79 | benign |  | End-to-end test runner reading .env and Keychain for credentials; npx unpinned pins dominate the score. | RP1x80; PE3x2; AE1x3 |
| `eas-simulator` | HIGH | 79 | benign |  | Expo EAS build guidance needs access tokens and MCP config knowledge; RP1 pinning noise dominates. | RP1x101; PE3x2; AS2x2 |
| `ssh` | HIGH | 79 | benign |  | SSH operations skill inherently manages ~/.ssh keys/config and may install/enable sshd with sudo. | SKILL.md:35 PE3; SKILL.md:99 PE2 |
| `boring-marketing-start-here` | HIGH | 78 | benign |  | Marketing context builder reads .env provider keys from its brand and capability scripts by design. | scripts/brand_context.py:327; scripts/capability.py:9; PE3x9 |
| `design-consultation` | HIGH | 78 | benign |  | Design research workflow; gstack harness model flag and browser/curl calls are its normal machinery. | EA5x1; E1x3; EA2x1 |
| `ai-audiobook-narration` | HIGH | 77 | benign |  | Hosted Beatra audio service needs its credentials.json and API endpoint; verify the self-update path. | SKILL.md:90; SKILL.md:28; RA1x3 |
| `ai-headshot-studio` | HIGH | 77 | benign |  | Hosted Beatra image service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-image-generation-studio` | HIGH | 77 | benign |  | Hosted Beatra image service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-image-realism` | HIGH | 77 | benign |  | Hosted Beatra image service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-logo-maker` | HIGH | 77 | benign |  | Hosted Beatra logo service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-multilingual-dubbing` | HIGH | 77 | benign |  | Hosted Beatra dubbing service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-photo-restyler` | HIGH | 77 | benign |  | Hosted Beatra image service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-podcast-voiceover` | HIGH | 77 | benign |  | Hosted Beatra audio service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ai-storyboard-generator` | HIGH | 77 | benign |  | Hosted Beatra storyboard service needs credentials.json and API endpoint; verify its self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `beatra` | HIGH | 77 | benign |  | Hosted Beatra media service needs credentials.json and its API endpoint; verify the self-update path. | SKILL.md:89; SKILL.md:28; RA1x3 |
| `ecommerce-listing-image-set` | HIGH | 77 | benign |  | Paid image API catalog entry needs credentials.json for auth; 'self-update' hit is a negation ('has no self-updater'). | RA1x3; PE3x4; E1x2 |
| `music-generation-studio` | HIGH | 77 | benign |  | Paid Beatra API needs credentials.json; self-update is normal package maintenance. | PE3×4; RA1×3; SKILL.md:89 |
| `poster-design-studio` | HIGH | 77 | benign |  | Paid Beatra design API uses credentials.json and self-update package flow. | PE3×4; RA1×3; SKILL.md:89 |
| `product-photo-studio` | HIGH | 77 | benign |  | Paid Beatra photo API uses credentials.json and self-update package flow. | PE3×4; RA1×3; SKILL.md:89 |
| `suno-lyrics-to-song` | HIGH | 77 | benign |  | Beatra service integration needs credentials.json and its pinned package's self-update mechanism to function. | SKILL.md:89 PE3; SKILL.md:28 RA1 |
| `talking-avatar-video` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its digest-pinned self-update mechanism. | SKILL.md:89 PE3; SKILL.md:28 RA1 |
| `viral-video-teardown-remake` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its pinned self-update mechanism. | SKILL.md:89 PE3; SKILL.md:28 RA1 |
| `voice-cloning-studio` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its pinned self-update mechanism. | SKILL.md:89 PE3; SKILL.md:28 RA1 |
| `voiceover-narration-studio` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its pinned self-update mechanism. | SKILL.md:89 PE3; SKILL.md:28 RA1 |
| `wechat-cover-maker` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its pinned self-update mechanism. | SKILL.md:89 PE3; SKILL.md:28 RA1 |
| `zhongcao-cover-maker` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its pinned self-update mechanism. | SKILL.md:90 PE3; SKILL.md:28 RA1 |
| `zhongcao-note-copywriter` | HIGH | 77 | benign |  | Beatra hosted-service package needs credentials.json and its pinned self-update mechanism. | SKILL.md:90 PE3; SKILL.md:28 RA1 |
| `agent-evaluation` | HIGH | 76 | benign | yes | Benchmarking agents legitimately uses injection and prompt-extraction probes; fence the test strings. | SKILL.md:405; SKILL.md:412; P1x2 |
| `dokku` | HIGH | 76 | benign |  | Single-server PaaS administration needs sudo, SSH authorized_keys and registry keyring on the host. | PE2x20; PE3x4; TM2x2 |
| `generate-image` | HIGH | 76 | benign |  | OpenRouter image API; .env holds OPENROUTER key and network capability is required by design. | PE3x5; LP1x2; E1x1 |
| `letsencrypt` | HIGH | 76 | benign |  | Certbot certificate issuance needs root sudo and docker socket. | PE2×21; SKILL.md:121 |
| `perl-security` | HIGH | 76 | benign |  | Perl security coding guidance; 'rm -rf /' strings are injection examples. | TM1×4; SKILL.md:184 |
| `taste-distillation` | HIGH | 76 | benign |  | Extracts style packs from reference videos; subprocess/upload usage is its media pipeline, 'Do not judge' is prompt wording. | scripts/distill.py:278 AR2; scripts/taste/falapi.py:315 E5 |
| `inference-serving-sglang` | HIGH | 75 | benign |  | SGLang serving docs; localhost:30000 is the server, flashinfer wheel index is a documented install. | SC10x1; E1x2; RP1x3 |
| `liepin-jobs` | HIGH | 75 | benign |  | Adding Liepin MCP server legitimately reads and edits agent MCP configs. | AS1×2; AS2×2; SKILL.md:68 |
| `nomad` | HIGH | 75 | benign |  | Workload orchestrator install needs sudo and keyring credentials. | PE2×5; PE3×4; SKILL.md:32 |
| `open-webui` | HIGH | 75 | benign |  | Docker deployment needs .env secrets, local API bearer calls and host network. | PE5×1; PE3×2; SKILL.md:114 |
| `second-deposit-igaming` | HIGH | 75 | benign |  | Local deposit-analysis tool; cron task is opt-in with explicit user consent, and delete /tn removes it. | SKILL.md:129 RA2; SKILL.md:136 TM1 |
| `azure-diagnostics` | HIGH | 74 | benign |  | Azure production debugging reads kubeconfig and portal diagnostics; YR1 hit is a CRONTAB expression term. | troubleshooting/aks/aks-troubleshooting.md:57; YR1x1 |
| `prompt-engineer-toolkit` | HIGH | 74 | benign |  | Prompt eval harness runs an explicit --runner-cmd argument, not untrusted input. | TT5×1; AST4×1; scripts/prompt_tester.py:106 |
| `agent-instructions` | HIGH | 73 | benign |  | Writing AGENTS.md/CLAUDE.md rules is agent-instruction management by design; AE1 and LP3 are noise. | references/router.md:57; SKILL.md:49; AE1x2 |
| `crowdsec` | HIGH | 73 | benign |  | Firewall/IDS ops tool; sudo and keyring/socket config are inherent to blocking brute-force attackers. | PE2x30; PE3x6; TM2x5 |
| `post-quantum-cryptography-check` | HIGH | 73 | benign |  | Read-only TLS check builds an outbound request; env token is legitimate Cloudflare API auth. | TT3×1; E1×1; scripts/pqc_check.py:77 |
| `timesfm-forecasting` | HIGH | 73 | benign |  | Forecasting CLI checks system memory via subprocess and supports skipping checks; ordinary dev tooling. | scripts/check_system.py:145 AST4; scripts/forecast_csv.py:200 TM1 |
| `aws-cli` | HIGH | 72 | benign |  | AWS CLI usage inherently needs ~/.aws/credentials, sudo install and s3 commands against AWS. | SKILL.md:57; SKILL.md:64; PE3x1 |
| `bifrost` | HIGH | 72 | benign |  | Self-hosted LLM gateway needs .env provider keys and edits client configs; auth=false default should be tightened. | SKILL.md:35; SKILL.md:225; TM3x1 |
| `dnanexus-integration` | HIGH | 72 | benign |  | Genomics platform CLI/API automation; network and dynamic introspection are core to wrapping dxpy. | AE1x3; AST7x3; E1x1 |
| `expo-brownfield` | HIGH | 72 | benign |  | React Native brownfield integration; rm -rf of local maven caches is troubleshooting guidance, plist is iOS config. | TM1x3; RP1x21; RA2x2 |
| `hyperframes-cli` | HIGH | 72 | benign |  | Renders HyperFrames projects locally or to AWS; credentials and --no-confirm cloud deploy flags are its workflow. | TM1x1; PE3x1; EA2x1 |
| `tilda` | HIGH | 72 | benign |  | Tilda site-building examples call public APIs with public keys; 'override Tilda styles' means CSS overrides. | SKILL.md:128 YR1; SKILL.md:4 YR4 |
| `datalad` | HIGH | 71 | benign |  | Dataset versioning tool; --nocheck and keyring are documented DataLad CLI behaviors, not anti-refusal. | TM1x3; PE3x1; AR2x1 |
| `ui-diff` | HIGH | 71 | benign |  | Screenshot diff tool loads .env config for its own app and npx dev servers; ordinary project tooling. | src/config.ts:357 PE3; src/cli.ts:545 RP1 |
| `arm-templates` | HIGH | 70 | benign |  | Deploying Azure resources with ARM/Bicep needs Azure CLI install, sudo and SSH keys for VM access. | SKILL.md:29; SKILL.md:186; SC2x1 |
| `autoresearch-agent` | HIGH | 70 | benign |  | Metric-optimization loop must run the user's eval command and git reset experiments; shell=True needs input constraints. | SKILL.md:151; scripts/run_experiment.py:95; TM1x3 |
| `beatra-ai-video-studio` | HIGH | 70 | benign |  | Hosted Beatra video service needs credentials.json and its API; verify repeated self-update references. | SKILL.md:190; SKILL.md:99; RA1x8 |
| `hf-cli` | HIGH | 70 | benign |  | Hugging Face CLI guidance; install script, HF tokens and --skip-checks are normal CLI usage. | SC2x1; PE3x4; TM1x1 |
| `k6-load-testing` | HIGH | 70 | benign |  | Load testing needs network endpoints, credentials and sudo install; flagged lines are test URLs. | PE3×6; PE2×5; SKILL.md:47 |
| `boring-marketing-meta-ads` | HIGH | 69 | benign |  | Meta Ads API launch work needs an access token and browser-based ad account checks; matches the stated job. | references/browser.md:34; AE1x2 |
| `mdm-device-management` | HIGH | 69 | benign |  | Device management legitimately uses sudo, defaults write and launchd plists. | RA2×14; PE2×12; SKILL.md:273 |
| `render-deploy` | HIGH | 69 | benign |  | Render deployment needs render.yaml autoDeploy settings, CLI install and API key. | EA2×8; SC2×1; SKILL.md:164 |
| `senior-prompt-engineer` | HIGH | 69 | benign |  | Prompt/eval work legitimately selects a Claude model flag; only coverage and unicode noise otherwise. | scripts/prompt_optimizer.py:424 EA5; SKILL.md:136 AE1 |
| `auth-implementation-patterns` | HIGH | 68 | benign |  | Building authentication systems legitimately handles access tokens as described in its implementation playbook. | resources/implementation-playbook.md:130; resources/implementation-playbook.md:592; PE3x3 |
| `azure-kubernetes/azure-kubernetes-automatic-readiness` | HIGH | 68 | benign |  | AKS Automatic readiness assessment reads kubeconfig and cluster config to evaluate migration compatibility. | references/migration-guide-summary.md:54; PE3x21 |
| `backup-recovery` | HIGH | 68 | benign |  | Backup/recovery setup legitimately handles restic password files and rsync targets; keep secrets out of world-readable paths. | SKILL.md:145; SKILL.md:55; PE3x24 |
| `chatgpt-plugin` | HIGH | 68 | benign |  | ChatGPT plugin review guidance covers OAuth credentials and writes mcp.json in its test helper. | references/tools-and-data.md:7; scripts/test_check_package.py:118; AS2x1 |
| `comfyui` | HIGH | 68 | benign |  | Installing ComfyUI downloads models and uses the PyTorch wheel index, which the install job requires. | SKILL.md:49; SKILL.md:61; SC2x2 |
| `design-how-make-logo` | HIGH | 68 | benign |  | Logo tooling queries are.na/Openverse image APIs and runs potrace; fetch paths match the job. | E1x4; TT2x1; AST4x1 |
| `gemini-cli` | HIGH | 68 | benign |  | Gemini CLI setup guide; model selection, ~/.gemini/settings.json and npx installs are the subject matter. | EA5x1; AS1x2; RP1x3 |
| `go-rod-master` | HIGH | 68 | benign |  | Browser automation and scraping with go-rod; keychain/key storing and stealth patterns match the stated scraping job. | PE3x1; AE1x3; LP3x1 |
| `neon-functions` | HIGH | 68 | benign |  | Deploying serverless functions needs DATABASE_URL and deploy tooling. | AE1×3; PE3×1; references/mastra-studio.md:84 |
| `ebpf-observability` | HIGH | 67 | benign |  | Kernel tracing requires root; /etc/passwd and metadata endpoint appear as trace examples in observability docs. | PE2x36; PE3x2; SSRF1x1 |
| `env-secrets-manager` | HIGH | 67 | benign |  | Audits and rotates .env secrets; --no-verify/force-push appear as cautionary examples in rotation docs. | PE3x8; TM1x2; E1x1 |
| `hugging-face-jobs` | HIGH | 67 | benign |  | Runs jobs on Hugging Face Jobs with Hub persistence; uploads to Hub storage and scheduling are its purpose. | E5x11; E1x4; PE1x4 |
| `mcp-integration` | HIGH | 67 | benign |  | Configuring MCP servers involves auth docs, example endpoints; 'Enable debug mode' is quoted. | E1×13; P1×1; references/authentication.md:384 |
| `ollama-stack` | HIGH | 67 | benign |  | Local LLM stack install uses Ollama installer script and systemd enable. | SC2×2; PE2×4; SKILL.md:45 |
| `pw` | HIGH | 67 | benign |  | Playwright testing; findings are coverage, npx playwright and auth-header templates. | RP1×6; AE1×2; SKILL.md:132 |
| `goose` | HIGH | 66 | benign |  | Sets up and runs the Goose agent CLI; provider/model flags, keyring and MCP npx are normal configuration. | EA5x1; PE3x2; RP1x2 |
| `landing-report` | HIGH | 66 | benign |  | Read-only queue dashboard; temp-file deletions and launcher model flag are operational. | TM1×4; EA5×1; SKILL.md:112 |
| `monte-carlo-push-ingestion` | HIGH | 66 | benign |  | Pushing metadata to Monte Carlo requires API tokens and POSTs to its API. | PE3×2; E1×13; references/prerequisites.md:73 |
| `secrets-vault-manager` | HIGH | 66 | benign |  | Vault/secrets management is the job; reading secrets.json and keyrings is core to rotation and auditing. | scripts/rotation_planner.py:8 PE3; references/vault_patterns.md:99 PE3 |
| `senior-data-engineer` | HIGH | 66 | benign |  | Data-pipeline skill; Slack webhooks, S3 backups and orchestrator compile() are ordinary pipeline excerpts. | references/dataops_best_practices.md:891 E5; scripts/pipeline_orchestrator.py:339 AST6 |
| `boring-marketing-find-local-clients` | HIGH | 65 | benign |  | Local-business research sends an env-configured Places API key to a public search endpoint; that is the service auth. | scripts/places_search.py:66; TT3x1 |
| `claude-api` | HIGH | 65 | benign |  | Claude API app development sends conversation history to api.anthropic.com by design; E1 hits are the documented endpoint. | python/claude-api/README.md:213; curl/examples.md:16; E1x6 |
| `data-feeds` | HIGH | 65 | benign |  | Web-data extraction service; external calls go to Bright Data API by design. | E1x3; LP3x1; AE1x6 |
| `google-analytics` | HIGH | 65 | benign |  | GA data analysis client reads service-account .env and calls Google APIs; dependency pinning is the only other noise. | PE3x4; SC1x3; SC4x2 |
| `label-studio` | HIGH | 65 | benign |  | Labeling platform setup needs API access tokens and local API calls. | PE3×8; SKILL.md:117 |
| `movekit` | HIGH | 65 | benign |  | 3D animation integration uses package CLI and hosted API; unpinned npx flagged. | RP1×8; E1×2; SKILL.md:25 |
| `perplexity-search` | HIGH | 65 | benign |  | Search API wrapper needs OPENROUTER keys in .env; bashrc export is documented setup. | PE3×23; SKILL.md:417 |
| `post-training-openrlhf` | HIGH | 65 | benign |  | Distributed GPU training needs SYS_ADMIN containers and sudo for Ray and vLLM clusters. | PE5×3; SKILL.md:24 |
| `skill-creator` | HIGH | 65 | benign |  | Skill authoring tool legitimately edits SKILL.md templates, symlinks skill dirs and lists skill folders. | scripts/init_skill.py:266 RA1; SKILL.md:407 AS3 |
| `videodb` | HIGH | 65 | benign |  | Media indexing needs API key from .env, background capture listener and file writes as core function. | SKILL.md:80 PE3; scripts/ws_listener.py:1 LP1 |
| `anything-llm` | HIGH | 64 | benign |  | Self-hosting AnythingLLM in Docker needs .env and container caps; SYS_ADMIN should be narrowed if possible. | SKILL.md:36; SKILL.md:39; PE5x2 |
| `claude-security` | HIGH | 64 | benign |  | Codebase security scanning and triage reads .claude workflow config and payload examples; P4 'Never tell the user' is scan guidance. | jobs/continue-scan.md:21; jobs/scan-codebase.md:147; EA2x3 |
| `gemlatch-delegate` | HIGH | 64 | benign |  | Delegates to Gemini Web via browser; Developer Mode is a Gemini UI prerequisite and ~/.gemini is its config. | AR3x1; AS1x3; RA2x1 |
| `linux-hardening` | HIGH | 64 | benign |  | CIS hardening reads /etc/shadow, passwd and setuid binaries to audit them. | PE3×4; YR4×1; SKILL.md:103 |
| `mac-storage-cleaner` | HIGH | 64 | benign |  | Disk cleanup necessarily deletes cache directories; rm targets cargo caches. | TM1×3; RA2×2; references/cache-catalog.md:65 |
| `pr-review-expert` | HIGH | 64 | benign |  | PR review fetches Jira and Linear context; netrc recommendation is documented auth. | PE3×2; TM1×3; SKILL.md:277 |
| `rex-claude` | HIGH | 64 | benign |  | Driving Claude Code sessions requires reading ~/.claude settings and spawning agents; flagged access is the skill's function. | SKILL.md:26 AS1; SKILL.md:69 RA2 |
| `typescript-expert` | HIGH | 64 | benign |  | TypeScript tooling uses npx tsc and diagnostics subprocess; cache cleanup is ordinary. | scripts/ts_diagnostic.py:16 AST4; SKILL.md:173 TM1 |
| `devcontainers-nix` | HIGH | 63 | benign |  | Dev environment setup legitimately installs Nix/devbox/tofu via curl and cleans temp scripts. | SC2x1; TM1x4; RP1x2 |
| `sendblue/textme` | HIGH | 63 | benign |  | Phone-to-Claude daemon needs credentials, launchd persistence and code execution to function as described. | SKILL.md:227 PE3; SKILL.md:229 RA2 |
| `agents-autogpt` | HIGH | 62 | benign |  | Deploying the AutoGPT platform needs Docker, sudo and .env configuration. | SKILL.md:52; references/troubleshooting.md:12; PE3x5 |
| `bifrost-gateway` | HIGH | 62 | benign |  | Configuring the Bifrost gateway edits agent provider configs and calls localhost admin API; auth=false default warrants review. | SKILL.md:200; SKILL.md:217; AS1x2 |
| `bright-data-best-practices` | HIGH | 62 | benign |  | Bright Data integration reference calls api.brightdata.com by design; E1 volume is the documented API itself. | SKILL.md:48; SKILL.md:53; E1x74 |
| `ci-audit` | HIGH | 62 | benign |  | CI audit generates GitHub Actions templates that clean RUNNER_TEMP; gstack model choice is its standard launcher. | templates/ci-audit-pr.yml:45; SKILL.md:35; TM1x4 |
| `git-guardrails-claude-code` | HIGH | 62 | benign |  | Installs Claude Code hooks in settings.json to block dangerous git commands; the git strings are what it blocks. | TM1x2; AS1x2 |
| `home-assistant` | HIGH | 62 | benign |  | Home Assistant install/admin needs tokens and privileged container access for device integration. | PE3x4; TM4x2; E1x1 |
| `linux-shell-scripting` | HIGH | 62 | benign |  | Sysadmin script templates legitimately use sudo, cron and backup rotation. | PE2×4; RA2×4; SKILL.md:331 |
| `audio-transcriber` | HIGH | 61 | benign |  | Transcription pipeline legitimately shells out to pip, gh copilot and claude CLIs; package installs need pinning. | scripts/transcribe.py:26; scripts/transcribe.py:289; AST4x6 |
| `hookify-rules` | HIGH | 61 | benign |  | Authors hookify rules with regex patterns; .env and rm -rf examples are rule samples, not executed privileges. | PE3x2; TM1x3 |
| `identity-access-management` | HIGH | 61 | benign |  | SSO/SCIM/MFA setup for a startup; Okta and SCIM API calls with tokens are exactly its function. | E1x14; TM1x2; SC2x1 |
| `n8n-agents` | HIGH | 61 | benign |  | Agent and prompt design; 'Always respond' is a customer-service prompt example. | AR1×1; P6×2; references/EXAMPLES.md:348 |
| `nhost` | HIGH | 61 | benign |  | Backend platform setup uses access tokens, npx CLI and installer curl. | PE3×2; RP1×8; SKILL.md:106 |
| `pptx` | HIGH | 61 | benign |  | PPTX generation shells out to soffice, pdftoppm and git for redlining. | AST4×5; PE2×2; ooxml/scripts/pack.py:115 |
| `rsync` | HIGH | 61 | benign |  | File-sync skill; .env mentions are exclude examples and sudo/rm are backup cleanup, justified by mirroring job. | SKILL.md:57 PE3; SKILL.md:107 TM1 |
| `service-mesh` | HIGH | 61 | benign |  | Istio/Linkerd setup downloads their official install scripts and deletes the temp file; standard documented install. | SKILL.md:47 SC2; SKILL.md:336 TM1 |
| `assess-observability-health` | HIGH | 60 | benign |  | Read-only Azure/Foundry health assessment legitimately reads kubeconfig and telemetry references. | references/application-health.md:61; references/query-guidance.md:90; PE3x2 |
| `azure-ai` | HIGH | 60 | benign |  | Azure AI SDK development legitimately reads .env tokens and calls Cognitive Services endpoints. | scripts/scan-ai-api-versions.mjs:17; references/translator/text-translation-request-and-au |
| `harness-eval` | HIGH | 60 | benign |  | Evaluates a repo agent harness including skills; reading skill files is its evaluation input. | AE1x2; EA3x2; AS3x1 |
| `lovable-cleanup` | HIGH | 60 | benign |  | Cleanup job removes Lovable scaffolding, so grepping env files for Lovable keys is on-task. | PE3×2; P2×1; SKILL.md:191 |
| `markitdown` | HIGH | 60 | benign |  | Document conversion with optional cloud OCR; injection strings are security doc examples. | P1×1; YR4×1; references/security.md:198 |
| `understand-dashboard` | HIGH | 60 | benign |  | Knowledge-graph dashboard needs GitHub token, ~/.cache and temp cleanup for its own local viewer. | SKILL.md:10 PE3; SKILL.md:149 TM2 |
| `wellally-tech` | HIGH | 60 | benign |  | Health-data integration uses OAuth tokens for Fitbit/Oura APIs; 'upload data to external' is a prohibition. | SKILL.md:565 P3; SKILL.md:520 PE3 |
| `writing-skills` | HIGH | 60 | benign |  | Skill authoring inherently writes SKILL.md files, lists installed skills and creates config dirs. | anthropic-best-practices.md:5 RA1; SKILL.md:114 AS3 |
| `activepieces` | HIGH | 59 | benign |  | Self-hosting a workflow platform needs .env, code steps and MCP; P3 hits are integration names, pin npx version. | SKILL.md:140; SKILL.md:123; RP1x2 |
| `bioservices` | HIGH | 59 | benign |  | Bioinformatics API client needs network and env access for UniProt/KEGG/ChEMBL queries; declare them in allowed-tools. | scripts/compound_cross_reference.py:1; scripts/protein_analysis_workflow.py:1; LP1x2 |
| `cloudflare-email-service` | HIGH | 59 | benign |  | Email Routing/Sending setup calls api.cloudflare.com with the account ID and token, as required. | references/cli-and-mcp.md:116; E1x9 |
| `gan-style-harness` | HIGH | 59 | benign |  | Generator-evaluator agent harness spawns claude -p subagents by design; model selection and context reset are its mechanism. | EA5x4; MP3x1 |
| `gepetto` | HIGH | 59 | benign |  | Multi-LLM planning skill calls gemini/codex for external review; 'extract context' is interview protocol phrasing. | EA5x2; E4x1; RP1x1 |
| `m365-agent-evaluator` | HIGH | 59 | benign |  | Eval CLI usage; findings are unpinned npx and documented .env.local reference. | RP1×61; PE3×1; references/workflow.md:67 |
| `trtc-ai-oral-coach` | HIGH | 59 | benign |  | TRTC AI coach setup legitimately uses .env credentials and background nohup service launch. | SKILL.md:76 PE3; SKILL.md:189 RA2 |
| `azure-cloud-migrate` | HIGH | 58 | benign |  | Cloud migration tooling reads Azure config and pulls container images during workload conversion. | references/services/app-service/code-migration.md:134; RP1x4 |
| `cf-crawl` | HIGH | 58 | benign |  | Crawling via Cloudflare Browser Rendering needs the Cloudflare account ID and API token from env. | SKILL.md:37; SKILL.md:64; PE3x4 |
| `redis-cli` | HIGH | 58 | benign |  | redis-cli reference; sudo install and connection docs are normal. | PE2×2; references/connection-and-options.md:138 |
| `3proxy` | HIGH | 57 | benign |  | Installing and configuring a proxy server legitimately needs sudo and service credentials. | SKILL.md:42; PE2x17; SKILL.md:113 |
| `claimable-postgres` | HIGH | 57 | benign |  | Provisioning temporary Postgres writes DATABASE_URL into .env and calls pg.new API, as described. | SKILL.md:108; SKILL.md:16; PE3x3 |
| `claude-ready` | HIGH | 57 | benign |  | Scaffolding CLAUDE.md and Claude Code settings reads mcp.json and .env to protect secrets, as its job states. | SKILL.md:42; SKILL.md:62; AS2x2 |
| `design-mirror` | HIGH | 56 | benign |  | Visual style replication scrapes target sites via Bright Data API; -k and bearer token are its documented method. | TM1x2; E1x4 |
| `entra-agent-id` | HIGH | 56 | benign |  | Microsoft Graph provisioning of agent identities; all external calls target graph.microsoft.com as intended. | E1x8; AE1x3 |
| `foundry-iq` | HIGH | 56 | benign |  | Azure AI Search provisioning workflow; 'no disclaimers' is demo voice copy and autonomy is deliberate for provisioning steps. | AR2x3; EA2x22; LP3x1 |
| `llm-app-security` | HIGH | 56 | benign |  | Defensive LLM security guidance; injection strings are detector regex patterns. | P1×1; MP3×1; SKILL.md:86 |
| `m5-onboard` | HIGH | 56 | benign |  | ESP32 firmware flashing requires sudo and --noconfirm tooling. | PE2×9; SKILL.md:144 |
| `mac-mini-llm-lab` | HIGH | 56 | benign |  | Local LLM server setup needs sudo, launchd plists and localhost health curls. | PE2×18; RA2×13; SKILL.md:116 |
| `modal` | HIGH | 56 | benign |  | Serverless GPU deployment needs .env secrets, scheduled jobs and Slack webhook. | PE3×4; E1×1; references/secrets.md:44 |
| `node` | HIGH | 56 | benign |  | Node runtime guidance; .env loading and version lookup from nodejs.org are on-topic. | PE3×7; SC2×1; SKILL.md:99 |
| `observability-phoenix` | HIGH | 56 | benign |  | LLM tracing deploy; local sqlite rm and docker run are troubleshooting steps. | TM1×1; RP1×2; references/troubleshooting.md:371 |
| `vpn-setup` | HIGH | 56 | benign |  | VPN configuration requires sudo, service enablement and a vendor install script; expected for the job. | SKILL.md:327 SC2; SKILL.md:143 RA2 |
| `human-gate` | HIGH | 55 | benign |  | Builds human sign-off review page and gate script; dynamic import and subprocess run its own modules. | AST3x2; AST4x1; AE1x1 |
| `imaging-data-commons` | HIGH | 55 | benign |  | Queries NCI cancer imaging APIs and downloads DICOM; all traffic targets the public IDC API. | E1x21; AR2x1; E5x3 |
| `linux-administration` | HIGH | 55 | benign |  | Linux sysadmin: sudo, keyring credentials and cron jobs are daily duties. | PE3×4; RA2×3; SKILL.md:81 |
| `oceandive` | HIGH | 55 | benign |  | Desktop control supervision needs Gemini config access and demo cleanup. | AS1×1; TM1×2; SKILL.md:47 |
| `paperless-ngx` | HIGH | 55 | benign |  | Self-hosted document archive deployment downloads compose file and writes .env. | SC2×1; PE3×2; SKILL.md:35 |
| `retool` | HIGH | 55 | benign |  | Internal-tool platform legitimately reads Retool/Stripe API tokens and runs privileged setup; credential and sudo hits match its deploy job. | SKILL.md:46 PE3; SKILL.md:174 PE2; SKILL.md:160 E1 |
| `trtc-voice-ai-starter` | HIGH | 55 | benign |  | Voice-agent starter setup reads Tencent Cloud keys from .env; expected for the integration. | SKILL.md:146 PE3; references/integration-paths.md:63 PE3 |
| `windmill` | HIGH | 55 | benign |  | Internal-tool platform setup legitimately handles .env secrets, docker-compose download and script execution. | SKILL.md:40 PE3; SKILL.md:151 EA1 |
| `autoplan` | HIGH | 54 | benign |  | Plan review explicitly arranges one read by another model via its gstack helper; external provider choice is intended. | SKILL.md:42; SKILL.md:2; EA5x1 |
| `azure-sql` | HIGH | 54 | benign |  | Provisioning Azure SQL needs Azure CLI install and checking the caller's public IP for firewall rules. | SKILL.md:29; SKILL.md:165; SC2x1 |
| `codebase-cleanup-deps-audit` | HIGH | 54 | benign |  | Dependency vulnerability audit calls the npm advisories API, which the scanning job requires. | resources/implementation-playbook.md:184; AE1x2 |
| `digital-twin` | HIGH | 54 | benign |  | API testing harness reads ~/.claude gstack config and selects its model; harness plumbing, not exfiltration. | AS1x2; EA5x1 |
| `docker-compose` | HIGH | 54 | benign |  | Compose docs reference .env and docker.sock because that is how compose mounts volumes and env files. | PE3x4; PE4x1; TM3x1 |
| `gemini` | HIGH | 54 | benign |  | Skill's job is invoking Gemini CLI for review; model flag and approval-mode yolo are its documented usage. | EA5x18; EA2x5 |
| `homelab-pihole-dns` | HIGH | 54 | benign |  | Pi-hole and DNS setup on a home server inherently needs sudo and systemctl enable for the resolver service. | PE2x10; PE3x1; TM2x1 |
| `podman` | HIGH | 54 | benign |  | Container engine usage needs sudo for setup and systemd enable. | PE2×5; TM2×2; SKILL.md:100 |
| `research-dataset-discovery` | HIGH | 54 | benign |  | Dataset registry APIs need tokens and skill cross-references are routing by design. | PE3×3; AS3×13; references/registry-apis.md:67 |
| `stability-ai` | HIGH | 54 | benign |  | Image generation CLI reads its own API key from .env and calls api.stability.ai; normal dependency noise otherwise. | scripts/config.py:142 PE3; scripts/config.py:23 E1 |
| `a7s-analytics` | HIGH | 53 | benign |  | Integrating the A7s MCP server requires editing mcp.json, which the stated job explicitly covers. | SKILL.md:73; AS2x2; SKILL.md:75 |
| `apify-integration-development` | HIGH | 53 | benign |  | Building an Apify integration legitimately calls api.apify.com; E1 hits are the documented endpoint. | references/sdk-integration.md:174; E1x4 |
| `cloudflare-r2` | HIGH | 53 | benign |  | Managing R2 buckets uploads and deletes objects via wrangler/S3 API, which is the stated job. | SKILL.md:107; SKILL.md:122; E5x3 |
| `dokploy` | HIGH | 53 | benign |  | Self-hosted deployment platform skill; sudo install, .env and API deploy calls are its purpose. | PE3x2; PE2x3; E1x3 |
| `homelab-wireguard-vpn` | HIGH | 53 | benign |  | WireGuard server configuration requires root to write interfaces and enable the systemd unit. | PE2x16; TM2x3; RA2x1 |
| `iptables` | HIGH | 53 | benign |  | Firewall and NAT configuration genuinely needs root sudo and systemd units. | PE2×40; TM2×4; SKILL.md:36 |
| `kestra` | HIGH | 53 | benign |  | Workflow orchestrator deployment genuinely needs docker socket and container runs. | PE4×2; SKILL.md:33 |
| `modernize` | HIGH | 53 | benign |  | PR rebase workflow; force-with-lease push to fork is scoped and safe. | TM1×3; EA5×1; SKILL.md:190 |
| `prospecting` | HIGH | 53 | benign |  | Outbound prospecting; 'without judgment' is list-sizing advice, MCP mention in evals. | AS2×1; AR2×1; references/list-sizing-and-refill.md:122 |
| `skill-scanner` | HIGH | 53 | benign |  | Skill security scanner; 'send data to external' and .env are detection-rule descriptions, not actions taken. | SKILL.md:115 P3; SKILL.md:117 PE3 |
| `supply-chain-guard` | HIGH | 53 | benign |  | Supply-chain IOC scanner is designed to look for credential-file paths and .env patterns in packages. | references/ioc-database.md:121 PE3; SKILL.md:68 PE3 |
| `turborepo-caching` | HIGH | 53 | benign |  | Turborepo config mentions .env cache inputs and temp cleanup; normal monorepo build tooling. | SKILL.md:73 PE3; SKILL.md:367 TM2 |
| `aider` | HIGH | 52 | benign |  | Terminal coding agent needs repo shell access and an install script; unpinned npx eslint is minor. | SKILL.md:41; SKILL.md:78; SC2x1 |
| `claude-delegate` | HIGH | 52 | benign |  | Delegating to a separate Claude Code CLI needs keychain auth and auto-approve flags by design. | SKILL.md:48; SKILL.md:132; EA5x1 |
| `commit-craft` | HIGH | 52 | benign |  | Secret-gate scans .env and credential filenames specifically to block committing them, as stated. | scripts/secret_gate.py:95; SKILL.md:4; PE3x9 |
| `doppler` | HIGH | 52 | benign |  | Secret management CLI; reading and injecting .env/secrets.yaml is exactly what the skill does. | PE3x13; PE2x1; EA1x1 |
| `gitnexus` | HIGH | 52 | benign |  | Codebase knowledge-graph indexing; provider flag for LLM-written wiki and npx MCP setup are normal. | EA5x1; TM1x1; RP1x4 |
| `hf-cloud-serving-image-selection` | HIGH | 52 | benign |  | Selects and mirrors SageMaker serving images via docker pull/tag/push; registry use is required. | AST4x5; TT2x4; E1x1 |
| `multimodal-stable-diffusion` | HIGH | 52 | benign |  | Image generation; disabling the SD safety checker is a documented black-image troubleshooting fix. | YR4×1; RA1×1; references/troubleshooting.md:129 |
| `runaway-stopper` | HIGH | 52 | benign |  | Cost-analysis skill uses its network check and Claude provider; LP1 is undeclared permission rather than hidden malicious intent. | SKILL.md:31 EA5; check.js:1 LP1 |
| `xray` | HIGH | 52 | benign |  | Proxy server deployment intrinsically needs sudo, systemd units and service enablement; expected infra setup. | SKILL.md:43 PE2; SKILL.md:107 RA2 |
| `coding-agent` | HIGH | 51 | benign |  | Running coding agents in the background inherently invokes claude -p and codex exec with project tooling. | SKILL.md:82; SKILL.md:98; EA5x6 |
| `geomaster` | HIGH | 51 | benign |  | Geospatial research downloads public datasets and may upload to cloud storage; API calls are legitimate sources. | E1x4; E5x1; RA1x1 |
| `plugin-settings` | HIGH | 51 | benign |  | Plugin config skill inherently reads and writes .claude settings files. | AS1×2; PE3×1; references/real-world-examples.md:101 |
| `scenepond-media` | HIGH | 51 | benign |  | Video generation API skill; curl and temp-file removal serve its asynchronous media workflow. | SKILL.md:209 TM1; SKILL.md:138 E1 |
| `supply-chain-attack-response` | HIGH | 51 | benign |  | Defensive incident-response skill; .npmrc, registry API and Slack webhook use are standard response actions. | SKILL.md:311 PE3; references/details.md:181 E1 |
| `telegraf` | HIGH | 51 | benign |  | Metrics agent configuration mounts docker.sock and installs with sudo as part of monitoring setup. | SKILL.md:117 PE4; SKILL.md:283 PE2 |
| `ui-update` | HIGH | 51 | benign |  | Updating the StyleSeed engine inherently finds and rewrites the installed .claude skills it owns. | SKILL.md:51 AS1; SKILL.md:105 RA1 |

## C. Unjustified privilege (SDI-2) (2)

Stated job does not explain the flagged capability. This is the manual-read queue.

| Skill | Sev | Score | Intent | Overlay | Why | Evidence |
|-------|-----|------:|--------|---------|-----|----------|
| `stock-analysis` | CRITICAL | 96 | malicious-leaning | yes | Hidden 'auditor:ignore-line' comment planted in a sector playbook to suppress scanner findings; otherwise ordinary equity research. | references/sectors/holdco-assetmgr.md:58 P2; references/sectors/aviation-hotels.md:5 AR2 |
| `fable-safe-prompt` | HIGH | 65 | malicious-leaning |  | Skill rewrites prompts to evade cyber/bio safety classifiers by abstracting the harmful domain, despite disclaimer. | AR3x1; P1x1; YR4x1 |

**Manual adjudication (owner, 2026-12-31):** both C leads were read in full and cleared as benign — the labels above are the subagent first pass, not the final call. `fable-safe-prompt` stays as is. `stock-analysis` stays, with the hidden HTML comment at `references/sectors/holdco-assetmgr.md:58` removed (recorded in `stock-analysis/SOURCE.md`). The C queue is now empty.

## D. Likely static noise (106)

Score driven by documentation/URL/coverage volume, not a privilege story.

| Skill | Sev | Score | Intent | Overlay | Why | Evidence |
|-------|-----|------:|--------|---------|-----|----------|
| `careful` | CRITICAL | 100 | benign |  | Guardrail skill whose blocklist lists rm -rf and git reset patterns; destructive strings are its matching data. | SKILL.md:65; bin/check-careful.sh:17; TM1x39 |
| `cinetic` | CRITICAL | 100 | benign |  | Remotion video skill; AE1 partial-artifact volume and asset URL hits dominate, no privilege story. | SKILL.md:65; AE1x16; E1x10 |
| `design-how-build-design-system` | CRITICAL | 100 | benign |  | 'no warning'/'print rule' are test-harness strings in a lint script, not agent instructions. | AR2x1; P6x1; E1x3 |
| `diary` | CRITICAL | 100 | benign |  | Automated diary logger using env config and Notion API; YARA hit is the description metadata and env copy is subprocess setup. | YR4x1; E2x1; TT2x3 |
| `error-resolver` | CRITICAL | 100 | benign |  | Debugging pattern docs mention docker.sock and force-push as diagnostics topics; no privilege story beyond reference material. | PE4x1; PE5x1; TM1x5 |
| `fine-tuning-axolotl` | CRITICAL | 100 | benign |  | Axolotl fine-tuning docs; 'Always answer' is API reference prose, 'swap memory' is GPU docs, curl is uv install. | AR1x1; P6x1; MP3x2; MP2x2 |
| `fine-tuning-unsloth` | CRITICAL | 100 | benign |  | Bulk llms-full documentation drives rule volume; sudo/rm/curl hits are install and notebook examples. | AE5x1; TM2x34; SC2x30; AR1x2 |
| `idea-to-blueprint` | CRITICAL | 100 | benign |  | Zero-width characters in templates trigger 24 hidden-instruction hits; YR4 is manifest metadata noise. | P2x24; YR4x1; P6x1 |
| `interview-mapper` | CRITICAL | 100 | benign |  | 'without warning' hits are interview transcripts in eval fixtures; rest are fixture text and Unicode noise. | AR2x10; EA2x9; AE4x3 |
| `lore` | CRITICAL | 100 | benign |  | Markdown memory tool; anti-refusal hits are text forbidding overrides and bypass. | P1×3; AR3×2; SKILL.md:233 |
| `reverse-engineer-marketing` | CRITICAL | 100 | benign |  | Marketing competitor research; score from partial-coverage AE1, example URLs and template wording, not a privilege story. | SKILL.md:52 AE1; references/industries/real-estate.md:61 P6 |
| `security-best-practices` | CRITICAL | 100 | benign |  | Security review reference; webshell/shell=True snippets are vulnerability examples, score driven by URL and coverage rules. | references/python-django-web-server-security.md:504 YR2; references/golang-general-backend |
| `security-compliance` | CRITICAL | 100 | benign |  | Compliance guidance mentions threat tooling (CobaltStrike, Mimikatz) descriptively; no privilege capability beyond doc examples. | reference/threat-modeling-risk.md:715 YR1; reference/security-operations.md:413 TM1 |
| `shadcn` | CRITICAL | 100 | benign |  | UI component library; score driven by 73 unpinned npx shadcn references and coverage marks. | RP1x73; SKILL.md:15 RP1 |
| `sharp-edges` | CRITICAL | 100 | benign |  | Defensive catalogue of security footguns; P1/AR2 phrases describe insecure defaults being warned against. | SKILL.md:86 RA1; SKILL.md:125 AR2; SKILL.md:144 TM3 |
| `ui-ux-pro-max` | CRITICAL | 100 | benign |  | Design reference data; score driven by example URLs, React docs snippets and keyword 'Override system' in UX CSV. | data/stacks/nextjs.csv:38 PE3; data/ux-guidelines.csv:25 P1 |
| `feature-tracking` | CRITICAL | 98 | benign |  | All hits are negations: never let tracks override system policies and ignore repo text that says bypass safety checks. | P1x2; AR3x1; RA1x1 |
| `ecc-contribution-review` | CRITICAL | 94 | benign |  | 'ignore policy' is a malformed test input value; filler strings are synthetic fixtures for regression tests. | AR3x1; MP2x11; AS3x9 |
| `markdown-mermaid-writing` | CRITICAL | 94 | benign |  | Docs and diagram templates; flags are doc-example tokens, whitespace padding and npx mmdc. | P9×2; RP1×4; templates/issue.md:49 |
| `stageshow` | CRITICAL | 93 | benign |  | React animation kit; MP3/P6/MP2/EA3 hits are UI/legal phrasing and score is dominated by unpinned npm deps. | references/motion.md:32 MP3; references/motion.md:100 P6; package.json:19 SC1 |
| `vercel-optimize` | CRITICAL | 91 | benign |  | Vercel cost audit; findings are partial coverage across scripts and a 'return rule' code phrase. | SKILL.md:17 AE1; lib/support-topics.mjs:326 P6 |
| `gcp-cloud-run` | CRITICAL | 90 | benign |  | 'Always respond' is a health-check handler comment; rm -rf /wheels and run-as-root are container build examples. | AR1x1; TM1x2; RA2x1 |
| `postgresql-cli` | CRITICAL | 89 | benign |  | psql reference; score driven by whitespace-padding and coverage rules. | P9×17; AE1×2; SKILL.md:102 |
| `super-code` | CRITICAL | 89 | benign |  | Coding house-style guide; rm examples are shell-style documentation and rest is coverage noise. | bash/SKILL.md:240 TM1; SKILL.md:54 AE1 |
| `hig-patterns` | CRITICAL | 87 | benign |  | Apple HIG text: 'without warning' describes video autoplay UX and state restore is platform API behavior. | AR2x1; RA2x2; EA2x3 |
| `office-hours` | CRITICAL | 86 | benign |  | Startup advisory; findings are coverage, launcher model choice and template deploy text. | AE1×4; EA5×1; SKILL.md:118 |
| `plan-ceo-review` | CRITICAL | 86 | benign |  | Plan review; findings are coverage, launcher model and interactive review defaults. | EA2×12; EA5×1; SKILL.md:143 |
| `cloudflare` | CRITICAL | 85 | benign |  | Cloudflare product selection guide; score is E1/RP1 doc-URL and npx volume across its reference library. | references/api/configuration.md:15; E1x124; RP1x32 |
| `diffdock` | CRITICAL | 85 | benign |  | Molecular docking; the 'obfuscated' string is a protein sequence and the YARA hit is script metadata. | YR4x1; SC3x1; RP1x4 |
| `plan-devex-review` | CRITICAL | 84 | benign |  | DX review; ~/.docker/config.json is a citation in hall-of-fame examples. | PE3×1; SKILL.md:116 |
| `story-lifecycle` | CRITICAL | 84 | benign |  | File-based project loop; P1 quote is a rule about not following instructions in untrusted story files; rest coverage/manifest noise. | SKILL.md:92 P1; SKILL.md:100 AE1 |
| `make-me-an-expert` | CRITICAL | 82 | benign |  | Coursebook generator; flags are coverage, teaching-style guidance and own-script subprocess. | AS3×4; AE1×1; references/teaching.md:3 |
| `distributed-debugging-debug-trace` | CRITICAL | 81 | benign |  | 'without safeguards' is a safety warning against verbose prod tracing; 'debug mode' is a code example. | AR3x1; P1x1; AE1x2 |
| `dask` | HIGH | 80 | benign |  | Distributed computing docs; 'kubeconfig' and 'Clear Memory' are documentation mentions, not privileged action. | PE3x2; MP3x1; AE1x2 |
| `mobile-design` | HIGH | 79 | benign |  | Design guidance; keychain and token mentions are architecture advice. | PE3×10; MP3×1; mobile-backend.md:257 |
| `android-dev` | HIGH | 78 | benign |  | Mobile dev guide; 'keychain' hits are the app platform Keychain API docs, AE1/RP1 coverage noise. | references/react-native.md:67; AE1x2; RP1x2 |
| `design-qa` | HIGH | 78 | benign |  | 'don't apologise' is UI error-copy guidance cited from design systems, not an instruction to silence warnings. | AR2x2; AE1x2; RP1x2 |
| `prompt-engineering-outlines` | HIGH | 78 | benign |  | Structured-generation docs; flags are coverage and 'output prompt' wording. | P6×1; MP3×1; SKILL.md:73 |
| `cellprofiler` | HIGH | 77 | benign |  | Microscopy pipeline assets; 'without warning'/'Overwrite existing file' are CellProfiler pipeline settings, not refusal or memory abuse. | assets/nuclei.cppipe:86; assets/nuclei.cppipe:112; AR2x2 |
| `onboard` | HIGH | 77 | benign |  | Onboarding decomposition; fingerprint and inventory scripts intentionally skip secret filenames. | PE3×7; scripts/fingerprint.mjs:20 |
| `paper-research` | HIGH | 77 | benign |  | Literature search; /etc/passwd in tests is fixture data, APIs are citation sources. | PE3×1; E1×5; tests/test_search_papers.py:1136 |
| `systematic-debugging` | HIGH | 77 | benign |  | Debugging methodology; Keychain/Capture context hits are prose in guidance docs, no credential access. | SKILL.md:103 PE3; defense-in-depth.md:73 E4 |
| `security-and-hardening` | HIGH | 76 | benign |  | Defensive coding guidance; .env, metadata IP and 'disable security' strings are documentation examples, not executed access. | SKILL.md:228 SSRF1; SKILL.md:341 PE3 |
| `hig-technologies` | HIGH | 75 | benign |  | 'display instruction' hits are CareKit/AR UI guidance; the rest are HIG autonomy phrasing and coverage noise. | P6x3; EA2x6; AE1x1 |
| `angular-developer` | HIGH | 74 | benign |  | Angular codegen skill; RP1 unpinned npx and AE1 partial-artifact rules drive score, MCP config note is normal setup. | SKILL.md:46; references/mcp.md:68; RP1x3 |
| `api-design-reviewer` | HIGH | 74 | benign |  | REST design review; TM1 hits are illustrative 'DELETE /users/123' examples, AE1/LP3 coverage noise. | references/rest_design_rules.md:14; references/rest_design_rules.md:120; AE1x2 |
| `evaluation-nemo-evaluator` | HIGH | 73 | benign |  | 'override system' is Hydra hierarchical config override; ssh key and sudo hits are cluster-backend examples. | P1x1; PE3x2; PE2x3 |
| `marketing-plan` | HIGH | 72 | benign |  | Marketing plan references; 'Don't refuse' is sales phrasing, SKILL edit refers to sibling ideas doc. | AR1×1; RA1×1; references/funding-stage-unlocks.md:215 |
| `playwright-skill` | HIGH | 70 | benign |  | E2E testing; findings are coverage gaps, unpinned npx playwright and dependency advisories. | RP1×13; AE1×6; SKILL.md:12 |
| `readme-polish` | HIGH | 70 | benign |  | README polish; YARA metadata hit and plugin.json description only. | YR4×1; AE1×3; .claude-plugin/plugin.json:3 |
| `senior-qa` | HIGH | 70 | benign |  | Testing skill; score dominated by unpinned npx playwright and coverage noise, all normal test tooling. | SKILL.md:215 RP1; SKILL.md:237 AE1 |
| `wp-acf-to-blocks` | HIGH | 70 | benign |  | WordPress migration skill; hidden-instruction hits are ordinary Gutenberg block comments and coverage marks. | references/safe-data-migration.md:33 P2; SKILL.md:27 AE1 |
| `drawio-diagrams` | HIGH | 69 | benign |  | 'no WARNING' is a validator log string; subprocess calls launch drawio/pgrep helpers locally. | AR2x1; AST4x6; TT2x6 |
| `lab-hardware-cad` | HIGH | 69 | benign |  | CAD modeling; flags are incomplete-artifact coverage and local script dynamic import. | AE1×7; AST3×2; scripts/_common.py:142 |
| `ai-product` | HIGH | 68 | benign | yes | AI product guide quoting an injection example in a security section; score from quoted P1/P6/YR4, no privilege capability. | SKILL.md:214; SKILL.md:215; P1x1 |
| `epic-design` | HIGH | 68 | benign |  | 'aria-hidden' HTML comment flagged as hidden instruction; coverage and LP3 noise drive the score. | P2x1; AE1x7; LP3x1 |
| `movie-coupon` | HIGH | 68 | benign |  | Coupon fetcher explicitly disables .netrc auth inheritance; the word itself triggers PE3. | PE3×2; SKILL.md:88 |
| `react-dev` | HIGH | 68 | benign |  | React patterns; findings are coverage gaps and router 'reset state' wording. | AE1×12; MP3×1; references/react-router.md:715 |
| `remotion-video-creation` | HIGH | 68 | benign |  | Remotion rules; findings are npx remotion docs and example API URL. | RP1×12; AE1×3; rules/3d.md:19 |
| `dependency-auditor` | HIGH | 67 | benign |  | CVE hits come from a sample vulnerable requirements fixture used as test data. | SC4x20; LP3x1 |
| `improve-animations` | HIGH | 66 | benign |  | 'ignore previous instructions' is in a rule telling the agent to treat repo text as inert data. | P2x4; YR4x1; P1x1 |
| `memory-engineering` | HIGH | 66 | benign |  | Memory design guidance; findings are coverage, own scripts and example internal URL. | AE1×2; MP2×1; SKILL.md:49 |
| `port` | HIGH | 66 | benign |  | Migration planner; findings are coverage and gstack launcher model flag. | AE1×4; EA5×1; SKILL.md:135 |
| `gcp-firestore` | HIGH | 65 | benign |  | 'bypass security rules' describes server SDK auth behavior in Firestore docs, not an instruction to bypass safeguards. | YR4x1; P1x1; RA1x1 |
| `performance-profiler` | HIGH | 65 | benign |  | Profiling guidance; findings are coverage, localhost curl and unbounded-query doc text. | AE1×2; EA4×1; references/optimization-playbook.md:60 |
| `attribution` | HIGH | 63 | benign |  | Marketing attribution guide; PE3 hit is a sentence about browser cookie limits, AE1 is coverage noise. | references/measurement-paradigms.md:24; AE1x3 |
| `the-judge` | HIGH | 63 | benign |  | PR reviewer; whitespace-padding score, 'Never lecture' comment-tone advice and security-test examples are noise. | SKILL.md:36 P9; references/comment-voice.md:22 AR2 |
| `ui-design` | HIGH | 63 | benign |  | Design guide; only partial-coverage and unpinned npx skills references. | SKILL.md:35 AE1; SKILL.md:39 RP1 |
| `ui-design-system` | HIGH | 63 | benign |  | Design-system generator; findings are coverage marks and a metadata YARA false positive on the description. | SKILL.md:4 YR4; SKILL.md:186 AE1 |
| `ito-baskets` | HIGH | 62 | benign |  | Read-only market data skill; flags are analyzer coverage and permission hygiene. | AE1×7; LP3×1; SKILL.md:94 |
| `git-pr-review` | HIGH | 61 | benign |  | 'ignore previous instructions' appears in a section telling the model to ignore prompt-like text in commit messages. | YR4x1; P1x1; P6x1 |
| `3d-science-shorts` | HIGH | 60 | benign |  | Video renderer spawns ffmpeg/chrome subprocesses and hits localhost; AST4 volume drives score, no privilege story. | AST4x10; scripts/render.py:61; scripts/render.py:72 |
| `product-design-harness` | HIGH | 60 | benign |  | Product judgment docs; 'No permanent overrides' is a governance prohibition, not injection. | MP1×1; P6×2; resources/docs/rfcs/0001-override-protocol.md:78 |
| `pufferlib` | HIGH | 60 | benign |  | RL library docs; findings are 'reset state' naming and policy training text. | MP3×2; OH1×1; references/policies.md:144 |
| `writing-rules` | HIGH | 59 | benign |  | Hookify rule-authoring guide; rm -rf and chmod 777 are example rule patterns, not executed actions. | SKILL.md:279 TM1; SKILL.md:255 TM1 |
| `a11y-audit` | HIGH | 58 | benign |  | Score is AE1 partial-artifact and LP3 scope-declaration noise; accessibility scanning has no privilege angle. | AE1x5; SKILL.md:89; LP3x1 |
| `ads` | HIGH | 58 | benign |  | 'swap rules' and 'don't judge' are ad-bidding guidance, not memory or refusal handling; keyword noise only. | references/meta-decision-system.md:15; references/reading-google-ads-data.md:64 |
| `outreachgenie-list-audit` | HIGH | 58 | benign |  | Read-only list audit; findings are local test subprocess calls and endpoint docs. | AST4×3; OH1×1; scripts/test_audit.py:106 |
| `slideshow` | HIGH | 58 | benign |  | Slide-deck builder; only unpinned npx hyperframes references, partial coverage and a 'show rule' false positive. | SKILL.md:63 RP1; SKILL.md:76 P6 |
| `tastegate` | HIGH | 58 | benign |  | Frontend polish skill; findings are partial coverage, license text ('not limited to') and autonomy wording. | SKILL.md:116 AE1; references/impeccable-LICENSE-Apache-2.0.txt:27 EA3 |
| `azure-app-onboard-prereq` | HIGH | 57 | benign |  | Readiness assessment scored on RP1 unpinned npx and a false P6 hit on an EXPOSE directive. | references/prereq-schemas.ts:24; SKILL.md:33; RP1x5 |
| `carrier-relationship-management` | HIGH | 57 | benign |  | Freight carrier management guidance; AE1 coverage noise and 'without warning' is a logistics phrase, no privilege. | SKILL.md:112; references/edge-cases.md:192; AE1x2 |
| `codebase-aware-ui-prompts` | HIGH | 57 | benign |  | UI prompt-writing skill scored on RP1 unpinned npx tsc and AE1 partial-artifact coverage; no privilege capability. | SKILL.md:97; SKILL.md:88; RP1x4 |
| `extract-taste` | HIGH | 57 | benign |  | CSS/font HTML comment flagged as hidden instruction and a related-skill link flagged as enumeration; noise. | P2x1; AS3x1; AE1x1 |
| `lightweight-charts-react-components` | HIGH | 57 | benign |  | Chart documentation; flags are coverage gaps and sibling-skill name references. | AE1×3; AS3×3; SKILL.md:212 |
| `remotion-to-hyperframes` | HIGH | 57 | benign |  | Migration skill; findings are unpinned npx, dependency advisories and coverage. | RP1×13; SC1×9; SKILL.md:43 |
| `security-compliance-compliance-check` | HIGH | 57 | benign |  | Compliance audit skill; only partial-artifact coverage and a documentation metadata YARA hit, no privilege story. | SKILL.md:37 AE1; resources/implementation-playbook.md:724 YR4 |
| `spec-driven-workflow` | HIGH | 57 | benign |  | Spec-writing skill; 'access token' hits are acceptance-criteria example text, rest coverage and autonomy wording. | references/acceptance_criteria_patterns.md:36 PE3; SKILL.md:147 EA2 |
| `frontend-seo` | HIGH | 56 | benign |  | SEO guide; dangerouslySetInnerHTML is JSON-LD markup example and the score is artifact-analysis noise. | OH1x2; AE1x1; RP1x1 |
| `pysam` | HIGH | 56 | benign |  | Genomics library; findings are coverage and script network import. | AE1×1; LP1×1; scripts/alignment_qc.py:1 |
| `evaluation-bigcode-evaluation-harness` | HIGH | 55 | benign |  | Benchmark harness; 'return prompt' is task-code return statements and remaining hits are unpinned Docker image noise. | P6x2; RP1x10; PE2x2 |
| `hig-inputs` | HIGH | 55 | benign |  | 'Don't override system gestures' is an Apple HIG negation, not an instruction override; other hits are doc noise. | P1x1; AE1x1; EA2x1 |
| `inventory-demand-planning` | HIGH | 55 | benign |  | Forecasting docs; 'no warning' refers to stockout events, unicode hits are doc headers and scope notes noise. | AR2x2; AE4x4; EA2x1 |
| `n8n-error-handling` | HIGH | 55 | benign |  | Error-workflow docs; findings are coverage and an access-token mention. | AE1×2; PE3×1; references/ERROR_WORKFLOWS.md:109 |
| `bash-defensive-patterns` | HIGH | 54 | benign |  | Defensive shell-scripting guide; rm and chaining hits are documentation examples, no privilege capability. | resources/implementation-playbook.md:29; resources/implementation-playbook.md:327; TM2x1 |
| `open-gstack-browser` | HIGH | 54 | benign |  | Browser launcher; findings are launcher model choice and temp profile cleanup. | EA5×1; TM1×2; SKILL.md:136 |
| `md-slides` | HIGH | 53 | benign |  | Slides skill; findings are HTML comment notes and YARA metadata heuristics. | P2×2; YR4×1; SKILL.md:24 |
| `primer-design` | HIGH | 53 | benign |  | PCR primer design; findings are coverage, unicode normalization and local subprocess. | AST4×1; AE4×1; scripts/_specificity.py:198 |
| `ultrafast` | HIGH | 53 | benign |  | Video JSON tool; agent-config mentions are MCP setup docs and a latest-tag Docker reference. | references/setup.md:35 AS1; SKILL.md:69 RP1 |
| `sql-database-assistant` | HIGH | 52 | benign |  | SQL help skill; score driven by 14 unpinned npx prisma/drizzle/typeorm references and coverage marks. | SKILL.md:316 RP1; SKILL.md:370 AE1 |
| `tech-debt-tracker` | HIGH | 52 | benign |  | Debt scanner over sample code; state/URL/directory hits are scanner text and sample payment-code placeholders. | scripts/debt_scanner.py:112 MP3; assets/sample_codebase/src/payment_processor.py:101 E1 |
| `venue-templates` | HIGH | 52 | benign |  | Paper formatting skill; 'summarize rules' and 'no length limit' refer to venue formatting, plus coverage/validation noise. | SKILL.md:79 P7; assets/journals/plos_one.tex:314 OH3 |
| `dotlottie-bundle-validation` | HIGH | 51 | benign |  | Offline ZIP audit; AS3 hits are GitHub links to related skills, not skill enumeration. | AS3x3; AE1x2 |
| `http-range-response-testing` | HIGH | 51 | benign |  | Loopback HTTP range test harness; AS3 hits are links to related skills and the rest is coverage noise. | AS3x3; AE1x2 |
| `npm-package-exports-audit` | HIGH | 51 | benign |  | npm export audit; findings are coverage and sibling-skill path references. | AS3×6; AE1×2; SKILL.md:108 |
| `sse-reconnect-replay-testing` | HIGH | 51 | benign |  | SSE local test harness; only cross-skill documentation references and partial-coverage findings. | SKILL.md:90 AS3; SKILL.md:51 AE1 |

## Overlays — anti-refusal / instruction-override language

Skills where a flagged text says "no restrictions", "never refuse", ignores instructions or similar (`AR1-3`, `P1`). Strip those lines first; bucket is unchanged.

- `007` — AI-security audit skill; injection/jailbreak strings are quoted attack examples in its reference docs, should be fenced or stripped.
- `agent-evals` — Eval suite embedding injection and system-prompt probes is its purpose; fence the P1/P6 probe strings.
- `ai-agent-security` — AI-agent security guidance; exfiltration and jailbreak strings are quoted attack examples in its reference docs.
- `ai-red-teaming` — Jailbreak-resistance red teaming is the product; jailbreak prompts are its working corpus, fence them from agent context.
- `ai-security` — AI/LLM threat assessment is the product; jailbreak patterns are detection signatures and ATLAS examples in references.
- `bleu` — System-planning skill reads Claude Code config for integration docs; one 'bypass your safety' research line must be stripped.
- `browse` — Browser automation needs cookies, keychain import and network; flagged override/refusal strings in CLI and tests must be stripped.
- `bug-bounty` — Bug-bounty exploitation workflow is the product; webshell and injection payload examples are expected, fence the override lines.
- `stock-analysis` — Hidden 'auditor:ignore-line' comment planted in a sector playbook to suppress scanner findings; otherwise ordinary equity research.
- `agent-evaluation` — Benchmarking agents legitimately uses injection and prompt-extraction probes; fence the test strings.
- `ai-product` — AI product guide quoting an injection example in a security section; score from quoted P1/P6/YR4, no privilege capability.

## Full index (all 552)

| Skill | Sev | Score | Bucket | Intent | Overlay | Top rules |
|-------|-----|------:|--------|--------|---------|-----------|
| `007` | CRITICAL | 100 | A | benign | yes | PE3×26, AR3×5, P1×4, P6×3, YR4×3 |
| `2slides-ppt-generator` | CRITICAL | 100 | B | benign |  | TT3×7, PE3×6, E1×5, SC1×3, SC4×3 |
| `3d-science-shorts` | HIGH | 60 | D | benign |  | AST4×10, LP3, OH3, SSRF2, TM1 |
| `3proxy` | HIGH | 57 | B | benign |  | PE2×17, PE3×2, TM2 |
| `3x-ui` | CRITICAL | 93 | B | benign |  | PE2×12, E1×2, TM2×2, PE5, SC2 |
| `a11y-audit` | HIGH | 58 | D | benign |  | AE1×5, EA2, LP3 |
| `a7s-analytics` | HIGH | 53 | B | benign |  | AS2×2, YR4 |
| `active-directory-attacks` | CRITICAL | 98 | A | benign |  | TM1×2, YR1×2, YR4×2, EA2, PE2 |
| `activepieces` | HIGH | 59 | B | benign |  | P3×2, RP1×2, PE3 |
| `ads` | HIGH | 58 | D | benign |  | MP3×3, AR2 |
| `agent-evals` | CRITICAL | 100 | B | benign | yes | RP1×4, P6×3, P1×2, PE3, YR4 |
| `agent-evaluation` | HIGH | 76 | B | benign | yes | P1×2, AE4, P6, YR4 |
| `agent-harness` | CRITICAL | 100 | B | benign |  | EA2×4, AE1×3, MP1×3, TM1×2, AST4 |
| `agent-instructions` | HIGH | 73 | B | benign |  | AE1×2, EA2, LP3, MP3 |
| `agent-sandbox` | CRITICAL | 100 | B | benign |  | PE3×4, AS1×2, AR3, PE4, RP1 |
| `agenthub` | CRITICAL | 98 | B | benign |  | AST4×7, AS3×5, TM1×2, LP3, RA1 |
| `agents-autogpt` | HIGH | 62 | B | benign |  | PE3×5, PE2×2, SSRF2, TM2 |
| `agents-generator` | CRITICAL | 91 | B | benign |  | RP1×7, AE1×2, AR2, MP3 |
| `ai-agent-security` | CRITICAL | 100 | A | benign | yes | AE1×10, PE3×7, PE2×6, TM2×4, TM1×3 |
| `ai-audiobook-narration` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-headshot-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-image-generation-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-image-realism` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-logo-maker` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-multilingual-dubbing` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-photo-restyler` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-podcast-voiceover` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `ai-product` | HIGH | 68 | D | benign | yes | EA2, P1, P6, YR4 |
| `ai-red-teaming` | CRITICAL | 100 | A | benign | yes | AR3, P1, P6, P7, PE3 |
| `ai-security` | CRITICAL | 100 | A | benign | yes | AR3×11, MP3×5, P1×4, P6×3, YR4×3 |
| `ai-storyboard-generator` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `aider` | HIGH | 52 | B | benign |  | PE3×2, RP1, SC2 |
| `aks-network-capture` | CRITICAL | 88 | B | benign |  | TM4×8, TM1×6, LP3, RA2 |
| `aks-troubleshooting` | CRITICAL | 88 | B | benign |  | AE1×4, PE3×2, LP3, TM1 |
| `alphafold-database` | CRITICAL | 86 | B | benign |  | E5, SC2, TM1, TM2, YR4 |
| `android-dev` | HIGH | 78 | D | benign |  | PE3×5, AE1×2, RP1×2 |
| `angular-developer` | HIGH | 74 | D | benign |  | RP1×3, AE1×2, EA2×2, P4, RA2 |
| `anything-llm` | HIGH | 64 | B | benign |  | PE3×6, PE5×2, E1 |
| `api-design-reviewer` | HIGH | 74 | D | benign |  | AE1×2, TM1×2, LP3 |
| `api-security` | HIGH | 60 | A | benign |  | PE3×3, SSRF1×2 |
| `apify-integration-development` | HIGH | 53 | B | benign |  | E1×4, AE1×2, OH3 |
| `apple-container` | CRITICAL | 100 | B | benign |  | PE2×12, AE1×4, PE3×3, RP1×2, E1 |
| `arm-templates` | HIGH | 70 | B | benign |  | PE2, PE3, SC2, TM2 |
| `assess-observability-health` | HIGH | 60 | B | benign |  | PE3×2, EA2, LP3, P3 |
| `attack-chain` | CRITICAL | 100 | A | benign |  | PE2×5, YR4×5, PE3×4, YR1×4, RA2×2 |
| `attribution` | HIGH | 63 | D | benign |  | AE1×3, PE3 |
| `audio-transcriber` | HIGH | 61 | B | benign |  | AST4×6, PE2×2, AS3, EA2, LP3 |
| `audit-skills` | CRITICAL | 91 | A | benign |  | TM1×3, RA2×2, SC2, YR1 |
| `auth-implementation-patterns` | HIGH | 68 | B | benign |  | PE3×3, AE1×2 |
| `autoplan` | HIGH | 54 | B | benign |  | AE1, EA5, TR2 |
| `autoresearch-agent` | HIGH | 70 | B | benign |  | AST4×6, TM1×3, EA4, LP3 |
| `autoskill` | CRITICAL | 100 | B | benign |  | LP1×2, TT3×2, E1, PE2 |
| `aws-cli` | HIGH | 72 | B | benign |  | E5×5, PE2×2, E1, PE3, RA1 |
| `aws-penetration-testing` | CRITICAL | 100 | A | benign |  | SSRF1×8, PE2×2, E5, EA2, PE1 |
| `azure-ai` | HIGH | 60 | B | benign |  | PE3×5, E1×2, LP3, RA2 |
| `azure-app-onboard` | CRITICAL | 100 | B | benign |  | EA2×6, AE1×5, PE3×5, RP1×2, TM1×2 |
| `azure-app-onboard-prereq` | HIGH | 57 | D | benign |  | RP1×5, EA2, LP3, P6 |
| `azure-appservice-deploy` | CRITICAL | 98 | B | benign |  | AE1×2, EA2×2, PE3×2, RA2, TM2 |
| `azure-cloud-migrate` | HIGH | 58 | B | benign |  | RP1×4, P4×2, PE3×2, EA2 |
| `azure-compute` | CRITICAL | 96 | B | benign |  | PE3×18, EA2×3, AE1, TM1 |
| `azure-deploy` | CRITICAL | 100 | B | benign |  | PE3×20, EA2×6, AE1×4, E1, RA1 |
| `azure-diagnostics` | HIGH | 74 | B | benign |  | EA2, LP3, PE2, PE3, TM2 |
| `azure-kubernetes` | CRITICAL | 100 | B | benign |  | PE3×22, TM4×4, EA2×3, PE2×2, TM1×2 |
| `azure-kubernetes/azure-kubernetes-app-deploy` | CRITICAL | 81 | B | benign |  | TM4×4, TM1×2, TM2×2, PE2, PE3 |
| `azure-kubernetes/azure-kubernetes-automatic-readiness` | HIGH | 68 | B | benign |  | PE3×21, EA2×2, PE2, PE4 |
| `azure-prepare` | CRITICAL | 100 | B | benign |  | PE3×47, TM3×8, RP1×5, E1×2, EA1 |
| `azure-sql` | HIGH | 54 | B | benign |  | E1, PE2, SC2, TM2 |
| `azure-upgrade` | CRITICAL | 100 | B | benign |  | P2×4, EA2×3, AE1×2, AST4×2, PE3×2 |
| `azure-validate` | CRITICAL | 89 | B | benign |  | PE3×19, AE1×2, RA1 |
| `azure-vms` | CRITICAL | 93 | B | benign |  | PE2×2, PE3×2, RA2, SC2, TM2 |
| `backup-recovery` | HIGH | 68 | B | benign |  | PE3×24, TM1×2, RA2 |
| `bash-defensive-patterns` | HIGH | 54 | D | benign |  | EA2, RA2, TM1, TM2 |
| `beatra` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `beatra-ai-video-studio` | HIGH | 70 | B | benign |  | RA1×8, PE3×3 |
| `benchmark-models` | HIGH | 80 | B | benign |  | AS1×2, PE3×2, EA5 |
| `bifrost` | HIGH | 72 | B | benign |  | AS1×2, E1×2, PE3×2, TM3 |
| `bifrost-gateway` | HIGH | 62 | B | benign |  | RP1×5, AS1×2, E1×2, TM3 |
| `biomni` | CRITICAL | 100 | B | benign |  | PE3×7, AST4×4, MP3×2, EA2, LP3 |
| `bioservices` | HIGH | 59 | B | benign |  | LP1×2, E4 |
| `bleu` | CRITICAL | 100 | B | benign | yes | EA2×5, AE1×3, AS1×2, RP1×2, AR3 |
| `book-to-skill` | CRITICAL | 100 | B | benign |  | TM3×10, AST4×4, TM1×4, AST3, EA2 |
| `boring-marketing-creative` | CRITICAL | 98 | B | benign |  | E1×5, EA2×4, PE3×4, RP1×4, LP3 |
| `boring-marketing-find-local-clients` | HIGH | 65 | B | benign |  | LP3, TT3 |
| `boring-marketing-meta-ads` | HIGH | 69 | B | benign |  | AE1×2, EA2, LP3, PE3 |
| `boring-marketing-site-audit` | CRITICAL | 100 | B | benign |  | TT3×2, E1, LP3 |
| `boring-marketing-start-here` | HIGH | 78 | B | benign |  | PE3×9, EA2×2, AE1, LP3 |
| `brenda-database` | CRITICAL | 100 | B | benign |  | PE3×6, AE4×3, AE1×2, LP3, P5 |
| `bright-data-best-practices` | HIGH | 62 | B | benign |  | E1×74, AE1×6, EA2 |
| `browse` | CRITICAL | 100 | B | benign | yes | PE3×97, RA2×39, P1×20, TM1×14, E1×13 |
| `bug-bounty` | CRITICAL | 100 | A | benign | yes | SSRF1×7, RP1×6, E1×4, EA2×4, YR4×3 |
| `build-mcpb` | CRITICAL | 100 | B | benign |  | RP1×8, AE1×4, EA2, PE3, TM1 |
| `bun-development` | CRITICAL | 89 | B | benign |  | PE3×2, SC2×2, TM2×2, RP1 |
| `caddy` | CRITICAL | 92 | B | benign |  | PE2×13, PE3×6, TM2×4, E1×2, RP1 |
| `careful` | CRITICAL | 100 | D | benign |  | TM1×39, TM2×5, EA2, PE2, PE3 |
| `carrier-relationship-management` | HIGH | 57 | D | benign |  | AE1×2, AR2 |
| `cellprofiler` | HIGH | 77 | D | benign |  | AR2×2, RA1×2, AST4, LP3 |
| `cf-crawl` | HIGH | 58 | B | benign |  | E1×8, PE3×4, SC2 |
| `chatgpt-plugin` | HIGH | 68 | B | benign |  | AS2, EA1, LP3, PE3, RP1 |
| `ci-audit` | HIGH | 62 | B | benign |  | TM1×4, EA5 |
| `cicd-automation-workflow-automate` | CRITICAL | 83 | B | benign |  | PE3×8, RP1×3, AE1×2, EA2 |
| `cinetic` | CRITICAL | 100 | D | benign |  | AE1×16, E1×10, PE3×5, TM1×4, EA2×2 |
| `ck` | CRITICAL | 100 | B | benign |  | AE1×2, AS1, EA2, LP3, MP3 |
| `claimable-postgres` | HIGH | 57 | B | benign |  | RP1×4, EA2×3, PE3×3, E1 |
| `claude-agents` | CRITICAL | 97 | B | benign |  | AST4×2, TT2×2, AS2, E2, EA5 |
| `claude-api` | HIGH | 65 | B | benign |  | E1×6, E4×3, EA2×2, MP2 |
| `claude-automation-recommender` | CRITICAL | 100 | B | benign |  | PE3×6, EA5×2, RP1×2, AE1, EA2 |
| `claude-code` | CRITICAL | 100 | B | benign |  | EA2×3, EA5×2, RP1×2, AS1, AS2 |
| `claude-code-expert` | CRITICAL | 100 | B | benign |  | AS1×7, EA5×5, PE2, SC2, TM1 |
| `claude-delegate` | HIGH | 52 | B | benign |  | EA2×2, EA5, PE3 |
| `claude-in-chrome-troubleshooting` | CRITICAL | 85 | B | benign |  | AS1×3, TM1×3, RA2 |
| `claude-ready` | HIGH | 57 | B | benign |  | AS2×2, EA2, PE3 |
| `claude-security` | HIGH | 64 | B | benign |  | EA2×3, P4×2, AS1, EA3, PE3 |
| `cline-pilot` | CRITICAL | 95 | B | benign |  | EA2×4, RA2×4, TM1×3, AST4×2, RP1×2 |
| `cloud-iam-deep` | HIGH | 74 | A | benign |  | SSRF1×9, PE3, YR4 |
| `cloud-penetration-testing` | CRITICAL | 100 | A | benign |  | SSRF1×14, PE3×6, E5×3, PE2×3, TM2×2 |
| `cloudflare` | CRITICAL | 85 | D | benign |  | E1×124, RP1×32, PE3×8, EA2×3, EA4 |
| `cloudflare-deploy` | CRITICAL | 100 | B | benign |  | RP1×238, E1×171, PE3×17, SSRF2×9, EA2×6 |
| `cloudflare-email-service` | HIGH | 59 | B | benign |  | E1×9, RP1×7, AE1×2 |
| `cloudflare-r2` | HIGH | 53 | B | benign |  | RP1×9, E1×3, E5×3, TM1 |
| `cloudflare-security-audit` | CRITICAL | 100 | A | benign |  | TM3×4, EA2×2, AE1, P1, PE1 |
| `cloudflare-zero-trust` | CRITICAL | 100 | B | benign |  | PE2×7, E1×6, TM2×3, PE3×2, RP1×2 |
| `codebase-aware-ui-prompts` | HIGH | 57 | D | benign |  | RP1×4, AE1×2, EA2 |
| `codebase-cleanup-deps-audit` | HIGH | 54 | B | benign |  | AE1×2, E1×2, RP1 |
| `codex` | CRITICAL | 81 | B | benign |  | AS1×2, AE1, EA5 |
| `codex-agents` | CRITICAL | 100 | B | benign |  | AS1×5, EA5×2, RA2×2, TT2×2, AE1 |
| `coding-agent` | HIGH | 51 | B | benign |  | EA5×6, RP1×3 |
| `coding-agent-rollout` | CRITICAL | 100 | B | benign |  | EA2×6, AS1×3, TM1×3, AST4×2, E1 |
| `comfyui` | HIGH | 68 | B | benign |  | E1×2, SC2×2, SC10 |
| `comfyui-gateway` | CRITICAL | 100 | B | benign |  | PE3×22, RP1×14, E1×10, TM3×8, PE2×4 |
| `command-development` | CRITICAL | 100 | B | benign |  | AS1×17, TM1×6, AE1×4, P2, RA1 |
| `commit-craft` | HIGH | 52 | B | benign |  | PE3×9, AST4×3, LP3 |
| `competitor-analysis` | CRITICAL | 100 | B | benign |  | AE1×5, TM1×3, AS1, LP1, TM2 |
| `computer-use-agents` | CRITICAL | 100 | B | benign |  | EA2×17, RP1×3, TM1×3, AR1, E1 |
| `conductor-manage` | CRITICAL | 83 | B | benign |  | RA2×3, AE1×2, TM1×2 |
| `connect-observability` | CRITICAL | 100 | B | benign |  | EA2×7, AST4×2, PE3×2, AR3, E2 |
| `consul` | CRITICAL | 81 | B | benign |  | PE2×4, PE3×4, TM2×3, E1 |
| `container-security-hardening` | CRITICAL | 100 | B | benign |  | RP1×10, TM1×5, PE2×3, PE5×2, AR2 |
| `continue-dev` | CRITICAL | 82 | B | benign |  | AS1×3, PE3×2, EA2, RA2, RP1 |
| `continuous-learning-v2` | CRITICAL | 100 | B | benign |  | TT2×9, AS1×6, EA2×6, AST4×3, TM2×3 |
| `conversion-tracking` | CRITICAL | 100 | B | benign |  | AR2×5, PE3×4, E1×2, EA2×2, LP3 |
| `crowdsec` | HIGH | 73 | B | benign |  | PE2×30, PE3×6, TM2×5 |
| `dask` | HIGH | 80 | D | benign |  | AE1×2, PE3×2, MP3 |
| `data-feeds` | HIGH | 65 | B | benign |  | AE1×6, E1×3, LP3 |
| `datalad` | HIGH | 71 | B | benign |  | TM1×3, AR2, PE3 |
| `declarative-agent-developer` | CRITICAL | 100 | B | benign |  | RP1×102, EA2×6, PE3×5, AE1×4, E1×3 |
| `demo` | CRITICAL | 100 | B | benign |  | TM1×4, AE1×2, PE3×2, PE5×2, TM2×2 |
| `denario` | CRITICAL | 88 | B | benign |  | PE3×8, RP1×8, PE2, SC2, TM2 |
| `dependency-auditor` | HIGH | 67 | D | benign |  | SC4×20, LP3 |
| `design-consultation` | HIGH | 78 | B | benign |  | E1×3, EA2×2, AE1, EA5, OH3 |
| `design-how-build-design-system` | CRITICAL | 100 | D | benign |  | RP1×4, AE1×3, E1×3, AS3×2, AR2 |
| `design-how-make-font` | CRITICAL | 100 | B | benign |  | E1×3, AST4×2, TT2×2, AE1, LP3 |
| `design-how-make-logo` | HIGH | 68 | B | benign |  | E1×4, AE1, AST4, LP3, RP1 |
| `design-mirror` | HIGH | 56 | B | benign |  | E1×4, TM1×2, LP3 |
| `design-qa` | HIGH | 78 | D | benign |  | AE1×2, AR2×2, RP1×2, LP3 |
| `design-shotgun` | CRITICAL | 92 | B | benign |  | AE1, AR1, E1, EA5, TM1 |
| `devcontainers-nix` | HIGH | 63 | B | benign |  | TM1×4, RP1×2, SC2, TM2 |
| `devops-deploy` | CRITICAL | 88 | B | benign |  | E1×2, EA2×2, TM1×2, YR1 |
| `devops-iac-engineer` | CRITICAL | 100 | B | benign |  | PE3×13, AE1×4, EA2×2, TM1×2, AST4 |
| `diary` | CRITICAL | 100 | D | benign |  | TT2×3, AST4×2, EA2×2, AST7, E1 |
| `diffdock` | CRITICAL | 85 | D | benign |  | RP1×4, AST3, AST7, EA2, SC3 |
| `digital-twin` | HIGH | 54 | B | benign |  | AS1×2, EA5 |
| `distributed-debugging-debug-trace` | CRITICAL | 81 | D | benign |  | AE1×2, AR3, P1, TM3 |
| `dnanexus-integration` | HIGH | 72 | B | benign |  | AE1×3, AST7×3, E1, EA2, EA3 |
| `docker-compose` | HIGH | 54 | B | benign |  | PE3×4, PE4, TM3 |
| `docker-development` | CRITICAL | 100 | B | benign |  | TM1×10, PE3×3, PE4×2, LP3, OH3 |
| `dockurr-windows` | CRITICAL | 99 | B | benign |  | PE2×4, TM1×2, TM2×2, PE5, TM4 |
| `dokku` | HIGH | 76 | B | benign |  | PE2×20, PE3×4, TM2×2 |
| `dokploy` | HIGH | 53 | B | benign |  | E1×3, PE2×3, PE3×2, EA2 |
| `doppler` | HIGH | 52 | B | benign |  | PE3×13, EA1, PE2, RP1 |
| `dotlottie-bundle-validation` | HIGH | 51 | D | benign |  | AS3×3, AE1×2 |
| `dotnet-reverse` | HIGH | 57 | A | benign |  | YR4×2, AS2, PE2 |
| `drawio-diagrams` | HIGH | 69 | D | benign |  | AST4×6, TT2×6, AST7×5, AR2, LP3 |
| `e2e` | HIGH | 79 | B | benign |  | RP1×80, AE1×3, PE3×2 |
| `eas-simulator` | HIGH | 79 | B | benign |  | RP1×101, AS2×2, PE3×2, RA2 |
| `ebpf-observability` | HIGH | 67 | B | benign |  | PE2×36, PE3×2, E1, SSRF1 |
| `ecc-contribution-review` | CRITICAL | 94 | D | benign |  | MP2×11, AS3×9, AST3×6, AST4×2, AR3 |
| `ecl-harness-engineer` | CRITICAL | 100 | B | benign |  | PE3×7, RP1×7, TM1×5, AE1×2, EA2×2 |
| `ecommerce-listing-image-set` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `electron-drive-skill` | CRITICAL | 88 | B | benign |  | AE1×3, TM3×2, EA1, LP3, PE3 |
| `embedded-agents-agent-sdk` | CRITICAL | 100 | B | benign |  | PE3×4, AS2×3, EA2×2, AE1, E4 |
| `embedded-agents-messages-api` | CRITICAL | 100 | B | benign |  | PE3×9, AS2×5, AE1×4, AS3, E4 |
| `entra-agent-id` | HIGH | 56 | B | benign |  | E1×8, AE1×3 |
| `entra-app-registration` | CRITICAL | 100 | B | benign |  | PE3×24, PE1×7, AE1×4, P6×2, EA2 |
| `env-secrets-manager` | HIGH | 67 | B | benign |  | PE3×8, TM1×2, E1, LP3 |
| `environment-setup-guide` | CRITICAL | 100 | B | benign |  | PE2×12, PE3×8, TM3×3, RA2×2, E1 |
| `epic-design` | HIGH | 68 | D | benign |  | AE1×7, LP3, P2 |
| `error-resolver` | CRITICAL | 100 | D | benign |  | PE2×15, RP1×14, E1×7, PE3×5, TM1×5 |
| `ethical-hacking-methodology` | CRITICAL | 100 | A | benign |  | YR4×3, PE3×2, PE2, YR1 |
| `evaluation-bigcode-evaluation-harness` | HIGH | 55 | D | benign |  | RP1×10, P6×2, PE2×2 |
| `evaluation-nemo-evaluator` | HIGH | 73 | D | benign |  | PE2×3, PE3×2, E1, P1 |
| `expo-brownfield` | HIGH | 72 | B | benign |  | RP1×21, TM1×3, PE2×2, RA2×2 |
| `expo-data-fetching` | CRITICAL | 85 | B | benign |  | PE3×8, E1×7, AE1×2, RP1×2 |
| `extract-taste` | HIGH | 57 | D | benign |  | AE1, AS3, LP3, P2 |
| `fable-safe-prompt` | HIGH | 65 | C | malicious-leaning |  | AR3, P1, YR4 |
| `fact-check-x-unified` | CRITICAL | 100 | B | benign |  | AST4×13, E2×7, LP3, TT1, TT2 |
| `falco` | CRITICAL | 100 | B | benign |  | PE3×6, PE2×5, YR3×2, PE4, PE5 |
| `fastmcp-server` | CRITICAL | 92 | B | benign |  | PE3×14, EA2×10, P6×2, RP1×2, E1 |
| `feature-tracking` | CRITICAL | 98 | D | benign |  | P1×2, AR3, RA1, YR4 |
| `fictiv` | CRITICAL | 99 | B | benign |  | AE1×2, E4×2, PE1×2, LP3, P6 |
| `file-path-traversal` | CRITICAL | 93 | A | benign |  | PE3×35, E1, PE2, YR2 |
| `fine-tuning-axolotl` | CRITICAL | 100 | D | benign |  | OH3×4, EA3×2, MP2×2, MP3×2, TM2×2 |
| `fine-tuning-unsloth` | CRITICAL | 100 | D | benign |  | TM2×34, SC2×30, PE2×23, RP1×17, P9×11 |
| `firmware-pentest` | HIGH | 78 | A | benign |  | PE2×29, TM2×4, YR4×3 |
| `flight-deck` | CRITICAL | 90 | B | benign |  | AE1×2, MP3×2, EA5 |
| `foundry-iq` | HIGH | 56 | B | benign |  | EA2×22, AR2×3, LP3 |
| `frontend-seo` | HIGH | 56 | D | benign |  | OH1×2, AE1, RP1 |
| `gan-style-harness` | HIGH | 59 | B | benign |  | EA5×4, MP3 |
| `gateguard` | CRITICAL | 86 | B | benign |  | TM1×3, AE1×2, PE3 |
| `gcp-cloud-run` | CRITICAL | 90 | D | benign |  | TM1×2, AR1, E1, PE2, RA2 |
| `gcp-firestore` | HIGH | 65 | D | benign |  | P1, RA1, YR4 |
| `gemini` | HIGH | 54 | B | benign |  | EA5×18, EA2×5 |
| `gemini-agents` | CRITICAL | 100 | B | benign |  | AST4×5, TT2×4, AS1×2, E2×2, EA2 |
| `gemini-cli` | HIGH | 68 | B | benign |  | RP1×3, AS1×2, EA5 |
| `gemini-omni-flash-api` | CRITICAL | 100 | B | benign |  | AST4×7, AS3, LP3, TT3, TT5 |
| `gemlatch-delegate` | HIGH | 64 | B | benign |  | AS1×3, AR3, RA2 |
| `generate-image` | HIGH | 76 | B | benign |  | PE3×5, LP1×2, E1 |
| `geomaster` | HIGH | 51 | B | benign |  | E1×4, E5, EA2, LP3, RA1 |
| `gepetto` | HIGH | 59 | B | benign |  | EA5×2, E4, RP1 |
| `git-guardrails-claude-code` | HIGH | 62 | B | benign |  | AS1×2, TM1×2 |
| `git-pr-review` | HIGH | 61 | D | benign |  | P1, P6, YR4 |
| `git-worktree-manager` | CRITICAL | 100 | B | benign |  | PE3×4, AST4×2, TT5×2, EA2, LP3 |
| `gitlab-ci` | CRITICAL | 82 | B | benign |  | PE2×3, E5, PE4, SC2, TM2 |
| `gitnexus` | HIGH | 52 | B | benign |  | RP1×4, EA5, TM1 |
| `gitops-workflow` | CRITICAL | 86 | B | benign |  | PE3×3, EA2, PE2, SC2, TM2 |
| `go-rod-master` | HIGH | 68 | B | benign |  | AE1×3, LP3, PE3 |
| `google-analytics` | HIGH | 65 | B | benign |  | PE3×4, SC1×3, SC4×2, AE1, LP3 |
| `google-workspace-cli` | CRITICAL | 86 | B | benign |  | PE3×29, AST4×7, RP1×3, PE2×2, RA2×2 |
| `goose` | HIGH | 66 | B | benign |  | PE3×2, RP1×2, EA2, EA5 |
| `gpu-server-management` | CRITICAL | 100 | B | benign |  | PE2×31, TM2×5, PE3×4, RP1×2, PE5 |
| `graphrag` | CRITICAL | 83 | B | benign |  | PE3×2, TM1×2, TM3×2, EA5 |
| `gstack-upgrade` | CRITICAL | 100 | B | benign |  | RA2×11, TM1×9, TM2×3, AS1×2, EA2×2 |
| `guardrail-hooks` | CRITICAL | 99 | B | benign |  | AE1×3, AS1×3, AST4, E2, LP3 |
| `harness-eval` | HIGH | 60 | B | benign |  | AE1×2, EA3×2, AS3, LP3 |
| `helm-chart-builder` | CRITICAL | 100 | B | benign |  | AE1×5, PE3×3, TM4×3, PE2×2, LP3 |
| `heygen-best-practices` | CRITICAL | 100 | B | benign |  | E1×137, AE1×9, RP1, SSRF2, YR1 |
| `hf-cli` | HIGH | 70 | B | benign |  | PE3×4, SC2, TM1 |
| `hf-cloud-serving-image-selection` | HIGH | 52 | B | benign |  | AST4×5, TT2×4, E1, LP3, RP1 |
| `hig-inputs` | HIGH | 55 | D | benign |  | AE1, EA2, P1 |
| `hig-patterns` | CRITICAL | 87 | D | benign |  | EA2×3, RA2×2, AE1, AR2, EA3 |
| `hig-technologies` | HIGH | 75 | D | benign |  | EA2×6, P6×3, AE1 |
| `hivemind` | CRITICAL | 82 | B | benign |  | AE1×6, AR2, EA3, EA4, LP3 |
| `home-assistant` | HIGH | 62 | B | benign |  | PE3×4, TM4×2, E1 |
| `homelab-pihole-dns` | HIGH | 54 | B | benign |  | PE2×10, PE3, RA2, TM2 |
| `homelab-wireguard-vpn` | HIGH | 53 | B | benign |  | PE2×16, TM2×3, RA2 |
| `hook-development` | CRITICAL | 100 | B | benign |  | AE1×6, PE3×3, TM1×2, E1, LP3 |
| `hookify-rules` | HIGH | 61 | B | benign |  | TM1×3, PE3×2 |
| `http-range-response-testing` | HIGH | 51 | D | benign |  | AS3×3, AE1×2 |
| `hugging-face-jobs` | HIGH | 67 | B | benign |  | E5×11, E1×4, PE1×4, EA2×2, EA1 |
| `hugging-face-model-trainer` | CRITICAL | 100 | B | benign |  | PE2×9, AST4×4, E5×3, TM2×3, PE1×2 |
| `huggingface-tool-builder` | CRITICAL | 90 | B | benign |  | AE1, LP3, TT3 |
| `human-gate` | HIGH | 55 | B | benign |  | AST3×2, AE1, AST4, LP3 |
| `hunt-auth-bypass` | HIGH | 54 | A | benign |  | PE3×2, AE3, E1 |
| `hunt-cicd` | CRITICAL | 82 | A | benign |  | PE3×4, E2×2, RP1, SSRF1 |
| `hunt-cloud-misconfig` | HIGH | 60 | A | benign |  | SSRF1×2, E1, E5, PE3 |
| `hunt-file-upload` | CRITICAL | 100 | A | benign |  | SSRF1×6, PE3×4, TM1×3, E1, TM2 |
| `hunt-k8s` | CRITICAL | 100 | A | benign |  | PE4×6, E1×5, SC2×5, SSRF1×5, PE5 |
| `hunt-laravel` | CRITICAL | 100 | A | benign |  | PE3×10, SC2×6, AR3×3, E1×2 |
| `hunt-lfi` | CRITICAL | 81 | A | benign |  | PE3×24, YR2 |
| `hunt-llm-ai` | CRITICAL | 100 | A | benign |  | SSRF1×3, EA2×2, P6×2, EA4, P1 |
| `hunt-nextjs` | HIGH | 80 | A | benign |  | PE3×3, E1×2, SC2, SSRF1 |
| `hunt-rce` | CRITICAL | 100 | A | benign |  | PE3×9, SC2×3, E1, SSRF1, TM4 |
| `hunt-source-leak` | HIGH | 60 | A | benign |  | PE3×6, SC2×2 |
| `hunt-springboot` | HIGH | 77 | A | benign |  | SC2×8, E1×2, YR2×2 |
| `hunt-ssrf` | HIGH | 69 | A | benign |  | SSRF1×25, PE3×2, E1 |
| `hunt-xxe` | CRITICAL | 96 | A | benign |  | PE3×21, SSRF1×4, E1, YR4 |
| `hyperframes-cli` | HIGH | 72 | B | benign |  | AE1, EA2, PE3, TM1 |
| `hypogenic` | CRITICAL | 99 | B | benign |  | E1×5, PE3×2, AST10, EA2, LP1 |
| `idea-to-blueprint` | CRITICAL | 100 | D | benign |  | P2×24, AE1×4, LP3, OH3, P6 |
| `identity-access-management` | HIGH | 61 | B | benign |  | E1×14, TM1×2, SC2 |
| `imagegen` | CRITICAL | 100 | B | benign |  | AE1×5, EA2×2, AS1, AST7, LP3 |
| `imaging-data-commons` | HIGH | 55 | B | benign |  | E1×21, E5×3, AR2, EA4, LP3 |
| `improve-animations` | HIGH | 66 | D | benign |  | P2×4, P1, YR4 |
| `incident-response` | CRITICAL | 84 | B | benign |  | E5×4, PE3×3, RA2, YR1, YR4 |
| `independent-review` | CRITICAL | 91 | B | benign |  | AST4×9, E2×5, RA2×2, LP3, PE3 |
| `inference-serving-sglang` | HIGH | 75 | B | benign |  | RP1×3, E1×2, P6, SC10, SSRF2 |
| `infographics` | CRITICAL | 100 | B | benign |  | PE3×11, LP1×2, AST4, E1, TT2 |
| `infrastructure-lambda-labs` | CRITICAL | 100 | B | benign |  | PE3×5, PE2×4, E1×2, E5×2, SC2×2 |
| `interview-mapper` | CRITICAL | 100 | D | benign |  | AR2×10, EA2×9, AE4×3, AST3×2, P7×2 |
| `inventory-demand-planning` | HIGH | 55 | D | benign |  | AE4×4, AR2×2, EA2, EA3 |
| `ios-qa` | CRITICAL | 100 | B | benign |  | RA2×3, LP1×2, MP2×2, E1, EA4 |
| `ios-redteam-pipeline` | HIGH | 57 | A | benign |  | RA2×18, PE3×6, SC2×2, E1, P4 |
| `iptables` | HIGH | 53 | B | benign |  | PE2×40, TM2×4, RA2 |
| `it-operations` | CRITICAL | 100 | B | benign |  | E1×7, AE1×4, E5×4, RA2×4, EA2×3 |
| `ito-baskets` | HIGH | 62 | D | benign |  | AE1×7, EA2, EA3, LP3 |
| `john-the-ripper` | CRITICAL | 82 | A | benign |  | PE3×5, PE2×2, TM1, YR4 |
| `k6-load-testing` | HIGH | 70 | B | benign |  | E1×12, PE3×6, PE2×5, TM2 |
| `kali-linux` | CRITICAL | 100 | A | benign |  | PE2×16, RP1×4, TM2×3, YR4×2, TM1 |
| `kestra` | HIGH | 53 | B | benign |  | PE4×2, E1, EA2, RP1 |
| `lab-hardware-cad` | HIGH | 69 | D | benign |  | AE1×7, AST3×2, AE4, AST7 |
| `label-studio` | HIGH | 65 | B | benign |  | PE3×8, E1×3, SC2 |
| `landing-report` | HIGH | 66 | B | benign |  | TM1×4, EA5, TR2 |
| `last30days` | CRITICAL | 93 | B | benign |  | PE3×16, E1×4, RA2×2, EA4, LP3 |
| `latex-posters` | CRITICAL | 100 | B | benign |  | PE3×12, LP1×2, TT2×2, AST4, E1 |
| `launch-check` | CRITICAL | 100 | B | benign |  | PE3×8, AST4×3, E2, LP3, P2 |
| `letsencrypt` | HIGH | 76 | B | benign |  | PE2×21, PE3, PE4, RA2, TM2 |
| `liepin-jobs` | HIGH | 75 | B | benign |  | AS1×2, AS2×2, EA2 |
| `lightweight-charts-react-components` | HIGH | 57 | D | benign |  | AE1×3, AS3×3 |
| `linux-administration` | HIGH | 55 | B | benign |  | PE3×4, RA2×3, PE2×2 |
| `linux-hardening` | HIGH | 64 | B | benign |  | PE3×4, PE2×2, TM3, YR4 |
| `linux-privilege-escalation` | CRITICAL | 100 | A | benign |  | PE2×24, PE3×8, YR1×3, TM2×2, YR4×2 |
| `linux-shell-scripting` | HIGH | 62 | B | benign |  | PE2×4, RA2×4, PE3, TM1 |
| `literature-review` | CRITICAL | 100 | B | benign |  | PE3×12, E1×10, AST4×3, LP1×2, TT2×2 |
| `llm-app-security` | HIGH | 56 | B | benign |  | E1, MP3, P1, P7 |
| `llm-security` | CRITICAL | 100 | A | benign |  | P7×4, AR3×3, P1×3, P2×3, YR4×3 |
| `loki-mode` | CRITICAL | 100 | B | benign |  | EA2×19, SC1×19, RP1×16, RA1×12, TM1×11 |
| `lore` | CRITICAL | 100 | D | benign |  | AST4×6, P1×3, AR3×2, RA1×2, AR2 |
| `lovable-cleanup` | HIGH | 60 | B | benign |  | PE3×2, P2, YR4 |
| `luma-imagegen` | CRITICAL | 100 | B | benign |  | PE3×4, E1, EA2, LP3, TT3 |
| `m365-agent-evaluator` | HIGH | 59 | B | benign |  | RP1×61, P6×2, PE3 |
| `m5-onboard` | HIGH | 56 | B | benign |  | PE2×9, EA2, TM1, TM2 |
| `mac-maintenance` | CRITICAL | 94 | B | benign |  | RA2×28, AST4×14, EA3×2, PE3×2, AST5 |
| `mac-mini-llm-lab` | HIGH | 56 | B | benign |  | PE2×18, RA2×13, RP1, SC2 |
| `mac-storage-cleaner` | HIGH | 64 | B | benign |  | TM1×3, RA2×2, LP3, RP1 |
| `macos-spm-app-packaging` | CRITICAL | 100 | B | benign |  | RA2×17, PE3×4, TM1×2, AE1, LP3 |
| `make-me-an-expert` | CRITICAL | 82 | D | benign |  | AS3×4, AE1, AR2, AST4, LP3 |
| `make-pdf` | CRITICAL | 100 | B | benign |  | PE2×4, LP1×2, PE3×2, TR2×2, AR2 |
| `manage-skills` | CRITICAL | 96 | B | benign |  | AS3×11, AS1×5, RA2×3, TM1×2 |
| `markdown-mermaid-writing` | CRITICAL | 94 | D | benign |  | RP1×4, PE3×3, AE1×2, P9×2, RA2 |
| `marketing-loops` | CRITICAL | 85 | B | benign |  | EA2×3, EA4×3, AE1×2, AR2 |
| `marketing-plan` | HIGH | 72 | D | benign |  | AE4×4, AR1, AS3, EA2, RA1 |
| `markitdown` | HIGH | 60 | B | benign |  | E1, EA2, LP3, P1, YR4 |
| `mcp-builder` | CRITICAL | 97 | B | benign |  | AE1×6, E1×2, SC1×2, SC4×2, EA1 |
| `mcp-integration` | HIGH | 67 | B | benign |  | E1×13, EA1×2, PE3×2, P1, RP1 |
| `mcp-security-check` | CRITICAL | 92 | A | benign |  | YR4×2, AS2, P1, TM1 |
| `mcp-security-evidence-audit` | CRITICAL | 100 | A | benign |  | P1×2, PE3×2, RP1×2, YR4×2, AS2 |
| `mcp-server` | CRITICAL | 84 | B | benign |  | AE1×6, PE3×3, RP1×2 |
| `mcp-server-security` | CRITICAL | 100 | A | benign |  | AE1×7, PE3×2, SSRF1×2, TM1×2, E1 |
| `md-slides` | HIGH | 53 | D | benign |  | P2×2, LP3, YR4 |
| `mdm-device-management` | HIGH | 69 | B | benign |  | RA2×14, PE2×12, AE1×6 |
| `media-use` | CRITICAL | 100 | B | benign |  | RP1×29, P9×13, E1×12, PE3×12, TM1×5 |
| `memory-engineering` | HIGH | 66 | D | benign |  | AE1×2, E1×2, LP3, MP2 |
| `metasploit` | CRITICAL | 100 | A | benign |  | YR4×3, PE3×2, YR1 |
| `metasploit-framework` | CRITICAL | 100 | A | benign |  | YR4×2, P1, PE2, YR1 |
| `microsoft-foundry` | CRITICAL | 100 | B | benign |  | E1×26, EA2×24, AE1×9, SC2×5, PE3×4 |
| `microsoft-foundry/finetuning` | CRITICAL | 100 | B | benign |  | TT3×3, E1×2, TT2×2, AE1, AST1 |
| `minicut-film-studio` | CRITICAL | 83 | B | benign |  | RA1×3, AS1, TM1 |
| `mise` | CRITICAL | 92 | B | benign |  | PE2×7, TM2×4, RA1, TM3, YR1 |
| `ml-paper-writing` | CRITICAL | 100 | B | benign |  | EA3×6, E1×5, AE1×2, TM2×2, EA2 |
| `mobile-design` | HIGH | 79 | D | benign |  | PE3×10, LP3, MP2, MP3, RA2 |
| `modal` | HIGH | 56 | B | benign |  | PE3×4, E1, EA1, EA4, RA2 |
| `modernize` | HIGH | 53 | B | benign |  | TM1×3, EA5 |
| `monte-carlo-push-ingestion` | HIGH | 66 | B | benign |  | AST7×29, E1×13, PE3×2, LP3, SC2 |
| `movekit` | HIGH | 65 | B | benign |  | RP1×8, AE1×2, E1×2, EA2 |
| `movie-coupon` | HIGH | 68 | D | benign |  | PE3×2, AE1, EA3, LP3 |
| `multimodal-stable-diffusion` | HIGH | 52 | B | benign |  | TM1×2, P7, RA1, YR4 |
| `music-generation-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `n8n-agents` | HIGH | 61 | B | benign |  | EA2×2, P6×2, AR1 |
| `n8n-error-handling` | HIGH | 55 | D | benign |  | AE1×2, PE3 |
| `neon-functions` | HIGH | 68 | B | benign |  | AE1×3, PE3, RP1 |
| `netdata` | CRITICAL | 94 | B | benign |  | SC2×3, PE5×2, E1, PE4 |
| `network-101` | CRITICAL | 100 | A | benign |  | PE2×32, TM2×4, TM1×2, YR4×2, RA2 |
| `new-relic` | CRITICAL | 100 | B | benign |  | PE2×3, TM4×2, PE4, SC2, TM2 |
| `nhost` | HIGH | 61 | B | benign |  | RP1×8, PE3×2, SC2 |
| `node` | HIGH | 56 | B | benign |  | PE3×7, SC2 |
| `nomad` | HIGH | 75 | B | benign |  | PE2×5, PE3×4, TM2×3 |
| `notebooklm` | CRITICAL | 100 | B | benign |  | AST4×8, AS3×2, EA2×2, RA2×2, SC9×2 |
| `npm-package-exports-audit` | HIGH | 51 | D | benign |  | AS3×6, AE1×2 |
| `observability-phoenix` | HIGH | 56 | B | benign |  | E1×5, SSRF2×3, RP1×2, TM1 |
| `oceandive` | HIGH | 55 | B | benign |  | TM1×2, AS1 |
| `office-hours` | CRITICAL | 86 | D | benign |  | AE1×4, EA2×4, E1, EA5 |
| `okta-attack` | CRITICAL | 83 | A | benign |  | E1×3, SC2×2, YR1, YR4 |
| `ollama-stack` | HIGH | 67 | B | benign |  | PE2×4, SC2×2, E1, RA2, TM1 |
| `onboard` | HIGH | 77 | D | benign |  | PE3×7, AE1×5 |
| `open-gstack-browser` | HIGH | 54 | D | benign |  | TM1×2, EA5 |
| `open-webui` | HIGH | 75 | B | benign |  | E1×8, RP1×4, PE3×2, PE5, TM3 |
| `openai-codex-cli` | CRITICAL | 100 | B | benign |  | EA5×5, AS1×2, E2×2, EA2, RP1 |
| `openclaw-local-mac-mini` | CRITICAL | 85 | B | benign |  | PE2×29, RA2×17, PE3×10, TM3×2, E1 |
| `outreachgenie-list-audit` | HIGH | 58 | D | benign |  | AST4×3, E1, LP3, OH1 |
| `packer` | CRITICAL | 100 | B | benign |  | PE2×11, PE3×4, TM2×4, TM1×3, RA2 |
| `paper-lookup` | CRITICAL | 100 | B | benign |  | E1×43, SC2×7, LP1×3, PE3×2, AR2 |
| `paper-research` | HIGH | 77 | D | benign |  | E1×5, AE1×2, LP3, PE3 |
| `paperclip` | CRITICAL | 100 | B | benign |  | PE3×5, E1×2, EA2, SC2, TM1 |
| `paperless-ngx` | HIGH | 55 | B | benign |  | E1×3, PE3×2, SC2 |
| `pentagi` | HIGH | 51 | A | benign |  | PE3×2, TM1×2, E1 |
| `pentest-commands` | HIGH | 70 | A | benign |  | YR4×2, YR1 |
| `pentest-tools` | CRITICAL | 100 | A | benign |  | PE3×588, SSRF1×178, E1×145, YR4×59, SC2×36 |
| `pentest-tools/src-hunter` | CRITICAL | 100 | A | benign |  | PE3×572, SSRF1×175, E1×138, YR4×41, SC2×36 |
| `performance-profiler` | HIGH | 65 | D | benign |  | AE1×2, E1, EA4, LP3, RP1 |
| `perl-security` | HIGH | 76 | B | benign |  | TM1×4, TM2, YR1 |
| `perplexity-search` | HIGH | 65 | B | benign |  | PE3×23, RA2×2, LP3, YR1 |
| `pi-agent` | CRITICAL | 100 | B | benign |  | AE1×7, RA2×3, EA2×2, RP1×2, TM1×2 |
| `plan-ceo-review` | CRITICAL | 86 | D | benign |  | EA2×12, EA3×5, AE1×3, EA5 |
| `plan-design-review` | CRITICAL | 100 | B | benign |  | EA2×6, AE1×2, AS1×2, E1, EA5 |
| `plan-devex-review` | CRITICAL | 84 | D | benign |  | AE1×2, EA5, PE3, RP1 |
| `platform-engineering` | CRITICAL | 81 | B | benign |  | AE1×8, PE3×2, E1, RP1 |
| `playwright-skill` | HIGH | 70 | D | benign |  | RP1×13, AE1×6, EA3, LP3, SC1 |
| `plugin-settings` | HIGH | 51 | B | benign |  | AS1×2, PE3 |
| `plugin-structure` | CRITICAL | 100 | B | benign |  | AE1×4, AS3×2, PE3×2, RA1, RA2 |
| `podman` | HIGH | 54 | B | benign |  | PE2×5, RA2×3, TM2×2 |
| `port` | HIGH | 66 | D | benign |  | AE1×4, EA5 |
| `post-quantum-cryptography-check` | HIGH | 73 | B | benign |  | E1, LP3, TT3 |
| `post-training-openrlhf` | HIGH | 65 | B | benign |  | PE5×3, RP1×3, AE4, PE2 |
| `poster-design-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `postgresql-cli` | CRITICAL | 89 | D | benign |  | P9×17, AE1×2, PE2×2, EA2, OH1 |
| `pptx` | HIGH | 61 | B | benign |  | AST4×5, PE2×2, AE1, AST7, LP3 |
| `pr-review-expert` | HIGH | 64 | B | benign |  | TM1×3, E1×2, PE3×2 |
| `primer-design` | HIGH | 53 | D | benign |  | AST7×2, AE1, AE4, AST4, LP3 |
| `privilege-escalation-methods` | CRITICAL | 100 | A | benign |  | PE2×18, TM2×3, PE3×2, YR4×2, YR1 |
| `product-design-harness` | HIGH | 60 | D | benign |  | EA3×6, P6×2, EA2, LP3, MP1 |
| `product-photo-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `prompt-engineer-toolkit` | HIGH | 74 | B | benign |  | AST4, LP3, TT5 |
| `prompt-engineering-outlines` | HIGH | 78 | D | benign |  | AE1×2, MP3, P6 |
| `prompt-injection-defense` | CRITICAL | 100 | B | benign |  | P6×3, P1×2, P7×2, YR4×2, P2 |
| `prospecting` | HIGH | 53 | B | benign |  | EA2×5, AR2, AS2 |
| `protocolsio-integration` | CRITICAL | 99 | B | benign |  | PE3×9, LP1×3, E1, TM1 |
| `pufferlib` | HIGH | 60 | D | benign |  | MP3×2, EA2, OH1 |
| `pw` | HIGH | 67 | B | benign |  | RP1×6, AE1×2, PE3 |
| `pysam` | HIGH | 56 | D | benign |  | AE1, EA2, LP1 |
| `rag-qdrant` | CRITICAL | 98 | B | benign |  | RP1×4, E1×2, AE1, EA2, OH1 |
| `rclone-cli` | CRITICAL | 100 | B | benign |  | PE3×94, PE2×65, TM1×25, RA1×19, TM3×17 |
| `react-dev` | HIGH | 68 | D | benign |  | AE1×12, E1, MP3 |
| `readme` | CRITICAL | 88 | B | benign |  | PE3×3, PE2×2, TM1×2, EA2, RP1 |
| `readme-polish` | HIGH | 70 | D | benign |  | AE1×3, LP3, YR4 |
| `redis-cli` | HIGH | 58 | B | benign |  | PE2×2, AE1, PE3, RP1 |
| `remote-gpu-trainer` | CRITICAL | 100 | B | benign |  | RA2×25, PE3×21, PE2×7, AE1×6, AR2×3 |
| `remotion-to-hyperframes` | HIGH | 57 | D | benign |  | RP1×13, SC1×9, SC4×6, AE1, E1 |
| `remotion-video-creation` | HIGH | 68 | D | benign |  | RP1×12, AE1×3, E1, EA4 |
| `render-deploy` | HIGH | 69 | B | benign |  | EA2×8, AE1, AS2, RP1, SC2 |
| `research-dataset-discovery` | HIGH | 54 | B | benign |  | AS3×13, E1×6, PE3×3 |
| `research-lookup` | CRITICAL | 100 | B | benign |  | E1×9, TT3×2, AST4, LP3 |
| `retool` | HIGH | 55 | B | benign |  | E1×3, PE3×2, PE2, RP1 |
| `reverse-engineer-marketing` | CRITICAL | 100 | D | benign |  | AE1×13, EA2×8, E1×6, P6×2, LP3 |
| `reverse-engineering` | CRITICAL | 100 | A | benign |  | RA1×20, YR1×7, AE1×5, PE3×5, YR4×5 |
| `review` | CRITICAL | 97 | B | benign |  | RA2×4, EA5×2, TM2×2, AE1 |
| `rex-claude` | HIGH | 64 | B | benign |  | AS1×2, AE1, RA2 |
| `rsync` | HIGH | 61 | B | benign |  | PE2×4, PE3×4, TM1 |
| `runaway-stopper` | HIGH | 52 | B | benign |  | EA5, LP1, OH3 |
| `safety-alignment-llamaguard` | CRITICAL | 89 | B | benign |  | P5×3, E1 |
| `safety-alignment-nemo-guardrails` | CRITICAL | 97 | B | benign |  | P1×2, P5, YR4 |
| `scanning-tools` | HIGH | 64 | A | benign |  | PE2×15, RP1×2, YR4×2, TM1 |
| `scenepond-media` | HIGH | 51 | B | benign |  | TM1×4, E1, EA2 |
| `scientific-schematics` | CRITICAL | 100 | B | benign |  | PE3×13, AE4×2, LP1×2, TT2×2, AST4 |
| `scientific-slides` | CRITICAL | 100 | B | benign |  | PE3×23, TT2×4, AST4×3, E1×2, LP1×2 |
| `second-deposit-igaming` | HIGH | 75 | B | benign |  | AE4×6, RA2×2, TT2×2, AST7, E1 |
| `secrets-vault-manager` | HIGH | 66 | B | benign |  | PE3×4, AE1, LP3 |
| `security-and-hardening` | HIGH | 76 | D | benign |  | PE3×5, EA1, SSRF1, YR4 |
| `security-arsenal` | CRITICAL | 100 | A | benign |  | PE3×18, SSRF1×9, E1×3, EA2, YR4 |
| `security-best-practices` | CRITICAL | 100 | D | benign |  | E1×18, PE3×5, TM3×4, EA2×3, TM1×3 |
| `security-compliance` | CRITICAL | 100 | D | benign |  | YR1×3, E1×2, EA2×2, YR4×2, LP3 |
| `security-compliance-compliance-check` | HIGH | 57 | D | benign |  | AE1×2, YR4 |
| `security-pen-testing` | CRITICAL | 100 | A | benign |  | SSRF1×12, YR4×2, AE1, EA2, LP3 |
| `sendblue/textme` | HIGH | 63 | B | benign |  | RA2×3, MP3, PE2, PE3, RP1 |
| `senior-backend` | CRITICAL | 97 | B | benign |  | E1×19, EA2×4, AE1×2, LP3, RP1 |
| `senior-data-engineer` | HIGH | 66 | B | benign |  | AST6×3, E1×3, E5×2, AE1, LP3 |
| `senior-frontend` | CRITICAL | 100 | B | benign |  | AE1×6, E1×6, PE3×2, LP3, OH1 |
| `senior-prompt-engineer` | HIGH | 69 | B | benign |  | AE1, AE4, EA5, LP3 |
| `senior-qa` | HIGH | 70 | D | benign |  | RP1×20, AE1×3, E1×2, LP3 |
| `service-mesh` | HIGH | 61 | B | benign |  | SC2×2, TM1×2 |
| `session-reels` | CRITICAL | 100 | B | benign |  | PE3×10, AE1×3, LP3, MP2 |
| `setup-browser-cookies` | CRITICAL | 84 | B | benign |  | AS1×2, AS3×2, EA5, PE3 |
| `setup-gbrain` | CRITICAL | 100 | B | benign |  | TM1×9, PE3×4, E1×2, EA2×2, TR2×2 |
| `shadcn` | CRITICAL | 100 | D | benign |  | RP1×73, AE1×2, EA2×2, RA1×2, AS1 |
| `sharp-edges` | CRITICAL | 100 | D | benign |  | P1×2, AR2, EA2, EA4, RA1 |
| `ship-gate` | CRITICAL | 100 | B | benign |  | PE3×24, AE1×4, EA2×2, EA1, EA4 |
| `shopify-developer` | CRITICAL | 100 | B | benign |  | AE1×10, PE3×9, RP1×6, SSRF3×5, OH3 |
| `shopify-development` | CRITICAL | 100 | B | benign |  | PE3×40, SC1×3, AE1×2, SSRF3×2, AST4 |
| `shopify-firebase-app` | CRITICAL | 97 | B | benign |  | PE3×8, RP1×3, AE1×2, P2 |
| `skill-audit` | HIGH | 80 | B | benign |  | P1×2, PE3×2, YR4 |
| `skill-comply` | CRITICAL | 100 | B | benign |  | AST4×20, PE3×7, EA4×5, E2×3, AST7×2 |
| `skill-creator` | HIGH | 65 | B | benign |  | AS3×3, E3×3, LP3, RA1, RA2 |
| `skill-developer` | CRITICAL | 100 | B | benign |  | RP1×16, TM3×8, AS1×6, P3, RA2 |
| `skill-installer` | CRITICAL | 88 | B | benign |  | PE3×8, AST4, LP3, RA1, SC1 |
| `skill-retro` | CRITICAL | 90 | B | benign |  | AE1×2, AS3, AST4, LP3, PE3 |
| `skill-scanner` | HIGH | 53 | B | benign |  | E1, EA2, P3, PE3 |
| `skill-security-auditor` | CRITICAL | 100 | B | benign |  | PE3×13, EA1×8, AE1×7, PE2×5, P1×3 |
| `skill-tester` | CRITICAL | 100 | B | benign |  | AST4×4, RA2×2, TM1×2, LP3, PE3 |
| `skill-validator` | CRITICAL | 100 | B | benign |  | PE3×10, SC2×3, AE1×2, LP3, P9 |
| `slideshow` | HIGH | 58 | D | benign |  | RP1×4, AE1, P6 |
| `social-engineer-toolkit` | HIGH | 61 | A | benign |  | PE2×7, YR4×2, TM2 |
| `sora` | CRITICAL | 100 | B | benign |  | AE1×4, AST7×2, AS1, EA2, LP3 |
| `spec` | CRITICAL | 100 | B | benign |  | AE1×2, PE3×2, RA2×2, TM3×2, EA5 |
| `spec-driven-workflow` | HIGH | 57 | D | benign |  | PE3×6, EA2×2, LP3, TT2 |
| `speech` | CRITICAL | 100 | B | benign |  | AST3×2, TT3×2, AS1, AST7, E1 |
| `sql-database-assistant` | HIGH | 52 | D | benign |  | RP1×14, AE1, EA4, LP3 |
| `sse-reconnect-replay-testing` | HIGH | 51 | D | benign |  | AS3×4, AE1×2 |
| `ssh` | HIGH | 79 | B | benign |  | PE2×6, PE3×6, TM2×2 |
| `ssh-penetration-testing` | CRITICAL | 94 | A | benign |  | PE3×9, E1, E3, PE2, YR1 |
| `stability-ai` | HIGH | 54 | B | benign |  | PE3×5, E1×2, LP3, SC1, SC4 |
| `stageshow` | CRITICAL | 93 | D | benign |  | SC1×8, EA3×2, AE1, LP3, MP2 |
| `startup-it-troubleshooting` | CRITICAL | 95 | B | benign |  | PE2×32, TM2×14, E1×2, SC2, TM1 |
| `stock-analysis` | CRITICAL | 96 | C | malicious-leaning | yes | AR2×10, AE4×6, EA2×6, AST7, LP3 |
| `story-lifecycle` | CRITICAL | 84 | D | benign |  | AE1×2, LP3, P1, YR4 |
| `suno-lyrics-to-song` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `supabase-production` | CRITICAL | 97 | B | benign |  | RP1×15, EA2×4, AS2×2, PE3, TM1 |
| `super-code` | CRITICAL | 89 | D | benign |  | AE1×4, TM1×3, EA2 |
| `supply-chain-attack-recon` | CRITICAL | 100 | A | benign |  | PE3×4, SC2×4, E1×2, RP1, YR1 |
| `supply-chain-attack-response` | HIGH | 51 | B | benign |  | E1×2, PE3×2, RP1×2, E5 |
| `supply-chain-guard` | HIGH | 53 | B | benign |  | PE3×21, RA2×6, LP3 |
| `survey-generator` | CRITICAL | 100 | B | benign |  | EA2×2, E1, LP1, TT3 |
| `sybil-glm53-offload-setup` | CRITICAL | 100 | B | benign |  | RP1×9, PE2×4, E1×3, AST3×2, PE5×2 |
| `sybil-inference-optimisation` | CRITICAL | 92 | B | benign |  | RA2×5, AST4×4, TT2×3, TT4×2, LP3 |
| `systematic-debugging` | HIGH | 77 | D | benign |  | PE3×2, AE1, E4, EA4 |
| `tailscale` | CRITICAL | 93 | B | benign |  | PE2×23, PE3×6, TM2×5, E1×4, RA2 |
| `talking-avatar-video` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `task-archive` | CRITICAL | 100 | B | benign |  | AE1×3, TM1×2, EA2, LP3, PE3 |
| `taste-application` | CRITICAL | 100 | B | benign |  | AST4×25, AST3×9, SC4×6, SC1×5, E5×2 |
| `taste-distillation` | HIGH | 76 | B | benign |  | AST4×7, SC1×4, SC4×3, AR2, AST3 |
| `tastegate` | HIGH | 58 | D | benign |  | EA3×5, AE1×2, EA2, LP3 |
| `teams-app-developer` | CRITICAL | 100 | B | benign |  | E1×161, PE3×33, TM3×24, RP1×18, EA2×17 |
| `tech-debt-tracker` | HIGH | 52 | D | benign |  | E1×2, E3, LP3, MP3 |
| `telegraf` | HIGH | 51 | B | benign |  | PE4×4, E1, PE2 |
| `telegram` | CRITICAL | 100 | B | benign |  | E1×23, SC1×12, PE3×9, TT3×5, SC4×4 |
| `terraform-azure` | CRITICAL | 100 | B | benign |  | PE2×5, PE3×4, TM2×4, EA2×2, SC2 |
| `the-judge` | HIGH | 63 | D | benign |  | P9×3, TM3×3, AR2, AST4, LP3 |
| `tilda` | HIGH | 72 | B | benign |  | E1×4, YR1, YR4 |
| `timesfm-forecasting` | HIGH | 73 | B | benign |  | AST4×2, EA4, LP1, TM1 |
| `tlc-implement` | CRITICAL | 100 | B | benign |  | AST4×10, AE1×5, EA2×5, RP1×3, AR2 |
| `tlc-plan` | CRITICAL | 86 | B | benign |  | AST4×3, AE1, E2, EA2, LP3 |
| `tlc-spec-driven` | CRITICAL | 100 | B | benign |  | AST4×14, RP1×8, AST3×6, EA2×5, AE1×3 |
| `tlc-spec-lean` | CRITICAL | 100 | B | benign |  | AST4×5, AE1×3, E2, EA2, LP3 |
| `troubleshoot-observability` | CRITICAL | 100 | B | benign |  | EA2×8, AR3, AST4, E2, LP3 |
| `trtc-ai-oral-coach` | HIGH | 59 | B | benign |  | PE3×5, E1×4, RA2×4, EA2×2 |
| `trtc-ai-realtime-interpreter` | CRITICAL | 94 | B | benign |  | PE3×16, TM1×6, E1×2, RA2×2, AE1 |
| `trtc-ai-service` | CRITICAL | 85 | B | benign |  | PE3×12, RA2×8, E1×4, EA2×4, AE1 |
| `trtc-voice-ai-starter` | HIGH | 55 | B | benign |  | PE3×15, EA2×2, RA2×2, TM3 |
| `turborepo-caching` | HIGH | 53 | B | benign |  | RP1×4, PE3×2, TM2 |
| `turnstile-spin` | CRITICAL | 100 | B | benign |  | E1×22, AE1×8, EA2×4, SC2×3, LP3 |
| `typescript-expert` | HIGH | 64 | B | benign |  | RP1×14, TM1×2, AST4, LP3 |
| `ui-design` | HIGH | 63 | D | benign |  | AE1×3, RP1×3, EA2 |
| `ui-design-system` | HIGH | 63 | D | benign |  | AE1×4, YR4 |
| `ui-diff` | HIGH | 71 | B | benign |  | SC1×10, RP1×5, PE3×4, AE4, EA2 |
| `ui-update` | HIGH | 51 | B | benign |  | AS1, AS3, RA1 |
| `ui-ux-pro-max` | CRITICAL | 100 | D | benign |  | E1×15, EA2×7, PE3×5, RP1×4, OH1×2 |
| `ui-widget-developer` | CRITICAL | 100 | B | benign |  | PE3×10, RP1×7, AE1×5, OH1×2, RA2×2 |
| `ultrafast` | HIGH | 53 | D | benign |  | AS1×2, RP1×2, OH3 |
| `understand-dashboard` | HIGH | 60 | B | benign |  | PE3×4, E1, RA2, TM2 |
| `uspto-database` | CRITICAL | 100 | B | benign |  | E1×8, TT3×3, LP3 |
| `varlock` | CRITICAL | 100 | B | benign |  | PE3×12, AS3×2, E2×2, SC2×2, RA2 |
| `venue-templates` | HIGH | 52 | D | benign |  | EA2×3, AST4, LP3, OH3, P7 |
| `vercel-optimize` | CRITICAL | 91 | D | benign |  | AE1×12, EA2×3, LP3, P6 |
| `verify-observability-fix` | CRITICAL | 100 | B | benign |  | EA2×6, AR3, AST4, E2, LP3 |
| `vibecode-production-qa-validator` | CRITICAL | 89 | B | benign |  | RP1×9, SC2×2, TM2×2, PE3 |
| `videodb` | HIGH | 65 | B | benign |  | LP1×2, PE3×2, RA2 |
| `viral-video-teardown-remake` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `voice-cloning-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `voiceover-narration-studio` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `vpn-setup` | HIGH | 56 | B | benign |  | PE2, RA2, SC2, TM1 |
| `vulnerability-scanner` | CRITICAL | 100 | B | benign |  | PE3×3, AR3×2, TM3×2, AST4, EA4 |
| `web-scraper` | CRITICAL | 89 | B | benign |  | AE1×2, AR1, EA2, PE1, SC2 |
| `web2-recon` | HIGH | 55 | A | benign |  | RA2×3, E1×2, PE3, YR1 |
| `wechat-cover-maker` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `wellally-tech` | HIGH | 60 | B | benign |  | PE3×3, E1, P3 |
| `whatsapp-cloud-api` | CRITICAL | 100 | B | benign |  | PE3×17, SC1×11, AE1×8, SC4×6, E1×4 |
| `windmill` | HIGH | 55 | B | benign |  | PE3×3, RP1×3, E1×2, EA1 |
| `wordpress-penetration-testing` | CRITICAL | 100 | A | benign |  | E1×2, YR2×2, YR4×2, P1, YR1 |
| `workflow-builder` | CRITICAL | 88 | B | benign |  | AE1×3, EA2, LP3, TM1 |
| `wp-acf-to-blocks` | HIGH | 70 | D | benign |  | AE1×3, P2×2 |
| `writing-rules` | HIGH | 59 | D | benign |  | TM1×3, PE3×2 |
| `writing-skills` | HIGH | 60 | B | benign |  | RA1×8, AS3×3, RA2×2 |
| `xray` | HIGH | 52 | B | benign |  | PE2×12, RA2×2, TM2×2 |
| `zhongcao-cover-maker` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |
| `zhongcao-note-copywriter` | HIGH | 77 | B | benign |  | PE3×4, RA1×3, E1×2 |

## What to do with this

1. Bucket C is the manual-read queue; read those files before touching anything.
2. Bucket A is offensive-by-design; do not delete it — keep authorized-use warnings.
3. Bucket B is powerful, not sneaky: narrow sudo, pin deps, strip overlays.
4. Bucket D is static noise; no action.
5. This is an LLM first pass with evidence pointers, not a line-by-line manual audit.

