# Universal On-Device Intelligence — Project Dashboard

**Current phase:** P0 — Research foundation and technical specification  
**Current status:** In progress  
**Last updated:** 2026-12-07  
**Development branch:** `research/universal-on-device-intelligence`

## North-star
A genuinely capable, unified, privacy-preserving, offline-capable on-device intelligence system that can perceive, reason, remember, learn safely, generate, and act across Android—designed around resource-constrained hardware and governed by Gaudiya Vaishnava principles.

**This is not a chatbot-only deliverable.** Read [PROJECT_MASTER.md](PROJECT_MASTER.md) before making changes.

## Non-negotiable constraints
- Offline-first; private user content remains on device.
- T0 legacy Android target around 4 GB RAM / 64 GB storage.
- Full multimodal scope: text, image, audio, video, live interaction, image generation/editing.
- Android-wide agentic operation within explicit platform permissions and safety boundaries.
- Governed memory and continual learning; no untrusted automatic weight/policy changes.
- Gaudiya Vaishnava alignment with verifiable source provenance.
- Measure quality, RAM, storage, latency, energy, thermal behaviour, privacy and reliability.
- Do not repeat Smaranam Enhanced: no chatbot façade, bloat, false claims or unverified features.
- Keep existing Smaranam app/main branch intact until a reviewed integration is justified.

## Completed
- [x] Recovered and consolidated the long-term project vision and constraints.
- [x] Verified GitHub access to the Smaranam repository.
- [x] Confirmed the repository has active application history; did not treat it as empty.
- [x] Created isolated branch `research/universal-on-device-intelligence`.
- [x] Established master vision, research plan, benchmark protocol, and this dashboard.

## In progress — P0
- [ ] Expand prior-art survey across efficient language, multimodal, audio/video, generation, agentic Android and continual learning.
- [ ] Build candidate architecture/runtime comparison matrix.
- [ ] Establish device-tier resource budgets using measured baselines.
- [ ] Define datasets, licensing and held-out evaluation suites.
- [ ] Produce architecture hypotheses and decision record with explicit evidence/trade-offs.
- [ ] Create reproducible benchmark harness plan and CI structure.

## Decisions
- Existing Smaranam application code is protected; universal-AI work lives in a dedicated branch and `UNIVERSAL_AI/` directory.
- No cloud inference integration by default. Gemini/Firebase AI is not to be integrated without explicit approval and verified configuration.
- No architecture/model/runtime is selected yet. Candidate technologies must be compared experimentally.
- Model-weight learning is not the default mechanism for day-to-day knowledge updates; retrieval and structured memory are evaluated separately.

## Risks / open research questions
- A complete high-quality multimodal system plus image generation on 4 GB RAM may exceed feasible compute, memory and energy budgets. Quantify per capability and define tiered graceful degradation without deleting the goal.
- Android-wide automation is constrained by platform security, permissions, app sandboxing and protected UI surfaces.
- Training a competitive foundation model from scratch is not assumed feasible with current resources. Investigate open-weight foundations, distillation, adapters, modular co-design and novel system-level methods.
- World-first novelty is unproven; prior art and patent review required before any such claim.

## Lessons / guardrails
- Never call a chatbot a universal assistant.
- Never claim a feature is complete without evidence.
- Never add models/dependencies without resource accounting.
- Never silently upload prompts, screen contents, images, audio, memory or other personal data.
- Never replace existing app functionality with a mock or incomplete rewrite.
- Fix security, privacy, data-loss and build blockers immediately; group ordinary bug fixing into structured stabilization without abandoning continuous testing.

## Latest session handoff
**Next task:** Continue P0 research. Extract and compare the strongest evidence from the 2026 on-device LLM survey, efficient multimodal survey, continual-learning survey, edge-LLM survey, and current Android runtime documentation. Build a cited comparison matrix and list unresolved gaps. Then establish candidate hardware budgets and first benchmark baselines.

## Session log
### 2026-12-07 — Foundation established
- Created this persistent project documentation on an isolated branch.
- Repository history showed the latest main commit was an Android CI workflow commit on 2026-12-06; repository is not empty. Main branch left untouched.
- Preliminary research located current surveys on on-device LLM optimization, efficient MLLMs, continual learning, and official LiteRT documentation.
- No model architecture or runtime selected; no capability claimed implemented.
