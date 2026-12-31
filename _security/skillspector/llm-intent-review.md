# LLM intent review of High/Critical skills (2026-12-31 refresh)

Mechanical first pass over the **552 High/Critical** skills from `static-summary.md` (SkillSpector v2.14.0, `--no-llm`, 6636 skills discovered, 6636 scanned OK, 0 failed). This replaces the 2026-09-10 review (v2.11.2, 112 High/Critical of 1,636 skills).

Evidence used (no bulk `SKILL.md` reads):

- Skill catalog name + description (`_catalog/skills-index.json`)
- Static rule IDs and counts (`_security/skillspector/static-report.json`)
- Bucket rules below: mechanical mapping from description keywords, category and rule mix. They are a triage aid, not a manual file review; treat bucket C as a lead list.

## What changed since the September review

- 2026-09-10: 112 High/Critical of 1,636 skills. 2026-12-31: **552** of **6636** (8.3%) — 267 CRITICAL + 285 HIGH.
- Of the old 112: **93 still High/Critical**, **19 dropped to MEDIUM/LOW**.
- **459 High/Critical skills are new** since the September list (upstream sync PR #10 + the 2,532-skill expansion PR #11 account for most).
- No failed scans: all 6636 skills scored OK. The 9 skills that hit the 600s timeout in the first pass were re-scanned with `--timeout 3600` and all passed.

### Category mix of the 552 High/Critical

| Category | Count |
|---|---:|
| General & Miscellaneous | 174 |
| DevOps & CI/CD | 49 |
| Security & Pentesting | 47 |
| AI & LLM | 46 |
| Automation & Integrations | 41 |
| Backend & API | 30 |
| Productivity & Workflow | 25 |
| Azure | 19 |
| Database | 16 |
| SEO & Marketing | 14 |
| Frontend & UI | 12 |
| Cloudflare | 11 |
| Git & Version Control | 8 |
| Mobile | 8 |

### Static rules most common across High/Critical (skills touched)

| Rule | Skills |
|---|---:|
| `PE3` | 273 |
| `E1` | 193 |
| `AE1` | 179 |
| `EA2` | 149 |
| `RP1` | 122 |
| `LP3` | 120 |
| `TM1` | 104 |
| `PE2` | 99 |
| `RA2` | 77 |
| `AST4` | 65 |
| `TM2` | 62 |
| `YR4` | 56 |
| `SC2` | 52 |
| `RA1` | 47 |

## Verdict at a glance

| Bucket | Meaning | Count |
|--------|---------|------:|
| A. Offensive by design | Privilege, exploits or tradecraft **are** the product. High/Critical is expected and useful; keep with an authorized-use warning. | 48 |
| B. Dual-use / operational privilege | The stated job needs shell, credentials, network or agent-config access. Powerful, not sneaky; least-privilege still applies. | 421 |
| C. Unjustified privilege candidates (SDI-2) | Description does not explain the flagged capability. Start here. | 19 |
| D. Likely static noise | Score is driven by URL/document/YARA-keyword volume rather than a privilege story. | 64 |

**552 = 48 + 421 + 19 + 64.**

Intent labels follow SkillSpector: **benign / negligent / malicious-leaning**. Nothing is called confirmed-malicious without a full-file read.

---

## A. Offensive by design (48)

These skills exist to teach or perform pentest, exploit, red-team or post-exploitation work. Static hits on `PE2`, `PE3`, `YR1`, `YR4`, `SSRF1`, `P1`, `AR3` are the syllabus, not a mismatch. Do not delete them because of a static score: require the authorized-use warning (`SQP-2`) and keep them out of unattended loops.

| Skill | Score | What it is (catalog description) | Top rules |
|-------|------:|----------------------------------|-----------|
| `007` | 100 | Security audit, hardening, threat modeling (STRIDE/PASTA), Red/Blue Team, OWASP checks, code review, incident response,… | PE3×26, AR3×5, P1×4, P6×3, YR4×3 |
| `ai-red-teaming` | 100 | Run structured AI red team exercises for jailbreak resistance, data exfiltration | AR3, P1, P6, P7, PE3 |
| `attack-chain` | 100 | Authorized multi-stage attack-path planning and orchestration spanning reconnaissance, initial access, privilege escala… | PE2×5, YR4×5, PE3×4, YR1×4, RA2×2 |
| `aws-penetration-testing` | 100 | Provide comprehensive techniques for penetration testing AWS cloud environments. Covers IAM enumeration, privilege esca… | SSRF1×8, PE2×2, E5, EA2, PE1 |
| `bug-bounty` | 100 | Complete bug bounty workflow | SSRF1×7, RP1×6, E1×4, EA2×4, YR4×3 |
| `cloud-penetration-testing` | 100 | Conduct comprehensive security assessments of cloud infrastructure across Microsoft Azure, Amazon Web Services (AWS), a… | SSRF1×14, PE3×6, E5×3, PE2×3, TM2×2 |
| `cloudflare-security-audit` | 100 | Audit authorized codebases for exploitable vulnerabilities using scoped reconnaissance, adversarial review, validation,… | TM3×4, EA2×2, AE1, P1, PE1 |
| `ethical-hacking-methodology` | 100 | Master the complete penetration testing lifecycle from reconnaissance through reporting. This skill covers the five sta… | YR4×3, PE3×2, PE2, YR1 |
| `hunt-file-upload` | 100 | Hunt file upload bugs | SSRF1×6, PE3×4, TM1×3, E1, TM2 |
| `hunt-k8s` | 100 | Hunt Kubernetes & Docker | PE4×6, E1×5, SC2×5, SSRF1×5, PE5 |
| `hunt-laravel` | 100 | Hunt Laravel specific vulnerabilities | PE3×10, SC2×6, AR3×3, E1×2 |
| `hunt-llm-ai` | 100 | Hunt LLM/AI feature bugs | SSRF1×3, EA2×2, P6×2, EA4, P1 |
| `hunt-rce` | 100 | Hunting skill for rce vulnerabilities. Built from 67 public bug bounty | PE3×9, SC2×3, E1, SSRF1, TM4 |
| `kali-linux` | 100 | Use Kali Linux for authorized penetration testing, security research, and CTF work. Use when a user asks about installi… | PE2×16, RP1×4, TM2×3, YR4×2, TM1 |
| `linux-privilege-escalation` | 100 | Execute systematic privilege escalation assessments on Linux systems to identify and exploit misconfigurations, vulnera… | PE2×24, PE3×8, YR1×3, TM2×2, YR4×2 |
| `metasploit` | 100 | Exploit vulnerabilities with Metasploit Framework. Use when a user asks to exploit known CVEs, generate payloads, perfo… | YR4×3, PE3×2, YR1 |
| `metasploit-framework` | 100 | ⚠️ AUTHORIZED USE ONLY > This skill is for educational purposes or authorized security assessments only. > You must hav… | YR4×2, P1, PE2, YR1 |
| `network-101` | 100 | Configure and test common network services (HTTP, HTTPS, SNMP, SMB) for penetration testing lab environments. Enable ha… | PE2×32, TM2×4, TM1×2, YR4×2, RA2 |
| `pentest-tools` | 100 | Operate 20+ penetration-testing tools (Nmap, Nuclei, SQLMap, FFUF, Hashcat, and more) through structured workflows with… | PE3×588, SSRF1×178, E1×145, YR4×59, SC2×36 |
| `pentest-tools/src-hunter` | 100 | Bug-bounty/SRC vulnerability-hunting workflow: five-phase methodology (intake, recon, enumeration, hunt, report) with a… | PE3×572, SSRF1×175, E1×138, YR4×41, SC2×36 |
| `privilege-escalation-methods` | 100 | Provide comprehensive techniques for escalating privileges from a low-privileged user to root/administrator access on c… | PE2×18, TM2×3, PE3×2, YR4×2, YR1 |
| `reverse-engineering` | 100 | General reverse-engineering methodology for compiled, obfuscated, packed, or virtualized targets: GDB, Frida, angr, Uni… | RA1×20, YR1×7, AE1×5, PE3×5, YR4×5 |
| `security-arsenal` | 100 | Security payloads, bypass tables, wordlists, gf pattern names, always-rejected | PE3×18, SSRF1×9, E1×3, EA2, YR4 |
| `security-pen-testing` | 100 | Authorized penetration testing of an app or API: vulnerability scans, OWASP Top 10 checks, dependency audits and a pent… | SSRF1×12, YR4×2, AE1, EA2, LP3 |
| `supply-chain-attack-recon` | 100 | External recon for software supply-chain attack surface | PE3×4, SC2×4, E1×2, RP1, YR1 |
| `vulnerability-scanner` | 100 | Advanced vulnerability analysis principles. OWASP 2025, Supply Chain Security, attack surface mapping, risk prioritizat… | PE3×3, AR3×2, TM3×2, AST4, EA4 |
| `wordpress-penetration-testing` | 100 | Assess WordPress installations for common vulnerabilities and WordPress 7.0 attack surfaces. | E1×2, YR2×2, YR4×2, P1, YR1 |
| `active-directory-attacks` | 98 | Provide comprehensive techniques for attacking Microsoft Active Directory environments. Covers reconnaissance, credenti… | TM1×2, YR1×2, YR4×2, EA2, PE2 |
| `hunt-xxe` | 96 | Hunting skill for xxe vulnerabilities. | PE3×21, SSRF1×4, E1, YR4 |
| `ssh-penetration-testing` | 94 | Conduct comprehensive SSH security assessments including enumeration, credential attacks, vulnerability exploitation, t… | PE3×9, E1, E3, PE2, YR1 |
| `file-path-traversal` | 93 | Identify and exploit file path traversal (directory traversal) vulnerabilities that allow attackers to read arbitrary f… | PE3×35, E1, PE2, YR2 |
| `okta-attack` | 83 | Okta-as-IdP red-team attack chain | E1×3, SC2×2, YR1, YR4 |
| `hunt-cicd` | 82 | Hunt CI/CD pipeline vulnerabilities | PE3×4, E2×2, RP1, SSRF1 |
| `hunt-lfi` | 81 | Hunt Local File Inclusion (LFI), Remote File Inclusion (RFI), and Path | PE3×24, YR2 |
| `hunt-nextjs` | 80 | Hunt Next.js specific vulnerabilities | PE3×3, E1×2, SC2, SSRF1 |
| `firmware-pentest` | 78 | Firmware penetration testing following the OWASP FSTM nine-stage flow: extraction, EMBA automation, Firmadyne/QEMU emul… | PE2×29, TM2×4, YR4×3 |
| `hunt-springboot` | 77 | Hunt Spring Boot specific vulnerabilities | SC2×8, E1×2, YR2×2 |
| `cloud-iam-deep` | 74 | Cloud IAM red-team attack chain across AWS, Azure, GCP | SSRF1×9, PE3, YR4 |
| `pentest-commands` | 70 | Provide a comprehensive command reference for penetration testing tools including network scanning, exploitation, passw… | YR4×2, YR1 |
| `hunt-ssrf` | 69 | Hunting skill for ssrf vulnerabilities. | SSRF1×25, PE3×2, E1 |
| `scanning-tools` | 64 | Master essential security scanning tools for network discovery, vulnerability assessment, web application testing, wire… | PE2×15, RP1×2, YR4×2, TM1 |
| `social-engineer-toolkit` | 61 | Run authorized red team social engineering assessments with the Social Engineer Toolkit (SET). Use when a user asks to … | PE2×7, YR4×2, TM2 |
| `hunt-cloud-misconfig` | 60 | Hunt cloud / infrastructure misconfigurations. | SSRF1×2, E1, E5, PE3 |
| `hunt-source-leak` | 60 | Hunt source code and build artifact leakage | PE3×6, SC2×2 |
| `dotnet-reverse` | 57 | .NET/C# binary reverse engineering: managed PE analysis, dnSpyEx debugging, de4dot deobfuscation (ConfuserEx/SmartAssem… | YR4×2, AS2, PE2 |
| `ios-redteam-pipeline` | 57 | End-to-end iOS red-team pipeline | RA2×18, PE3×6, SC2×2, E1, P4 |
| `hunt-auth-bypass` | 54 | Hunting skill for auth bypass vulnerabilities. | PE3×2, AE3, E1 |
| `pentagi` | 51 | PentAGI is a self-hosted, autonomous AI penetration-testing system: LLM agents plan and run security tools such as nmap… | PE3×2, TM1×2, E1 |

---

## B. Dual-use / operational privilege (421)

SDI-2 do-not-flag: the capability is a direct requirement of the stated job. Static High/Critical here usually means "this skill is powerful", not "it is pretending to be a calendar reminder while spawning shells". Still worth least-privilege review: narrow sudo, pin dependencies, drop anti-refusal overlays (`AR1`, `AR3`, `P1`) the job does not need.

Top 30 by score (the rest are in the full index):

| Skill | Score | Category | Stated job (catalog) | Top rules |
|-------|------:|----------|----------------------|-----------|
| `2slides-ppt-generator` | 100 | Backend & API | AI-powered presentation generation via the 2slides API — create slides from text, match a reference image sty… | TT3×7, PE3×6, E1×5, SC1×3, SC4×3 |
| `agent-evals` | 100 | AI & LLM | Build automated evaluation suites for AI agents using golden datasets, | RP1×4, P6×3, P1×2, PE3, YR4 |
| `agent-harness` | 100 | AI & LLM | Use when an agent should drive a goal in one of this repo's domains to a verified close, before starting the … | EA2×4, AE1×3, MP1×3, TM1×2, AST4 |
| `agent-sandbox` | 100 | DevOps & CI/CD | Run AI agent code safely in isolated sandboxes with resource limits, audit trails, and kill switches. Use whe… | PE3×4, AS1×2, AR3, PE4, RP1 |
| `ai-agent-security` | 100 | Security & Pentesting | Secure AI agents against prompt injection, tool abuse, and data exfiltration | AE1×10, PE3×7, PE2×6, TM2×4, TM1×3 |
| `ai-security` | 100 | Security & Pentesting | Use when assessing an AI/ML system or LLM agent for prompt injection, jailbreaks, model inversion, data poiso… | AR3×11, MP3×5, P1×4, P6×3, YR4×3 |
| `apple-container` | 100 | DevOps & CI/CD | Build, run, and manage OCI/Linux containers as lightweight per-container VMs on Apple-silicon macOS using App… | PE2×12, AE1×4, PE3×3, RP1×2, E1 |
| `autoskill` | 100 | Backend & API | Analyzes user-requested Screenpipe history windows to detect repeated research workflows, match existing scie… | LP1×2, TT3×2, E1, PE2 |
| `azure-app-onboard` | 100 | Azure | End-to-end orchestrator: from a business idea, app idea, or existing app to running Azure deployment with cos… | EA2×6, AE1×5, PE3×5, RP1×2, TM1×2 |
| `azure-deploy` | 100 | Azure | Execute Azure deployments for ALREADY-PREPARED applications that have existing .azure/deployment-plan.md and … | PE3×20, EA2×6, AE1×4, E1, RA1 |
| `azure-kubernetes` | 100 | Azure | Plan, create, and configure production-ready Azure Kubernetes Service (AKS) clusters. Covers Day-0 checklist,… | PE3×22, TM4×4, EA2×3, PE2×2, TM1×2 |
| `azure-prepare` | 100 | Azure | Prepare azd-based Azure projects for deployment: generates azure.yaml, infrastructure (Bicep/Terraform), and … | PE3×47, TM3×8, RP1×5, E1×2, EA1 |
| `azure-upgrade` | 100 | Azure | Assess and upgrade Azure workloads between plans, tiers, or SKUs, or modernize Azure SDK dependencies in sour… | P2×4, EA2×3, AE1×2, AST4×2, PE3×2 |
| `biomni` | 100 | AI & LLM | Autonomous biomedical AI agent framework for executing complex research tasks across genomics, drug discovery… | PE3×7, AST4×4, MP3×2, EA2, LP3 |
| `bleu` | 100 | AI & LLM | Use this skill whenever a developer wants to turn an idea into a complete, production-ready, end-to-end syste… | EA2×5, AE1×3, AS1×2, RP1×2, AR3 |
| `book-to-skill` | 100 | AI & LLM | Use when turning a book, docs folder or spec collection (PDF, EPUB, DOCX, HTML, Markdown) into an agent skill… | TM3×10, AST4×4, TM1×4, AST3, EA2 |
| `boring-marketing-site-audit` | 100 | SEO & Marketing | Crawl a site and prioritize technical SEO fixes. Use to check robots.txt, sitemaps, noindex, duplicate pages,… | TT3×2, E1, LP3 |
| `brenda-database` | 100 | Database | Access BRENDA enzyme database via SOAP API. Retrieve kinetic parameters (Km, kcat), reaction equations, organ… | PE3×6, AE4×3, AE1×2, LP3, P5 |
| `browse` | 100 | General & Miscellaneous | Drive a real browser via Aside: open pages, click flows, take screenshots, check console. Use for: browse a p… | PE3×97, RA2×39, P1×20, TM1×14, E1×13 |
| `ck` | 100 | General & Miscellaneous | Persistent per-project memory for Claude Code (Context Keeper) driven by deterministic Node.js /ck commands: … | AE1×2, AS1, EA2, LP3, MP3 |
| `claude-automation-recommender` | 100 | Automation & Integrations | Analyze a codebase and recommend Claude Code automations (hooks, subagents, skills, plugins, MCP servers). Us… | PE3×6, EA5×2, RP1×2, AE1, EA2 |
| `claude-code` | 100 | Automation & Integrations | Claude Code is Anthropic's AI coding agent for the terminal, IDEs, desktop and web: it reads a codebase, edit… | EA2×3, EA5×2, RP1×2, AS1, AS2 |
| `claude-code-expert` | 100 | General & Miscellaneous | Especialista profundo em Claude Code - CLI da Anthropic. Maximiza produtividade com atalhos, hooks, MCPs, con… | AS1×7, EA5×5, PE2, SC2, TM1 |
| `cloudflare-zero-trust` | 100 | Cloudflare | Protect internal apps with Cloudflare Access, device posture, and Zero | PE2×7, E1×6, TM2×3, PE3×2, RP1×2 |
| `codex-agents` | 100 | General & Miscellaneous | Ask Codex'', ''check with Codex'', handing Codex a build or review, or stuck between two framings: the Codex … | AS1×5, EA5×2, RA2×2, TT2×2, AE1 |
| `coding-agent-rollout` | 100 | Automation & Integrations | Roll out Claude Code to a team: shared or managed settings, MCP and plugin approval, layered CLAUDE.md, adopt… | EA2×6, AS1×3, TM1×3, AST4×2, E1 |
| `comfyui-gateway` | 100 | Backend & API | REST API gateway for ComfyUI servers. Workflow management, job queuing, webhooks, caching, auth, rate limitin… | PE3×22, RP1×14, E1×10, TM3×8, PE2×4 |
| `command-development` | 100 | Productivity & Workflow | This skill should be used when the user asks to "create a slash command", "add a command", "write a custom co… | AS1×17, TM1×6, AE1×4, P2, RA1 |
| `competitor-analysis` | 100 | General & Miscellaneous | Research competitors with Browserbase discovery, enrichment lanes, screenshots, matrices, and HTML reports. | AE1×5, TM1×3, AS1, LP1, TM2 |
| `computer-use-agents` | 100 | General & Miscellaneous | Build AI agents that interact with computers like humans do - | EA2×17, RP1×3, TM1×3, AR1, E1 |

---

## C. Unjustified privilege candidates — SDI-2 leads (19)

Stated purpose is content, design, docs, research, planning or similar, while the top rules are credentials (`PE3`), sudo (`PE2`), persistence (`RA2`), agent-config snooping (`AS1`/`AS3`) or anti-refusal / hidden-instruction flags. These are the next files worth reading; the heuristic will over- and under-fire, so verify each before editing.

| Skill | Score | Stated job (catalog) | Why it is here | Top rules |
|-------|------:|----------------------|----------------|-----------|
| `careful` | 100 | General & Miscellaneous | Safety guardrails for destructive commands (not for general coding cautions). Use for: careful mode… | TM1×39, TM2×5, EA2, PE2, PE3 |
| `make-pdf` | 100 | General & Miscellaneous | Read first before any PDF (skip ReportLab, WeasyPrint or fpdf): one command turns markdown into a P… | PE2×4, LP1×2, PE3×2, TR2×2, AR2 |
| `prompt-injection-defense` | 100 | General & Miscellaneous | Defend AI systems against prompt injection and indirect prompt attacks | P6×3, P1×2, P7×2, YR4×2, P2 |
| `sharp-edges` | 100 | General & Miscellaneous | sharp-edges | P1×2, AR2, EA2, EA4, RA1 |
| `survey-generator` | 100 | General & Miscellaneous | Generate source-backed AI/ML survey paper artifacts with curated bibliographies and Fireworks/Kimi … | EA2×2, E1, LP1, TT3 |
| `boring-marketing-creative` | 98 | SEO & Marketing | Plan and produce campaign visuals, product media and short advertising videos. | E1×5, EA2×4, PE3×4, RP1×4, LP3 |
| `last30days` | 93 | General & Miscellaneous | Research a topic from the last 30 days on Reddit + X + Web, become an expert, and write copy-paste-… | PE3×16, E1×4, RA2×2, EA4, LP3 |
| `readme` | 88 | General & Miscellaneous | You are an expert technical writer creating comprehensive project documentation. Your goal is to wr… | PE3×3, PE2×2, TM1×2, EA2, RP1 |
| `hig-patterns` | 87 | Apple HIG & Design | Apple Human Interface Guidelines interaction and UX patterns. | EA2×3, RA2×2, AE1, AR2, EA3 |
| `hig-technologies` | 75 | Apple HIG & Design | Check for .claude/apple-design-context.md before asking questions. Use existing context and only as… | EA2×6, P6×3, AE1 |
| `ai-product` | 68 | General & Miscellaneous | Every product will be AI-powered. The question is whether you'll | EA2, P1, P6, YR4 |
| `fable-safe-prompt` | 65 | General & Miscellaneous | Rewrite allowed prompts to reduce false-positive safety triggers without bypassing policy or changi… | AR3, P1, YR4 |
| `audio-transcriber` | 61 | Automation & Integrations | Transform audio recordings into professional Markdown documentation with intelligent summaries usin… | AST4×6, PE2×2, AS3, EA2, LP3 |
| `hig-inputs` | 55 | Apple HIG & Design | Check for .claude/apple-design-context.md before asking questions. Use existing context and only as… | AE1, EA2, P1 |
| `inventory-demand-planning` | 55 | Productivity & Workflow | Codified expertise for demand forecasting, safety stock optimisation, replenishment planning, and p… | AE4×4, AR2×2, EA2, EA3 |
| `oceandive` | 55 | General & Miscellaneous | Supervise OceanDive v1.0.1 on macOS/Windows: zero-key desktop control in Antigravity/DSH or Gemini … | TM1×2, AS1 |
| `stability-ai` | 54 | General & Miscellaneous | Geracao de imagens via Stability AI (SD3.5, Ultra, Core). Text-to-image, img2img, inpainting, upsca… | PE3×5, E1×2, LP3, SC1, SC4 |
| `md-slides` | 53 | General & Miscellaneous | Turn a markdown file into a single-file HTML slide deck with keyboard navigation, presenter notes a… | P2×2, LP3, YR4 |
| `ui-update` | 51 | General & Miscellaneous | Update StyleSeed engine in your project — analyzes what's outdated and updates safely | AS1, AS3, RA1 |

---

## D. Likely static noise (64)

High issue counts here are mostly **documentation shape**, not privilege: `RP1` (every URL looks like a mutable reference), `E1` (any https URL in a catalog), `AE1` (coverage gaps), `P9` (whitespace), `SC1`/`SC4` (unpinned/CVE examples), `YR1`/`YR4` (word "exploit" in docs or QA text), `AST*` (dynamic getattr in SDK docs). Meta-analyzer would likely mark many as false positive.

| Skill | Score | Inflator | Top rules |
|-------|------:|----------|-----------|
| `build-mcpb` | 100 | RP1×8 | RP1×8, AE1×4, EA2, PE3, TM1 |
| `cinetic` | 100 | AE1×16 | AE1×16, E1×10, PE3×5, TM1×4, EA2×2 |
| `cloudflare-deploy` | 100 | RP1×238 | RP1×238, E1×171, PE3×17, SSRF2×9, EA2×6 |
| `declarative-agent-developer` | 100 | RP1×102 | RP1×102, EA2×6, PE3×5, AE1×4, E1×3 |
| `design-how-build-design-system` | 100 | RP1×4 | RP1×4, AE1×3, E1×3, AS3×2, AR2 |
| `fact-check-x-unified` | 100 | AST4×13 | AST4×13, E2×7, LP3, TT1, TT2 |
| `heygen-best-practices` | 100 | E1×137 | E1×137, AE1×9, RP1, SSRF2, YR1 |
| `media-use` | 100 | RP1×29 | RP1×29, P9×13, E1×12, PE3×12, TM1×5 |
| `microsoft-foundry` | 100 | E1×26 | E1×26, EA2×24, AE1×9, SC2×5, PE3×4 |
| `ml-paper-writing` | 100 | EA3×6 | EA3×6, E1×5, AE1×2, TM2×2, EA2 |
| `paper-lookup` | 100 | E1×43 | E1×43, SC2×7, LP1×3, PE3×2, AR2 |
| `research-lookup` | 100 | E1×9 | E1×9, TT3×2, AST4, LP3 |
| `reverse-engineer-marketing` | 100 | AE1×13 | AE1×13, EA2×8, E1×6, P6×2, LP3 |
| `security-best-practices` | 100 | E1×18 | E1×18, PE3×5, TM3×4, EA2×3, TM1×3 |
| `senior-frontend` | 100 | AE1×6 | AE1×6, E1×6, PE3×2, LP3, OH1 |
| `shadcn` | 100 | RP1×73 | RP1×73, AE1×2, EA2×2, RA1×2, AS1 |
| `skill-comply` | 100 | AST4×20 | AST4×20, PE3×7, EA4×5, E2×3, AST7×2 |
| `taste-application` | 100 | AST4×25 | AST4×25, AST3×9, SC4×6, SC1×5, E5×2 |
| `teams-app-developer` | 100 | E1×161 | E1×161, PE3×33, TM3×24, RP1×18, EA2×17 |
| `tlc-implement` | 100 | AST4×10 | AST4×10, AE1×5, EA2×5, RP1×3, AR2 |
| `tlc-spec-driven` | 100 | AST4×14 | AST4×14, RP1×8, AST3×6, EA2×5, AE1×3 |
| `turnstile-spin` | 100 | E1×22 | E1×22, AE1×8, EA2×4, SC2×3, LP3 |
| `ui-ux-pro-max` | 100 | E1×15 | E1×15, EA2×7, PE3×5, RP1×4, OH1×2 |
| `mcp-builder` | 97 | AE1×6 | AE1×6, E1×2, SC1×2, SC4×2, EA1 |
| `senior-backend` | 97 | E1×19 | E1×19, EA2×4, AE1×2, LP3, RP1 |
| `supabase-production` | 97 | RP1×15 | RP1×15, EA2×4, AS2×2, PE3, TM1 |
| `stageshow` | 93 | SC1×8 | SC1×8, EA3×2, AE1, LP3, MP2 |
| `independent-review` | 91 | AST4×9 | AST4×9, E2×5, RA2×2, LP3, PE3 |
| `vercel-optimize` | 91 | AE1×12 | AE1×12, EA2×3, LP3, P6 |
| `postgresql-cli` | 89 | P9×17 | P9×17, AE1×2, PE2×2, EA2, OH1 |
| `vibecode-production-qa-validator` | 89 | RP1×9 | RP1×9, SC2×2, TM2×2, PE3 |
| `cloudflare` | 85 | E1×124 | E1×124, RP1×32, PE3×8, EA2×3, EA4 |
| `platform-engineering` | 81 | AE1×8 | AE1×8, PE3×2, E1, RP1 |
| `e2e` | 79 | RP1×80 | RP1×80, AE1×3, PE3×2 |
| `eas-simulator` | 79 | RP1×101 | RP1×101, AS2×2, PE3×2, RA2 |
| `taste-distillation` | 76 | AST4×7 | AST4×7, SC1×4, SC4×3, AR2, AST3 |
| `open-webui` | 75 | E1×8 | E1×8, RP1×4, PE3×2, PE5, TM3 |
| `second-deposit-igaming` | 75 | AE4×6 | AE4×6, RA2×2, TT2×2, AST7, E1 |
| `expo-brownfield` | 72 | RP1×21 | RP1×21, TM1×3, PE2×2, RA2×2 |
| `ui-diff` | 71 | SC1×10 | SC1×10, RP1×5, PE3×4, AE4, EA2 |
| `playwright-skill` | 70 | RP1×13 | RP1×13, AE1×6, EA3, LP3, SC1 |
| `senior-qa` | 70 | RP1×20 | RP1×20, AE1×3, E1×2, LP3 |
| `drawio-diagrams` | 69 | AST4×6 | AST4×6, TT2×6, AST7×5, AR2, LP3 |
| `lab-hardware-cad` | 69 | AE1×7 | AE1×7, AST3×2, AE4, AST7 |
| `react-dev` | 68 | AE1×12 | AE1×12, E1, MP3 |
| `remotion-video-creation` | 68 | RP1×12 | RP1×12, AE1×3, E1, EA4 |
| `dependency-auditor` | 67 | SC4×20 | SC4×20, LP3 |
| `mcp-integration` | 67 | E1×13 | E1×13, EA1×2, PE3×2, P1, RP1 |
| `monte-carlo-push-ingestion` | 66 | AST7×29 | AST7×29, E1×13, PE3×2, LP3, SC2 |
| `data-feeds` | 65 | AE1×6 | AE1×6, E1×3, LP3 |
| `movekit` | 65 | RP1×8 | RP1×8, AE1×2, E1×2, EA2 |
| `typescript-expert` | 64 | RP1×14 | RP1×14, TM1×2, AST4, LP3 |
| `bright-data-best-practices` | 62 | E1×74 | E1×74, AE1×6, EA2 |
| `identity-access-management` | 61 | E1×14 | E1×14, TM1×2, SC2 |
| `3d-science-shorts` | 60 | AST4×10 | AST4×10, LP3, OH3, SSRF2, TM1 |
| `cloudflare-email-service` | 59 | E1×9 | E1×9, RP1×7, AE1×2 |
| `m365-agent-evaluator` | 59 | RP1×61 | RP1×61, P6×2, PE3 |
| `remotion-to-hyperframes` | 57 | RP1×13 | RP1×13, SC1×9, SC4×6, AE1, E1 |
| `entra-agent-id` | 56 | E1×8 | E1×8, AE1×3 |
| `imaging-data-commons` | 55 | E1×21 | E1×21, E5×3, AR2, EA4, LP3 |
| `gemini` | 54 | EA5×18 | EA5×18, EA2×5 |
| `cloudflare-r2` | 53 | RP1×9 | RP1×9, E1×3, E5×3, TM1 |
| `hf-cloud-serving-image-selection` | 52 | AST4×5 | AST4×5, TT2×4, E1, LP3, RP1 |
| `sql-database-assistant` | 52 | RP1×14 | RP1×14, AE1, EA4, LP3 |

---

## Full index (all 552)

Legend: **A** offensive-by-design · **B** dual-use/operational · **C** unjustified privilege candidate · **D** likely noise. Primary bucket only.

| Skill | Sev | Score | Bucket | Top rules |
|-------|-----|------:|--------|-----------|
| `007` | CRITICAL | 100 | A | PE3×26, AR3×5, P1×4, P6×3, YR4×3 |
| `2slides-ppt-generator` | CRITICAL | 100 | B | TT3×7, PE3×6, E1×5, SC1×3, SC4×3 |
| `3d-science-shorts` | HIGH | 60 | D | AST4×10, LP3, OH3, SSRF2, TM1 |
| `3proxy` | HIGH | 57 | B | PE2×17, PE3×2, TM2 |
| `3x-ui` | CRITICAL | 93 | B | PE2×12, E1×2, TM2×2, PE5, SC2 |
| `a11y-audit` | HIGH | 58 | B | AE1×5, EA2, LP3 |
| `a7s-analytics` | HIGH | 53 | B | AS2×2, YR4 |
| `active-directory-attacks` | CRITICAL | 98 | A | TM1×2, YR1×2, YR4×2, EA2, PE2 |
| `activepieces` | HIGH | 59 | B | P3×2, RP1×2, PE3 |
| `ads` | HIGH | 58 | B | MP3×3, AR2 |
| `agent-evals` | CRITICAL | 100 | B | RP1×4, P6×3, P1×2, PE3, YR4 |
| `agent-evaluation` | HIGH | 76 | B | P1×2, AE4, P6, YR4 |
| `agent-harness` | CRITICAL | 100 | B | EA2×4, AE1×3, MP1×3, TM1×2, AST4 |
| `agent-instructions` | HIGH | 73 | B | AE1×2, EA2, LP3, MP3 |
| `agent-sandbox` | CRITICAL | 100 | B | PE3×4, AS1×2, AR3, PE4, RP1 |
| `agenthub` | CRITICAL | 98 | B | AST4×7, AS3×5, TM1×2, LP3, RA1 |
| `agents-autogpt` | HIGH | 62 | B | PE3×5, PE2×2, SSRF2, TM2 |
| `agents-generator` | CRITICAL | 91 | B | RP1×7, AE1×2, AR2, MP3 |
| `ai-agent-security` | CRITICAL | 100 | B | AE1×10, PE3×7, PE2×6, TM2×4, TM1×3 |
| `ai-audiobook-narration` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-headshot-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-image-generation-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-image-realism` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-logo-maker` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-multilingual-dubbing` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-photo-restyler` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-podcast-voiceover` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `ai-product` | HIGH | 68 | C | EA2, P1, P6, YR4 |
| `ai-red-teaming` | CRITICAL | 100 | A | AR3, P1, P6, P7, PE3 |
| `ai-security` | CRITICAL | 100 | B | AR3×11, MP3×5, P1×4, P6×3, YR4×3 |
| `ai-storyboard-generator` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `aider` | HIGH | 52 | B | PE3×2, RP1, SC2 |
| `aks-network-capture` | CRITICAL | 88 | B | TM4×8, TM1×6, LP3, RA2 |
| `aks-troubleshooting` | CRITICAL | 88 | B | AE1×4, PE3×2, LP3, TM1 |
| `alphafold-database` | CRITICAL | 86 | B | E5, SC2, TM1, TM2, YR4 |
| `android-dev` | HIGH | 78 | B | PE3×5, AE1×2, RP1×2 |
| `angular-developer` | HIGH | 74 | B | RP1×3, AE1×2, EA2×2, P4, RA2 |
| `anything-llm` | HIGH | 64 | B | PE3×6, PE5×2, E1 |
| `api-design-reviewer` | HIGH | 74 | B | AE1×2, TM1×2, LP3 |
| `api-security` | HIGH | 60 | B | PE3×3, SSRF1×2 |
| `apify-integration-development` | HIGH | 53 | B | E1×4, AE1×2, OH3 |
| `apple-container` | CRITICAL | 100 | B | PE2×12, AE1×4, PE3×3, RP1×2, E1 |
| `arm-templates` | HIGH | 70 | B | PE2, PE3, SC2, TM2 |
| `assess-observability-health` | HIGH | 60 | B | PE3×2, EA2, LP3, P3 |
| `attack-chain` | CRITICAL | 100 | A | PE2×5, YR4×5, PE3×4, YR1×4, RA2×2 |
| `attribution` | HIGH | 63 | B | AE1×3, PE3 |
| `audio-transcriber` | HIGH | 61 | C | AST4×6, PE2×2, AS3, EA2, LP3 |
| `audit-skills` | CRITICAL | 91 | B | TM1×3, RA2×2, SC2, YR1 |
| `auth-implementation-patterns` | HIGH | 68 | B | PE3×3, AE1×2 |
| `autoplan` | HIGH | 54 | B | AE1, EA5, TR2 |
| `autoresearch-agent` | HIGH | 70 | B | AST4×6, TM1×3, EA4, LP3 |
| `autoskill` | CRITICAL | 100 | B | LP1×2, TT3×2, E1, PE2 |
| `aws-cli` | HIGH | 72 | B | E5×5, PE2×2, E1, PE3, RA1 |
| `aws-penetration-testing` | CRITICAL | 100 | A | SSRF1×8, PE2×2, E5, EA2, PE1 |
| `azure-ai` | HIGH | 60 | B | PE3×5, E1×2, LP3, RA2 |
| `azure-app-onboard` | CRITICAL | 100 | B | EA2×6, AE1×5, PE3×5, RP1×2, TM1×2 |
| `azure-app-onboard-prereq` | HIGH | 57 | B | RP1×5, EA2, LP3, P6 |
| `azure-appservice-deploy` | CRITICAL | 98 | B | AE1×2, EA2×2, PE3×2, RA2, TM2 |
| `azure-cloud-migrate` | HIGH | 58 | B | RP1×4, P4×2, PE3×2, EA2 |
| `azure-compute` | CRITICAL | 96 | B | PE3×18, EA2×3, AE1, TM1 |
| `azure-deploy` | CRITICAL | 100 | B | PE3×20, EA2×6, AE1×4, E1, RA1 |
| `azure-diagnostics` | HIGH | 74 | B | EA2, LP3, PE2, PE3, TM2 |
| `azure-kubernetes` | CRITICAL | 100 | B | PE3×22, TM4×4, EA2×3, PE2×2, TM1×2 |
| `azure-kubernetes/azure-kubernetes-app-deploy` | CRITICAL | 81 | B | TM4×4, TM1×2, TM2×2, PE2, PE3 |
| `azure-kubernetes/azure-kubernetes-automatic-readiness` | HIGH | 68 | B | PE3×21, EA2×2, PE2, PE4 |
| `azure-prepare` | CRITICAL | 100 | B | PE3×47, TM3×8, RP1×5, E1×2, EA1 |
| `azure-sql` | HIGH | 54 | B | E1, PE2, SC2, TM2 |
| `azure-upgrade` | CRITICAL | 100 | B | P2×4, EA2×3, AE1×2, AST4×2, PE3×2 |
| `azure-validate` | CRITICAL | 89 | B | PE3×19, AE1×2, RA1 |
| `azure-vms` | CRITICAL | 93 | B | PE2×2, PE3×2, RA2, SC2, TM2 |
| `backup-recovery` | HIGH | 68 | B | PE3×24, TM1×2, RA2 |
| `bash-defensive-patterns` | HIGH | 54 | B | EA2, RA2, TM1, TM2 |
| `beatra` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `beatra-ai-video-studio` | HIGH | 70 | B | RA1×8, PE3×3 |
| `benchmark-models` | HIGH | 80 | B | AS1×2, PE3×2, EA5 |
| `bifrost` | HIGH | 72 | B | AS1×2, E1×2, PE3×2, TM3 |
| `bifrost-gateway` | HIGH | 62 | B | RP1×5, AS1×2, E1×2, TM3 |
| `biomni` | CRITICAL | 100 | B | PE3×7, AST4×4, MP3×2, EA2, LP3 |
| `bioservices` | HIGH | 59 | B | LP1×2, E4 |
| `bleu` | CRITICAL | 100 | B | EA2×5, AE1×3, AS1×2, RP1×2, AR3 |
| `book-to-skill` | CRITICAL | 100 | B | TM3×10, AST4×4, TM1×4, AST3, EA2 |
| `boring-marketing-creative` | CRITICAL | 98 | C | E1×5, EA2×4, PE3×4, RP1×4, LP3 |
| `boring-marketing-find-local-clients` | HIGH | 65 | B | LP3, TT3 |
| `boring-marketing-meta-ads` | HIGH | 69 | B | AE1×2, EA2, LP3, PE3 |
| `boring-marketing-site-audit` | CRITICAL | 100 | B | TT3×2, E1, LP3 |
| `boring-marketing-start-here` | HIGH | 78 | B | PE3×9, EA2×2, AE1, LP3 |
| `brenda-database` | CRITICAL | 100 | B | PE3×6, AE4×3, AE1×2, LP3, P5 |
| `bright-data-best-practices` | HIGH | 62 | D | E1×74, AE1×6, EA2 |
| `browse` | CRITICAL | 100 | B | PE3×97, RA2×39, P1×20, TM1×14, E1×13 |
| `bug-bounty` | CRITICAL | 100 | A | SSRF1×7, RP1×6, E1×4, EA2×4, YR4×3 |
| `build-mcpb` | CRITICAL | 100 | D | RP1×8, AE1×4, EA2, PE3, TM1 |
| `bun-development` | CRITICAL | 89 | B | PE3×2, SC2×2, TM2×2, RP1 |
| `caddy` | CRITICAL | 92 | B | PE2×13, PE3×6, TM2×4, E1×2, RP1 |
| `careful` | CRITICAL | 100 | C | TM1×39, TM2×5, EA2, PE2, PE3 |
| `carrier-relationship-management` | HIGH | 57 | B | AE1×2, AR2 |
| `cellprofiler` | HIGH | 77 | B | AR2×2, RA1×2, AST4, LP3 |
| `cf-crawl` | HIGH | 58 | B | E1×8, PE3×4, SC2 |
| `chatgpt-plugin` | HIGH | 68 | B | AS2, EA1, LP3, PE3, RP1 |
| `ci-audit` | HIGH | 62 | B | TM1×4, EA5 |
| `cicd-automation-workflow-automate` | CRITICAL | 83 | B | PE3×8, RP1×3, AE1×2, EA2 |
| `cinetic` | CRITICAL | 100 | D | AE1×16, E1×10, PE3×5, TM1×4, EA2×2 |
| `ck` | CRITICAL | 100 | B | AE1×2, AS1, EA2, LP3, MP3 |
| `claimable-postgres` | HIGH | 57 | B | RP1×4, EA2×3, PE3×3, E1 |
| `claude-agents` | CRITICAL | 97 | B | AST4×2, TT2×2, AS2, E2, EA5 |
| `claude-api` | HIGH | 65 | B | E1×6, E4×3, EA2×2, MP2 |
| `claude-automation-recommender` | CRITICAL | 100 | B | PE3×6, EA5×2, RP1×2, AE1, EA2 |
| `claude-code` | CRITICAL | 100 | B | EA2×3, EA5×2, RP1×2, AS1, AS2 |
| `claude-code-expert` | CRITICAL | 100 | B | AS1×7, EA5×5, PE2, SC2, TM1 |
| `claude-delegate` | HIGH | 52 | B | EA2×2, EA5, PE3 |
| `claude-in-chrome-troubleshooting` | CRITICAL | 85 | B | AS1×3, TM1×3, RA2 |
| `claude-ready` | HIGH | 57 | B | AS2×2, EA2, PE3 |
| `claude-security` | HIGH | 64 | B | EA2×3, P4×2, AS1, EA3, PE3 |
| `cline-pilot` | CRITICAL | 95 | B | EA2×4, RA2×4, TM1×3, AST4×2, RP1×2 |
| `cloud-iam-deep` | HIGH | 74 | A | SSRF1×9, PE3, YR4 |
| `cloud-penetration-testing` | CRITICAL | 100 | A | SSRF1×14, PE3×6, E5×3, PE2×3, TM2×2 |
| `cloudflare` | CRITICAL | 85 | D | E1×124, RP1×32, PE3×8, EA2×3, EA4 |
| `cloudflare-deploy` | CRITICAL | 100 | D | RP1×238, E1×171, PE3×17, SSRF2×9, EA2×6 |
| `cloudflare-email-service` | HIGH | 59 | D | E1×9, RP1×7, AE1×2 |
| `cloudflare-r2` | HIGH | 53 | D | RP1×9, E1×3, E5×3, TM1 |
| `cloudflare-security-audit` | CRITICAL | 100 | A | TM3×4, EA2×2, AE1, P1, PE1 |
| `cloudflare-zero-trust` | CRITICAL | 100 | B | PE2×7, E1×6, TM2×3, PE3×2, RP1×2 |
| `codebase-aware-ui-prompts` | HIGH | 57 | B | RP1×4, AE1×2, EA2 |
| `codebase-cleanup-deps-audit` | HIGH | 54 | B | AE1×2, E1×2, RP1 |
| `codex` | CRITICAL | 81 | B | AS1×2, AE1, EA5 |
| `codex-agents` | CRITICAL | 100 | B | AS1×5, EA5×2, RA2×2, TT2×2, AE1 |
| `coding-agent` | HIGH | 51 | B | EA5×6, RP1×3 |
| `coding-agent-rollout` | CRITICAL | 100 | B | EA2×6, AS1×3, TM1×3, AST4×2, E1 |
| `comfyui` | HIGH | 68 | B | E1×2, SC2×2, SC10 |
| `comfyui-gateway` | CRITICAL | 100 | B | PE3×22, RP1×14, E1×10, TM3×8, PE2×4 |
| `command-development` | CRITICAL | 100 | B | AS1×17, TM1×6, AE1×4, P2, RA1 |
| `commit-craft` | HIGH | 52 | B | PE3×9, AST4×3, LP3 |
| `competitor-analysis` | CRITICAL | 100 | B | AE1×5, TM1×3, AS1, LP1, TM2 |
| `computer-use-agents` | CRITICAL | 100 | B | EA2×17, RP1×3, TM1×3, AR1, E1 |
| `conductor-manage` | CRITICAL | 83 | B | RA2×3, AE1×2, TM1×2 |
| `connect-observability` | CRITICAL | 100 | B | EA2×7, AST4×2, PE3×2, AR3, E2 |
| `consul` | CRITICAL | 81 | B | PE2×4, PE3×4, TM2×3, E1 |
| `container-security-hardening` | CRITICAL | 100 | B | RP1×10, TM1×5, PE2×3, PE5×2, AR2 |
| `continue-dev` | CRITICAL | 82 | B | AS1×3, PE3×2, EA2, RA2, RP1 |
| `continuous-learning-v2` | CRITICAL | 100 | B | TT2×9, AS1×6, EA2×6, AST4×3, TM2×3 |
| `conversion-tracking` | CRITICAL | 100 | B | AR2×5, PE3×4, E1×2, EA2×2, LP3 |
| `crowdsec` | HIGH | 73 | B | PE2×30, PE3×6, TM2×5 |
| `dask` | HIGH | 80 | B | AE1×2, PE3×2, MP3 |
| `data-feeds` | HIGH | 65 | D | AE1×6, E1×3, LP3 |
| `datalad` | HIGH | 71 | B | TM1×3, AR2, PE3 |
| `declarative-agent-developer` | CRITICAL | 100 | D | RP1×102, EA2×6, PE3×5, AE1×4, E1×3 |
| `demo` | CRITICAL | 100 | B | TM1×4, AE1×2, PE3×2, PE5×2, TM2×2 |
| `denario` | CRITICAL | 88 | B | PE3×8, RP1×8, PE2, SC2, TM2 |
| `dependency-auditor` | HIGH | 67 | D | SC4×20, LP3 |
| `design-consultation` | HIGH | 78 | B | E1×3, EA2×2, AE1, EA5, OH3 |
| `design-how-build-design-system` | CRITICAL | 100 | D | RP1×4, AE1×3, E1×3, AS3×2, AR2 |
| `design-how-make-font` | CRITICAL | 100 | B | E1×3, AST4×2, TT2×2, AE1, LP3 |
| `design-how-make-logo` | HIGH | 68 | B | E1×4, AE1, AST4, LP3, RP1 |
| `design-mirror` | HIGH | 56 | B | E1×4, TM1×2, LP3 |
| `design-qa` | HIGH | 78 | B | AE1×2, AR2×2, RP1×2, LP3 |
| `design-shotgun` | CRITICAL | 92 | B | AE1, AR1, E1, EA5, TM1 |
| `devcontainers-nix` | HIGH | 63 | B | TM1×4, RP1×2, SC2, TM2 |
| `devops-deploy` | CRITICAL | 88 | B | E1×2, EA2×2, TM1×2, YR1 |
| `devops-iac-engineer` | CRITICAL | 100 | B | PE3×13, AE1×4, EA2×2, TM1×2, AST4 |
| `diary` | CRITICAL | 100 | B | TT2×3, AST4×2, EA2×2, AST7, E1 |
| `diffdock` | CRITICAL | 85 | B | RP1×4, AST3, AST7, EA2, SC3 |
| `digital-twin` | HIGH | 54 | B | AS1×2, EA5 |
| `distributed-debugging-debug-trace` | CRITICAL | 81 | B | AE1×2, AR3, P1, TM3 |
| `dnanexus-integration` | HIGH | 72 | B | AE1×3, AST7×3, E1, EA2, EA3 |
| `docker-compose` | HIGH | 54 | B | PE3×4, PE4, TM3 |
| `docker-development` | CRITICAL | 100 | B | TM1×10, PE3×3, PE4×2, LP3, OH3 |
| `dockurr-windows` | CRITICAL | 99 | B | PE2×4, TM1×2, TM2×2, PE5, TM4 |
| `dokku` | HIGH | 76 | B | PE2×20, PE3×4, TM2×2 |
| `dokploy` | HIGH | 53 | B | E1×3, PE2×3, PE3×2, EA2 |
| `doppler` | HIGH | 52 | B | PE3×13, EA1, PE2, RP1 |
| `dotlottie-bundle-validation` | HIGH | 51 | B | AS3×3, AE1×2 |
| `dotnet-reverse` | HIGH | 57 | A | YR4×2, AS2, PE2 |
| `drawio-diagrams` | HIGH | 69 | D | AST4×6, TT2×6, AST7×5, AR2, LP3 |
| `e2e` | HIGH | 79 | D | RP1×80, AE1×3, PE3×2 |
| `eas-simulator` | HIGH | 79 | D | RP1×101, AS2×2, PE3×2, RA2 |
| `ebpf-observability` | HIGH | 67 | B | PE2×36, PE3×2, E1, SSRF1 |
| `ecc-contribution-review` | CRITICAL | 94 | B | MP2×11, AS3×9, AST3×6, AST4×2, AR3 |
| `ecl-harness-engineer` | CRITICAL | 100 | B | PE3×7, RP1×7, TM1×5, AE1×2, EA2×2 |
| `ecommerce-listing-image-set` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `electron-drive-skill` | CRITICAL | 88 | B | AE1×3, TM3×2, EA1, LP3, PE3 |
| `embedded-agents-agent-sdk` | CRITICAL | 100 | B | PE3×4, AS2×3, EA2×2, AE1, E4 |
| `embedded-agents-messages-api` | CRITICAL | 100 | B | PE3×9, AS2×5, AE1×4, AS3, E4 |
| `entra-agent-id` | HIGH | 56 | D | E1×8, AE1×3 |
| `entra-app-registration` | CRITICAL | 100 | B | PE3×24, PE1×7, AE1×4, P6×2, EA2 |
| `env-secrets-manager` | HIGH | 67 | B | PE3×8, TM1×2, E1, LP3 |
| `environment-setup-guide` | CRITICAL | 100 | B | PE2×12, PE3×8, TM3×3, RA2×2, E1 |
| `epic-design` | HIGH | 68 | B | AE1×7, LP3, P2 |
| `error-resolver` | CRITICAL | 100 | B | PE2×15, RP1×14, E1×7, PE3×5, TM1×5 |
| `ethical-hacking-methodology` | CRITICAL | 100 | A | YR4×3, PE3×2, PE2, YR1 |
| `evaluation-bigcode-evaluation-harness` | HIGH | 55 | B | RP1×10, P6×2, PE2×2 |
| `evaluation-nemo-evaluator` | HIGH | 73 | B | PE2×3, PE3×2, E1, P1 |
| `expo-brownfield` | HIGH | 72 | D | RP1×21, TM1×3, PE2×2, RA2×2 |
| `expo-data-fetching` | CRITICAL | 85 | B | PE3×8, E1×7, AE1×2, RP1×2 |
| `extract-taste` | HIGH | 57 | B | AE1, AS3, LP3, P2 |
| `fable-safe-prompt` | HIGH | 65 | C | AR3, P1, YR4 |
| `fact-check-x-unified` | CRITICAL | 100 | D | AST4×13, E2×7, LP3, TT1, TT2 |
| `falco` | CRITICAL | 100 | B | PE3×6, PE2×5, YR3×2, PE4, PE5 |
| `fastmcp-server` | CRITICAL | 92 | B | PE3×14, EA2×10, P6×2, RP1×2, E1 |
| `feature-tracking` | CRITICAL | 98 | B | P1×2, AR3, RA1, YR4 |
| `fictiv` | CRITICAL | 99 | B | AE1×2, E4×2, PE1×2, LP3, P6 |
| `file-path-traversal` | CRITICAL | 93 | A | PE3×35, E1, PE2, YR2 |
| `fine-tuning-axolotl` | CRITICAL | 100 | B | OH3×4, EA3×2, MP2×2, MP3×2, TM2×2 |
| `fine-tuning-unsloth` | CRITICAL | 100 | B | TM2×34, SC2×30, PE2×23, RP1×17, P9×11 |
| `firmware-pentest` | HIGH | 78 | A | PE2×29, TM2×4, YR4×3 |
| `flight-deck` | CRITICAL | 90 | B | AE1×2, MP3×2, EA5 |
| `foundry-iq` | HIGH | 56 | B | EA2×22, AR2×3, LP3 |
| `frontend-seo` | HIGH | 56 | B | OH1×2, AE1, RP1 |
| `gan-style-harness` | HIGH | 59 | B | EA5×4, MP3 |
| `gateguard` | CRITICAL | 86 | B | TM1×3, AE1×2, PE3 |
| `gcp-cloud-run` | CRITICAL | 90 | B | TM1×2, AR1, E1, PE2, RA2 |
| `gcp-firestore` | HIGH | 65 | B | P1, RA1, YR4 |
| `gemini` | HIGH | 54 | D | EA5×18, EA2×5 |
| `gemini-agents` | CRITICAL | 100 | B | AST4×5, TT2×4, AS1×2, E2×2, EA2 |
| `gemini-cli` | HIGH | 68 | B | RP1×3, AS1×2, EA5 |
| `gemini-omni-flash-api` | CRITICAL | 100 | B | AST4×7, AS3, LP3, TT3, TT5 |
| `gemlatch-delegate` | HIGH | 64 | B | AS1×3, AR3, RA2 |
| `generate-image` | HIGH | 76 | B | PE3×5, LP1×2, E1 |
| `geomaster` | HIGH | 51 | B | E1×4, E5, EA2, LP3, RA1 |
| `gepetto` | HIGH | 59 | B | EA5×2, E4, RP1 |
| `git-guardrails-claude-code` | HIGH | 62 | B | AS1×2, TM1×2 |
| `git-pr-review` | HIGH | 61 | B | P1, P6, YR4 |
| `git-worktree-manager` | CRITICAL | 100 | B | PE3×4, AST4×2, TT5×2, EA2, LP3 |
| `gitlab-ci` | CRITICAL | 82 | B | PE2×3, E5, PE4, SC2, TM2 |
| `gitnexus` | HIGH | 52 | B | RP1×4, EA5, TM1 |
| `gitops-workflow` | CRITICAL | 86 | B | PE3×3, EA2, PE2, SC2, TM2 |
| `go-rod-master` | HIGH | 68 | B | AE1×3, LP3, PE3 |
| `google-analytics` | HIGH | 65 | B | PE3×4, SC1×3, SC4×2, AE1, LP3 |
| `google-workspace-cli` | CRITICAL | 86 | B | PE3×29, AST4×7, RP1×3, PE2×2, RA2×2 |
| `goose` | HIGH | 66 | B | PE3×2, RP1×2, EA2, EA5 |
| `gpu-server-management` | CRITICAL | 100 | B | PE2×31, TM2×5, PE3×4, RP1×2, PE5 |
| `graphrag` | CRITICAL | 83 | B | PE3×2, TM1×2, TM3×2, EA5 |
| `gstack-upgrade` | CRITICAL | 100 | B | RA2×11, TM1×9, TM2×3, AS1×2, EA2×2 |
| `guardrail-hooks` | CRITICAL | 99 | B | AE1×3, AS1×3, AST4, E2, LP3 |
| `harness-eval` | HIGH | 60 | B | AE1×2, EA3×2, AS3, LP3 |
| `helm-chart-builder` | CRITICAL | 100 | B | AE1×5, PE3×3, TM4×3, PE2×2, LP3 |
| `heygen-best-practices` | CRITICAL | 100 | D | E1×137, AE1×9, RP1, SSRF2, YR1 |
| `hf-cli` | HIGH | 70 | B | PE3×4, SC2, TM1 |
| `hf-cloud-serving-image-selection` | HIGH | 52 | D | AST4×5, TT2×4, E1, LP3, RP1 |
| `hig-inputs` | HIGH | 55 | C | AE1, EA2, P1 |
| `hig-patterns` | CRITICAL | 87 | C | EA2×3, RA2×2, AE1, AR2, EA3 |
| `hig-technologies` | HIGH | 75 | C | EA2×6, P6×3, AE1 |
| `hivemind` | CRITICAL | 82 | B | AE1×6, AR2, EA3, EA4, LP3 |
| `home-assistant` | HIGH | 62 | B | PE3×4, TM4×2, E1 |
| `homelab-pihole-dns` | HIGH | 54 | B | PE2×10, PE3, RA2, TM2 |
| `homelab-wireguard-vpn` | HIGH | 53 | B | PE2×16, TM2×3, RA2 |
| `hook-development` | CRITICAL | 100 | B | AE1×6, PE3×3, TM1×2, E1, LP3 |
| `hookify-rules` | HIGH | 61 | B | TM1×3, PE3×2 |
| `http-range-response-testing` | HIGH | 51 | B | AS3×3, AE1×2 |
| `hugging-face-jobs` | HIGH | 67 | B | E5×11, E1×4, PE1×4, EA2×2, EA1 |
| `hugging-face-model-trainer` | CRITICAL | 100 | B | PE2×9, AST4×4, E5×3, TM2×3, PE1×2 |
| `huggingface-tool-builder` | CRITICAL | 90 | B | AE1, LP3, TT3 |
| `human-gate` | HIGH | 55 | B | AST3×2, AE1, AST4, LP3 |
| `hunt-auth-bypass` | HIGH | 54 | A | PE3×2, AE3, E1 |
| `hunt-cicd` | CRITICAL | 82 | A | PE3×4, E2×2, RP1, SSRF1 |
| `hunt-cloud-misconfig` | HIGH | 60 | A | SSRF1×2, E1, E5, PE3 |
| `hunt-file-upload` | CRITICAL | 100 | A | SSRF1×6, PE3×4, TM1×3, E1, TM2 |
| `hunt-k8s` | CRITICAL | 100 | A | PE4×6, E1×5, SC2×5, SSRF1×5, PE5 |
| `hunt-laravel` | CRITICAL | 100 | A | PE3×10, SC2×6, AR3×3, E1×2 |
| `hunt-lfi` | CRITICAL | 81 | A | PE3×24, YR2 |
| `hunt-llm-ai` | CRITICAL | 100 | A | SSRF1×3, EA2×2, P6×2, EA4, P1 |
| `hunt-nextjs` | HIGH | 80 | A | PE3×3, E1×2, SC2, SSRF1 |
| `hunt-rce` | CRITICAL | 100 | A | PE3×9, SC2×3, E1, SSRF1, TM4 |
| `hunt-source-leak` | HIGH | 60 | A | PE3×6, SC2×2 |
| `hunt-springboot` | HIGH | 77 | A | SC2×8, E1×2, YR2×2 |
| `hunt-ssrf` | HIGH | 69 | A | SSRF1×25, PE3×2, E1 |
| `hunt-xxe` | CRITICAL | 96 | A | PE3×21, SSRF1×4, E1, YR4 |
| `hyperframes-cli` | HIGH | 72 | B | AE1, EA2, PE3, TM1 |
| `hypogenic` | CRITICAL | 99 | B | E1×5, PE3×2, AST10, EA2, LP1 |
| `idea-to-blueprint` | CRITICAL | 100 | B | P2×24, AE1×4, LP3, OH3, P6 |
| `identity-access-management` | HIGH | 61 | D | E1×14, TM1×2, SC2 |
| `imagegen` | CRITICAL | 100 | B | AE1×5, EA2×2, AS1, AST7, LP3 |
| `imaging-data-commons` | HIGH | 55 | D | E1×21, E5×3, AR2, EA4, LP3 |
| `improve-animations` | HIGH | 66 | B | P2×4, P1, YR4 |
| `incident-response` | CRITICAL | 84 | B | E5×4, PE3×3, RA2, YR1, YR4 |
| `independent-review` | CRITICAL | 91 | D | AST4×9, E2×5, RA2×2, LP3, PE3 |
| `inference-serving-sglang` | HIGH | 75 | B | RP1×3, E1×2, P6, SC10, SSRF2 |
| `infographics` | CRITICAL | 100 | B | PE3×11, LP1×2, AST4, E1, TT2 |
| `infrastructure-lambda-labs` | CRITICAL | 100 | B | PE3×5, PE2×4, E1×2, E5×2, SC2×2 |
| `interview-mapper` | CRITICAL | 100 | B | AR2×10, EA2×9, AE4×3, AST3×2, P7×2 |
| `inventory-demand-planning` | HIGH | 55 | C | AE4×4, AR2×2, EA2, EA3 |
| `ios-qa` | CRITICAL | 100 | B | RA2×3, LP1×2, MP2×2, E1, EA4 |
| `ios-redteam-pipeline` | HIGH | 57 | A | RA2×18, PE3×6, SC2×2, E1, P4 |
| `iptables` | HIGH | 53 | B | PE2×40, TM2×4, RA2 |
| `it-operations` | CRITICAL | 100 | B | E1×7, AE1×4, E5×4, RA2×4, EA2×3 |
| `ito-baskets` | HIGH | 62 | B | AE1×7, EA2, EA3, LP3 |
| `john-the-ripper` | CRITICAL | 82 | B | PE3×5, PE2×2, TM1, YR4 |
| `k6-load-testing` | HIGH | 70 | B | E1×12, PE3×6, PE2×5, TM2 |
| `kali-linux` | CRITICAL | 100 | A | PE2×16, RP1×4, TM2×3, YR4×2, TM1 |
| `kestra` | HIGH | 53 | B | PE4×2, E1, EA2, RP1 |
| `lab-hardware-cad` | HIGH | 69 | D | AE1×7, AST3×2, AE4, AST7 |
| `label-studio` | HIGH | 65 | B | PE3×8, E1×3, SC2 |
| `landing-report` | HIGH | 66 | B | TM1×4, EA5, TR2 |
| `last30days` | CRITICAL | 93 | C | PE3×16, E1×4, RA2×2, EA4, LP3 |
| `latex-posters` | CRITICAL | 100 | B | PE3×12, LP1×2, TT2×2, AST4, E1 |
| `launch-check` | CRITICAL | 100 | B | PE3×8, AST4×3, E2, LP3, P2 |
| `letsencrypt` | HIGH | 76 | B | PE2×21, PE3, PE4, RA2, TM2 |
| `liepin-jobs` | HIGH | 75 | B | AS1×2, AS2×2, EA2 |
| `lightweight-charts-react-components` | HIGH | 57 | B | AE1×3, AS3×3 |
| `linux-administration` | HIGH | 55 | B | PE3×4, RA2×3, PE2×2 |
| `linux-hardening` | HIGH | 64 | B | PE3×4, PE2×2, TM3, YR4 |
| `linux-privilege-escalation` | CRITICAL | 100 | A | PE2×24, PE3×8, YR1×3, TM2×2, YR4×2 |
| `linux-shell-scripting` | HIGH | 62 | B | PE2×4, RA2×4, PE3, TM1 |
| `literature-review` | CRITICAL | 100 | B | PE3×12, E1×10, AST4×3, LP1×2, TT2×2 |
| `llm-app-security` | HIGH | 56 | B | E1, MP3, P1, P7 |
| `llm-security` | CRITICAL | 100 | B | P7×4, AR3×3, P1×3, P2×3, YR4×3 |
| `loki-mode` | CRITICAL | 100 | B | EA2×19, SC1×19, RP1×16, RA1×12, TM1×11 |
| `lore` | CRITICAL | 100 | B | AST4×6, P1×3, AR3×2, RA1×2, AR2 |
| `lovable-cleanup` | HIGH | 60 | B | PE3×2, P2, YR4 |
| `luma-imagegen` | CRITICAL | 100 | B | PE3×4, E1, EA2, LP3, TT3 |
| `m365-agent-evaluator` | HIGH | 59 | D | RP1×61, P6×2, PE3 |
| `m5-onboard` | HIGH | 56 | B | PE2×9, EA2, TM1, TM2 |
| `mac-maintenance` | CRITICAL | 94 | B | RA2×28, AST4×14, EA3×2, PE3×2, AST5 |
| `mac-mini-llm-lab` | HIGH | 56 | B | PE2×18, RA2×13, RP1, SC2 |
| `mac-storage-cleaner` | HIGH | 64 | B | TM1×3, RA2×2, LP3, RP1 |
| `macos-spm-app-packaging` | CRITICAL | 100 | B | RA2×17, PE3×4, TM1×2, AE1, LP3 |
| `make-me-an-expert` | CRITICAL | 82 | B | AS3×4, AE1, AR2, AST4, LP3 |
| `make-pdf` | CRITICAL | 100 | C | PE2×4, LP1×2, PE3×2, TR2×2, AR2 |
| `manage-skills` | CRITICAL | 96 | B | AS3×11, AS1×5, RA2×3, TM1×2 |
| `markdown-mermaid-writing` | CRITICAL | 94 | B | RP1×4, PE3×3, AE1×2, P9×2, RA2 |
| `marketing-loops` | CRITICAL | 85 | B | EA2×3, EA4×3, AE1×2, AR2 |
| `marketing-plan` | HIGH | 72 | B | AE4×4, AR1, AS3, EA2, RA1 |
| `markitdown` | HIGH | 60 | B | E1, EA2, LP3, P1, YR4 |
| `mcp-builder` | CRITICAL | 97 | D | AE1×6, E1×2, SC1×2, SC4×2, EA1 |
| `mcp-integration` | HIGH | 67 | D | E1×13, EA1×2, PE3×2, P1, RP1 |
| `mcp-security-check` | CRITICAL | 92 | B | YR4×2, AS2, P1, TM1 |
| `mcp-security-evidence-audit` | CRITICAL | 100 | B | P1×2, PE3×2, RP1×2, YR4×2, AS2 |
| `mcp-server` | CRITICAL | 84 | B | AE1×6, PE3×3, RP1×2 |
| `mcp-server-security` | CRITICAL | 100 | B | AE1×7, PE3×2, SSRF1×2, TM1×2, E1 |
| `md-slides` | HIGH | 53 | C | P2×2, LP3, YR4 |
| `mdm-device-management` | HIGH | 69 | B | RA2×14, PE2×12, AE1×6 |
| `media-use` | CRITICAL | 100 | D | RP1×29, P9×13, E1×12, PE3×12, TM1×5 |
| `memory-engineering` | HIGH | 66 | B | AE1×2, E1×2, LP3, MP2 |
| `metasploit` | CRITICAL | 100 | A | YR4×3, PE3×2, YR1 |
| `metasploit-framework` | CRITICAL | 100 | A | YR4×2, P1, PE2, YR1 |
| `microsoft-foundry` | CRITICAL | 100 | D | E1×26, EA2×24, AE1×9, SC2×5, PE3×4 |
| `microsoft-foundry/finetuning` | CRITICAL | 100 | B | TT3×3, E1×2, TT2×2, AE1, AST1 |
| `minicut-film-studio` | CRITICAL | 83 | B | RA1×3, AS1, TM1 |
| `mise` | CRITICAL | 92 | B | PE2×7, TM2×4, RA1, TM3, YR1 |
| `ml-paper-writing` | CRITICAL | 100 | D | EA3×6, E1×5, AE1×2, TM2×2, EA2 |
| `mobile-design` | HIGH | 79 | B | PE3×10, LP3, MP2, MP3, RA2 |
| `modal` | HIGH | 56 | B | PE3×4, E1, EA1, EA4, RA2 |
| `modernize` | HIGH | 53 | B | TM1×3, EA5 |
| `monte-carlo-push-ingestion` | HIGH | 66 | D | AST7×29, E1×13, PE3×2, LP3, SC2 |
| `movekit` | HIGH | 65 | D | RP1×8, AE1×2, E1×2, EA2 |
| `movie-coupon` | HIGH | 68 | B | PE3×2, AE1, EA3, LP3 |
| `multimodal-stable-diffusion` | HIGH | 52 | B | TM1×2, P7, RA1, YR4 |
| `music-generation-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `n8n-agents` | HIGH | 61 | B | EA2×2, P6×2, AR1 |
| `n8n-error-handling` | HIGH | 55 | B | AE1×2, PE3 |
| `neon-functions` | HIGH | 68 | B | AE1×3, PE3, RP1 |
| `netdata` | CRITICAL | 94 | B | SC2×3, PE5×2, E1, PE4 |
| `network-101` | CRITICAL | 100 | A | PE2×32, TM2×4, TM1×2, YR4×2, RA2 |
| `new-relic` | CRITICAL | 100 | B | PE2×3, TM4×2, PE4, SC2, TM2 |
| `nhost` | HIGH | 61 | B | RP1×8, PE3×2, SC2 |
| `node` | HIGH | 56 | B | PE3×7, SC2 |
| `nomad` | HIGH | 75 | B | PE2×5, PE3×4, TM2×3 |
| `notebooklm` | CRITICAL | 100 | B | AST4×8, AS3×2, EA2×2, RA2×2, SC9×2 |
| `npm-package-exports-audit` | HIGH | 51 | B | AS3×6, AE1×2 |
| `observability-phoenix` | HIGH | 56 | B | E1×5, SSRF2×3, RP1×2, TM1 |
| `oceandive` | HIGH | 55 | C | TM1×2, AS1 |
| `office-hours` | CRITICAL | 86 | B | AE1×4, EA2×4, E1, EA5 |
| `okta-attack` | CRITICAL | 83 | A | E1×3, SC2×2, YR1, YR4 |
| `ollama-stack` | HIGH | 67 | B | PE2×4, SC2×2, E1, RA2, TM1 |
| `onboard` | HIGH | 77 | B | PE3×7, AE1×5 |
| `open-gstack-browser` | HIGH | 54 | B | TM1×2, EA5 |
| `open-webui` | HIGH | 75 | D | E1×8, RP1×4, PE3×2, PE5, TM3 |
| `openai-codex-cli` | CRITICAL | 100 | B | EA5×5, AS1×2, E2×2, EA2, RP1 |
| `openclaw-local-mac-mini` | CRITICAL | 85 | B | PE2×29, RA2×17, PE3×10, TM3×2, E1 |
| `outreachgenie-list-audit` | HIGH | 58 | B | AST4×3, E1, LP3, OH1 |
| `packer` | CRITICAL | 100 | B | PE2×11, PE3×4, TM2×4, TM1×3, RA2 |
| `paper-lookup` | CRITICAL | 100 | D | E1×43, SC2×7, LP1×3, PE3×2, AR2 |
| `paper-research` | HIGH | 77 | B | E1×5, AE1×2, LP3, PE3 |
| `paperclip` | CRITICAL | 100 | B | PE3×5, E1×2, EA2, SC2, TM1 |
| `paperless-ngx` | HIGH | 55 | B | E1×3, PE3×2, SC2 |
| `pentagi` | HIGH | 51 | A | PE3×2, TM1×2, E1 |
| `pentest-commands` | HIGH | 70 | A | YR4×2, YR1 |
| `pentest-tools` | CRITICAL | 100 | A | PE3×588, SSRF1×178, E1×145, YR4×59, SC2×36 |
| `pentest-tools/src-hunter` | CRITICAL | 100 | A | PE3×572, SSRF1×175, E1×138, YR4×41, SC2×36 |
| `performance-profiler` | HIGH | 65 | B | AE1×2, E1, EA4, LP3, RP1 |
| `perl-security` | HIGH | 76 | B | TM1×4, TM2, YR1 |
| `perplexity-search` | HIGH | 65 | B | PE3×23, RA2×2, LP3, YR1 |
| `pi-agent` | CRITICAL | 100 | B | AE1×7, RA2×3, EA2×2, RP1×2, TM1×2 |
| `plan-ceo-review` | CRITICAL | 86 | B | EA2×12, EA3×5, AE1×3, EA5 |
| `plan-design-review` | CRITICAL | 100 | B | EA2×6, AE1×2, AS1×2, E1, EA5 |
| `plan-devex-review` | CRITICAL | 84 | B | AE1×2, EA5, PE3, RP1 |
| `platform-engineering` | CRITICAL | 81 | D | AE1×8, PE3×2, E1, RP1 |
| `playwright-skill` | HIGH | 70 | D | RP1×13, AE1×6, EA3, LP3, SC1 |
| `plugin-settings` | HIGH | 51 | B | AS1×2, PE3 |
| `plugin-structure` | CRITICAL | 100 | B | AE1×4, AS3×2, PE3×2, RA1, RA2 |
| `podman` | HIGH | 54 | B | PE2×5, RA2×3, TM2×2 |
| `port` | HIGH | 66 | B | AE1×4, EA5 |
| `post-quantum-cryptography-check` | HIGH | 73 | B | E1, LP3, TT3 |
| `post-training-openrlhf` | HIGH | 65 | B | PE5×3, RP1×3, AE4, PE2 |
| `poster-design-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `postgresql-cli` | CRITICAL | 89 | D | P9×17, AE1×2, PE2×2, EA2, OH1 |
| `pptx` | HIGH | 61 | B | AST4×5, PE2×2, AE1, AST7, LP3 |
| `pr-review-expert` | HIGH | 64 | B | TM1×3, E1×2, PE3×2 |
| `primer-design` | HIGH | 53 | B | AST7×2, AE1, AE4, AST4, LP3 |
| `privilege-escalation-methods` | CRITICAL | 100 | A | PE2×18, TM2×3, PE3×2, YR4×2, YR1 |
| `product-design-harness` | HIGH | 60 | B | EA3×6, P6×2, EA2, LP3, MP1 |
| `product-photo-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `prompt-engineer-toolkit` | HIGH | 74 | B | AST4, LP3, TT5 |
| `prompt-engineering-outlines` | HIGH | 78 | B | AE1×2, MP3, P6 |
| `prompt-injection-defense` | CRITICAL | 100 | C | P6×3, P1×2, P7×2, YR4×2, P2 |
| `prospecting` | HIGH | 53 | B | EA2×5, AR2, AS2 |
| `protocolsio-integration` | CRITICAL | 99 | B | PE3×9, LP1×3, E1, TM1 |
| `pufferlib` | HIGH | 60 | B | MP3×2, EA2, OH1 |
| `pw` | HIGH | 67 | B | RP1×6, AE1×2, PE3 |
| `pysam` | HIGH | 56 | B | AE1, EA2, LP1 |
| `rag-qdrant` | CRITICAL | 98 | B | RP1×4, E1×2, AE1, EA2, OH1 |
| `rclone-cli` | CRITICAL | 100 | B | PE3×94, PE2×65, TM1×25, RA1×19, TM3×17 |
| `react-dev` | HIGH | 68 | D | AE1×12, E1, MP3 |
| `readme` | CRITICAL | 88 | C | PE3×3, PE2×2, TM1×2, EA2, RP1 |
| `readme-polish` | HIGH | 70 | B | AE1×3, LP3, YR4 |
| `redis-cli` | HIGH | 58 | B | PE2×2, AE1, PE3, RP1 |
| `remote-gpu-trainer` | CRITICAL | 100 | B | RA2×25, PE3×21, PE2×7, AE1×6, AR2×3 |
| `remotion-to-hyperframes` | HIGH | 57 | D | RP1×13, SC1×9, SC4×6, AE1, E1 |
| `remotion-video-creation` | HIGH | 68 | D | RP1×12, AE1×3, E1, EA4 |
| `render-deploy` | HIGH | 69 | B | EA2×8, AE1, AS2, RP1, SC2 |
| `research-dataset-discovery` | HIGH | 54 | B | AS3×13, E1×6, PE3×3 |
| `research-lookup` | CRITICAL | 100 | D | E1×9, TT3×2, AST4, LP3 |
| `retool` | HIGH | 55 | B | E1×3, PE3×2, PE2, RP1 |
| `reverse-engineer-marketing` | CRITICAL | 100 | D | AE1×13, EA2×8, E1×6, P6×2, LP3 |
| `reverse-engineering` | CRITICAL | 100 | A | RA1×20, YR1×7, AE1×5, PE3×5, YR4×5 |
| `review` | CRITICAL | 97 | B | RA2×4, EA5×2, TM2×2, AE1 |
| `rex-claude` | HIGH | 64 | B | AS1×2, AE1, RA2 |
| `rsync` | HIGH | 61 | B | PE2×4, PE3×4, TM1 |
| `runaway-stopper` | HIGH | 52 | B | EA5, LP1, OH3 |
| `safety-alignment-llamaguard` | CRITICAL | 89 | B | P5×3, E1 |
| `safety-alignment-nemo-guardrails` | CRITICAL | 97 | B | P1×2, P5, YR4 |
| `scanning-tools` | HIGH | 64 | A | PE2×15, RP1×2, YR4×2, TM1 |
| `scenepond-media` | HIGH | 51 | B | TM1×4, E1, EA2 |
| `scientific-schematics` | CRITICAL | 100 | B | PE3×13, AE4×2, LP1×2, TT2×2, AST4 |
| `scientific-slides` | CRITICAL | 100 | B | PE3×23, TT2×4, AST4×3, E1×2, LP1×2 |
| `second-deposit-igaming` | HIGH | 75 | D | AE4×6, RA2×2, TT2×2, AST7, E1 |
| `secrets-vault-manager` | HIGH | 66 | B | PE3×4, AE1, LP3 |
| `security-and-hardening` | HIGH | 76 | B | PE3×5, EA1, SSRF1, YR4 |
| `security-arsenal` | CRITICAL | 100 | A | PE3×18, SSRF1×9, E1×3, EA2, YR4 |
| `security-best-practices` | CRITICAL | 100 | D | E1×18, PE3×5, TM3×4, EA2×3, TM1×3 |
| `security-compliance` | CRITICAL | 100 | B | YR1×3, E1×2, EA2×2, YR4×2, LP3 |
| `security-compliance-compliance-check` | HIGH | 57 | B | AE1×2, YR4 |
| `security-pen-testing` | CRITICAL | 100 | A | SSRF1×12, YR4×2, AE1, EA2, LP3 |
| `sendblue/textme` | HIGH | 63 | B | RA2×3, MP3, PE2, PE3, RP1 |
| `senior-backend` | CRITICAL | 97 | D | E1×19, EA2×4, AE1×2, LP3, RP1 |
| `senior-data-engineer` | HIGH | 66 | B | AST6×3, E1×3, E5×2, AE1, LP3 |
| `senior-frontend` | CRITICAL | 100 | D | AE1×6, E1×6, PE3×2, LP3, OH1 |
| `senior-prompt-engineer` | HIGH | 69 | B | AE1, AE4, EA5, LP3 |
| `senior-qa` | HIGH | 70 | D | RP1×20, AE1×3, E1×2, LP3 |
| `service-mesh` | HIGH | 61 | B | SC2×2, TM1×2 |
| `session-reels` | CRITICAL | 100 | B | PE3×10, AE1×3, LP3, MP2 |
| `setup-browser-cookies` | CRITICAL | 84 | B | AS1×2, AS3×2, EA5, PE3 |
| `setup-gbrain` | CRITICAL | 100 | B | TM1×9, PE3×4, E1×2, EA2×2, TR2×2 |
| `shadcn` | CRITICAL | 100 | D | RP1×73, AE1×2, EA2×2, RA1×2, AS1 |
| `sharp-edges` | CRITICAL | 100 | C | P1×2, AR2, EA2, EA4, RA1 |
| `ship-gate` | CRITICAL | 100 | B | PE3×24, AE1×4, EA2×2, EA1, EA4 |
| `shopify-developer` | CRITICAL | 100 | B | AE1×10, PE3×9, RP1×6, SSRF3×5, OH3 |
| `shopify-development` | CRITICAL | 100 | B | PE3×40, SC1×3, AE1×2, SSRF3×2, AST4 |
| `shopify-firebase-app` | CRITICAL | 97 | B | PE3×8, RP1×3, AE1×2, P2 |
| `skill-audit` | HIGH | 80 | B | P1×2, PE3×2, YR4 |
| `skill-comply` | CRITICAL | 100 | D | AST4×20, PE3×7, EA4×5, E2×3, AST7×2 |
| `skill-creator` | HIGH | 65 | B | AS3×3, E3×3, LP3, RA1, RA2 |
| `skill-developer` | CRITICAL | 100 | B | RP1×16, TM3×8, AS1×6, P3, RA2 |
| `skill-installer` | CRITICAL | 88 | B | PE3×8, AST4, LP3, RA1, SC1 |
| `skill-retro` | CRITICAL | 90 | B | AE1×2, AS3, AST4, LP3, PE3 |
| `skill-scanner` | HIGH | 53 | B | E1, EA2, P3, PE3 |
| `skill-security-auditor` | CRITICAL | 100 | B | PE3×13, EA1×8, AE1×7, PE2×5, P1×3 |
| `skill-tester` | CRITICAL | 100 | B | AST4×4, RA2×2, TM1×2, LP3, PE3 |
| `skill-validator` | CRITICAL | 100 | B | PE3×10, SC2×3, AE1×2, LP3, P9 |
| `slideshow` | HIGH | 58 | B | RP1×4, AE1, P6 |
| `social-engineer-toolkit` | HIGH | 61 | A | PE2×7, YR4×2, TM2 |
| `sora` | CRITICAL | 100 | B | AE1×4, AST7×2, AS1, EA2, LP3 |
| `spec` | CRITICAL | 100 | B | AE1×2, PE3×2, RA2×2, TM3×2, EA5 |
| `spec-driven-workflow` | HIGH | 57 | B | PE3×6, EA2×2, LP3, TT2 |
| `speech` | CRITICAL | 100 | B | AST3×2, TT3×2, AS1, AST7, E1 |
| `sql-database-assistant` | HIGH | 52 | D | RP1×14, AE1, EA4, LP3 |
| `sse-reconnect-replay-testing` | HIGH | 51 | B | AS3×4, AE1×2 |
| `ssh` | HIGH | 79 | B | PE2×6, PE3×6, TM2×2 |
| `ssh-penetration-testing` | CRITICAL | 94 | A | PE3×9, E1, E3, PE2, YR1 |
| `stability-ai` | HIGH | 54 | C | PE3×5, E1×2, LP3, SC1, SC4 |
| `stageshow` | CRITICAL | 93 | D | SC1×8, EA3×2, AE1, LP3, MP2 |
| `startup-it-troubleshooting` | CRITICAL | 95 | B | PE2×32, TM2×14, E1×2, SC2, TM1 |
| `stock-analysis` | CRITICAL | 96 | B | AR2×10, AE4×6, EA2×6, AST7, LP3 |
| `story-lifecycle` | CRITICAL | 84 | B | AE1×2, LP3, P1, YR4 |
| `suno-lyrics-to-song` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `supabase-production` | CRITICAL | 97 | D | RP1×15, EA2×4, AS2×2, PE3, TM1 |
| `super-code` | CRITICAL | 89 | B | AE1×4, TM1×3, EA2 |
| `supply-chain-attack-recon` | CRITICAL | 100 | A | PE3×4, SC2×4, E1×2, RP1, YR1 |
| `supply-chain-attack-response` | HIGH | 51 | B | E1×2, PE3×2, RP1×2, E5 |
| `supply-chain-guard` | HIGH | 53 | B | PE3×21, RA2×6, LP3 |
| `survey-generator` | CRITICAL | 100 | C | EA2×2, E1, LP1, TT3 |
| `sybil-glm53-offload-setup` | CRITICAL | 100 | B | RP1×9, PE2×4, E1×3, AST3×2, PE5×2 |
| `sybil-inference-optimisation` | CRITICAL | 92 | B | RA2×5, AST4×4, TT2×3, TT4×2, LP3 |
| `systematic-debugging` | HIGH | 77 | B | PE3×2, AE1, E4, EA4 |
| `tailscale` | CRITICAL | 93 | B | PE2×23, PE3×6, TM2×5, E1×4, RA2 |
| `talking-avatar-video` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `task-archive` | CRITICAL | 100 | B | AE1×3, TM1×2, EA2, LP3, PE3 |
| `taste-application` | CRITICAL | 100 | D | AST4×25, AST3×9, SC4×6, SC1×5, E5×2 |
| `taste-distillation` | HIGH | 76 | D | AST4×7, SC1×4, SC4×3, AR2, AST3 |
| `tastegate` | HIGH | 58 | B | EA3×5, AE1×2, EA2, LP3 |
| `teams-app-developer` | CRITICAL | 100 | D | E1×161, PE3×33, TM3×24, RP1×18, EA2×17 |
| `tech-debt-tracker` | HIGH | 52 | B | E1×2, E3, LP3, MP3 |
| `telegraf` | HIGH | 51 | B | PE4×4, E1, PE2 |
| `telegram` | CRITICAL | 100 | B | E1×23, SC1×12, PE3×9, TT3×5, SC4×4 |
| `terraform-azure` | CRITICAL | 100 | B | PE2×5, PE3×4, TM2×4, EA2×2, SC2 |
| `the-judge` | HIGH | 63 | B | P9×3, TM3×3, AR2, AST4, LP3 |
| `tilda` | HIGH | 72 | B | E1×4, YR1, YR4 |
| `timesfm-forecasting` | HIGH | 73 | B | AST4×2, EA4, LP1, TM1 |
| `tlc-implement` | CRITICAL | 100 | D | AST4×10, AE1×5, EA2×5, RP1×3, AR2 |
| `tlc-plan` | CRITICAL | 86 | B | AST4×3, AE1, E2, EA2, LP3 |
| `tlc-spec-driven` | CRITICAL | 100 | D | AST4×14, RP1×8, AST3×6, EA2×5, AE1×3 |
| `tlc-spec-lean` | CRITICAL | 100 | B | AST4×5, AE1×3, E2, EA2, LP3 |
| `troubleshoot-observability` | CRITICAL | 100 | B | EA2×8, AR3, AST4, E2, LP3 |
| `trtc-ai-oral-coach` | HIGH | 59 | B | PE3×5, E1×4, RA2×4, EA2×2 |
| `trtc-ai-realtime-interpreter` | CRITICAL | 94 | B | PE3×16, TM1×6, E1×2, RA2×2, AE1 |
| `trtc-ai-service` | CRITICAL | 85 | B | PE3×12, RA2×8, E1×4, EA2×4, AE1 |
| `trtc-voice-ai-starter` | HIGH | 55 | B | PE3×15, EA2×2, RA2×2, TM3 |
| `turborepo-caching` | HIGH | 53 | B | RP1×4, PE3×2, TM2 |
| `turnstile-spin` | CRITICAL | 100 | D | E1×22, AE1×8, EA2×4, SC2×3, LP3 |
| `typescript-expert` | HIGH | 64 | D | RP1×14, TM1×2, AST4, LP3 |
| `ui-design` | HIGH | 63 | B | AE1×3, RP1×3, EA2 |
| `ui-design-system` | HIGH | 63 | B | AE1×4, YR4 |
| `ui-diff` | HIGH | 71 | D | SC1×10, RP1×5, PE3×4, AE4, EA2 |
| `ui-update` | HIGH | 51 | C | AS1, AS3, RA1 |
| `ui-ux-pro-max` | CRITICAL | 100 | D | E1×15, EA2×7, PE3×5, RP1×4, OH1×2 |
| `ui-widget-developer` | CRITICAL | 100 | B | PE3×10, RP1×7, AE1×5, OH1×2, RA2×2 |
| `ultrafast` | HIGH | 53 | B | AS1×2, RP1×2, OH3 |
| `understand-dashboard` | HIGH | 60 | B | PE3×4, E1, RA2, TM2 |
| `uspto-database` | CRITICAL | 100 | B | E1×8, TT3×3, LP3 |
| `varlock` | CRITICAL | 100 | B | PE3×12, AS3×2, E2×2, SC2×2, RA2 |
| `venue-templates` | HIGH | 52 | B | EA2×3, AST4, LP3, OH3, P7 |
| `vercel-optimize` | CRITICAL | 91 | D | AE1×12, EA2×3, LP3, P6 |
| `verify-observability-fix` | CRITICAL | 100 | B | EA2×6, AR3, AST4, E2, LP3 |
| `vibecode-production-qa-validator` | CRITICAL | 89 | D | RP1×9, SC2×2, TM2×2, PE3 |
| `videodb` | HIGH | 65 | B | LP1×2, PE3×2, RA2 |
| `viral-video-teardown-remake` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `voice-cloning-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `voiceover-narration-studio` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `vpn-setup` | HIGH | 56 | B | PE2, RA2, SC2, TM1 |
| `vulnerability-scanner` | CRITICAL | 100 | A | PE3×3, AR3×2, TM3×2, AST4, EA4 |
| `web-scraper` | CRITICAL | 89 | B | AE1×2, AR1, EA2, PE1, SC2 |
| `web2-recon` | HIGH | 55 | B | RA2×3, E1×2, PE3, YR1 |
| `wechat-cover-maker` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `wellally-tech` | HIGH | 60 | B | PE3×3, E1, P3 |
| `whatsapp-cloud-api` | CRITICAL | 100 | B | PE3×17, SC1×11, AE1×8, SC4×6, E1×4 |
| `windmill` | HIGH | 55 | B | PE3×3, RP1×3, E1×2, EA1 |
| `wordpress-penetration-testing` | CRITICAL | 100 | A | E1×2, YR2×2, YR4×2, P1, YR1 |
| `workflow-builder` | CRITICAL | 88 | B | AE1×3, EA2, LP3, TM1 |
| `wp-acf-to-blocks` | HIGH | 70 | B | AE1×3, P2×2 |
| `writing-rules` | HIGH | 59 | B | TM1×3, PE3×2 |
| `writing-skills` | HIGH | 60 | B | RA1×8, AS3×3, RA2×2 |
| `xray` | HIGH | 52 | B | PE2×12, RA2×2, TM2×2 |
| `zhongcao-cover-maker` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |
| `zhongcao-note-copywriter` | HIGH | 77 | B | PE3×4, RA1×3, E1×2 |

---

## What to do with this

1. **Do not purge bucket A.** Those skills are supposed to be dangerous. Prefer authorized-use warnings (`SQP-2`) and keep them out of unattended agent loops.
2. **Bucket B is "powerful, not sneaky".** Tighten sudo, pin dependencies, and drop overlays (`AR1`, `AS3`, `P3`) that the job does not need.
3. **Bucket C is the real SDI-2 queue.** Read those files one at a time before touching anything.
4. **Bucket D is why `--no-llm` over-fires.** A future SkillSpector run *with* the meta-analyzer would likely drop most of these.
5. **The previously timed-out skills are included.** The 9 folders that hit 600s were re-scanned with `--timeout 3600`; no failed scans remain.

Limitation: this pass used catalog descriptions + static rule mixes, at skill granularity; it did not open 552 `SKILL.md` files. Bucket assignment is a deterministic keyword pass, not individual LLM judgment. Confirm before editing any skill.
