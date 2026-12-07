# Benchmark Protocol

**Status:** Protocol v0.1 — establish before model selection.

## 1. Fair comparison rules
- Fix dataset, split, prompt template, decoding settings, hardware, OS, runtime, and measurement method before comparing systems.
- Include at least one credible baseline and report its exact version/configuration.
- Do not compare quantized and full-precision systems using different prompts or different evaluation sets.
- Separate model-only results from end-to-end app results.
- Repeat latency/energy measurements and report median plus spread; report cold and warm runs separately.
- Publish failures, unsupported operators, crashes, and quality regressions. Never hide negative results.
- Keep test data separate from training, tuning, and prompt-development data.
- Do not use synthetic benchmark success as proof of real-world capability.

## 2. Hardware profiles
For every device, record exact model, SoC, CPU cores/clocks if known, GPU/NPU, RAM, free RAM at test start, storage free, Android version, thermal state, battery state, and background workload. T0 must include a genuine older 4 GB / 64 GB Android device when available. Emulation is useful for correctness but cannot validate physical performance.

## 3. Universal metrics
| Dimension | Required metrics |
|---|---|
| Quality | Task-specific score, exact-match/F1/accuracy as appropriate, human quality rating where needed, calibration and uncertainty |
| Latency | Cold start, warm start, time to first useful output, p50/p90 end-to-end latency, throughput |
| Memory | Peak PSS/RSS, native heap, graphics/accelerator memory where available, cache growth |
| Storage | APK, runtime libraries, each model, indexes, caches, update/delta size |
| Energy/thermal | Battery delta or external power measurement, joules/task if measurable, temperature and throttling |
| Reliability | Completion rate, crash/hang/timeout rate, cancellation and recovery |
| Privacy/security | Network traffic inspection, permission audit, local data inventory, integrity and prompt-injection tests |
| Offline | Cold-start and full task success with network disabled |

## 4. Capability-specific suites

### Language and reasoning
- Instruction following, semantic understanding, multi-step reasoning, arithmetic/logic, summarisation, multilingual comprehension/generation, factuality, calibration, long-context retrieval.
- Include adversarial wording, ambiguous instructions, conflicting context, and refusal/uncertainty calibration.
- Report both answer quality and tokens/second, time-to-first-token, peak memory and energy.

### Image understanding
- Object/scene recognition, OCR, visual question answering, spatial relationships, fine-grained details, image safety classification, educational/medical false-positive analysis.
- Evaluate different image sizes and image-token budgets.
- Report resolution, preprocessing, latency, peak memory, and quality.

### Audio and speech
- ASR word error rate and character error rate across languages, accents, noise and speech rates.
- TTS intelligibility/naturalness, pronunciation, speaker consistency, streaming latency, real-time factor.
- Audio event understanding and multilingual switching.

### Video and live interaction
- Temporal event understanding, ordering, action recognition, change detection, summarisation and question answering.
- Measure frame sampling/processing rate, end-to-end delay, dropped frames, memory and thermal behaviour.
- For live conversation, measure turn latency, interruption handling, streaming stability and synchronization.

### Image generation/editing
- Prompt adherence, visual quality, composition, text rendering where relevant, edit fidelity, preservation of unedited regions, reproducibility and safety.
- Record resolution, steps, sampler, quantization, model/runtime size, peak memory, energy and wall-clock time.
- Compare against a fixed reference set and human blind evaluation. Do not claim “high quality” from cherry-picked examples.

### Android agent
- Task success across apps/settings, exact action correctness, step count, recovery after UI changes, cancellation, permission compliance, and task completion time.
- Include prompt injection and malicious UI/web content tests.
- Require confirmation for irreversible, financial, privacy-sensitive, security-sensitive, or externally visible actions.
- Never bypass Android platform permission/security boundaries.

### Memory and learning
- Retrieval precision/recall, source attribution, update freshness, deduplication, correction propagation, memory footprint and deletion correctness.
- Continual-learning retention on old tasks, acquisition on new tasks, forgetting, bias/safety regression, rollback and provenance.
- Separate user memory from public knowledge and model weights.

## 5. Acceptance gates
A milestone is accepted only when:
1. The capability works end-to-end in the intended mode.
2. Its quality reaches a predeclared threshold on held-out tests.
3. It fits the resource budget for its target tier or documents a tested graceful fallback.
4. Offline/privacy requirements are met.
5. Regression tests pass.
6. The benchmark report and reproducibility instructions are committed.
7. Known limitations are stated honestly.

Thresholds must be set per task after baseline runs. Do not invent arbitrary scores before understanding the benchmark and baseline.

## 6. Evidence labels
- **Implemented:** code exists.
- **Build-verified:** build succeeds.
- **Unit-tested:** tests for isolated logic pass.
- **Integration-tested:** components work together in a controlled environment.
- **Device-tested:** tested on named physical device and OS.
- **Benchmarked:** full metrics recorded against baseline.
- **Accepted:** all milestone gates pass.

Never use these labels interchangeably.


## 7. Responsiveness and low-overhead requirements

Speed and negligible practical resource impact are first-class acceptance dimensions. For each device/workload, add:
- Time to first useful output/token and time to first audio/image preview where applicable.
- Inter-token latency, tokens/second and end-to-end completion time.
- Incremental idle RAM, background CPU activity and battery drain.
- UI frame stability/jank while inference runs.
- Model cold-load, warm-load, unload/reclaim and cache behaviour.
- Sustained throughput, temperature rise, throttle onset and energy per task.
- Quality at the same task difficulty; no speed result counts if quality falls below the declared floor.

Run short-chat and repeated-session workloads in addition to isolated model calls. Report median/p90, cold/warm and sustained results. A fast first request followed by thermal slowdown is not acceptable.

Numeric targets are set after measuring each physical device's baseline and available headroom. "Negligible" is an aspiration; nonzero compute, memory, energy and heat are unavoidable. The goal is low enough incremental cost that normal phone use remains responsive and unaffected.


## 7. Responsiveness and negligible-resource evaluation (mandatory)

The project target is not simply "runs locally". The target is a responsive user experience with very low incremental resource cost. Measure this from the user's action through the first useful result and full completion.

### Interaction latency
- Input-to-first-visible-feedback.
- Input-to-first-useful-token/result (TTFT / first useful output).
- Streaming rate and pause/stall distribution.
- End-to-end completion time.
- Cold-start vs warm-start latency.
- Model load, tokenizer, preprocessing, queueing, inference, postprocessing and rendering times separately.
- Capability-switch latency, including model unload/load and cache reuse.
- p50/p90/p95 across repeated trials, not best-case examples.

### Resource footprint
- Incremental idle RAM/PSS when the assistant is resident but inactive.
- Peak PSS/RSS and native/graphics/accelerator memory per task.
- Memory use under representative phone workloads with ordinary apps active.
- Model/runtime/APK/storage footprint; cache and update sizes.
- CPU/GPU/NPU utilisation, memory bandwidth and time spent waiting on I/O.
- Energy per accepted result, battery delta, temperature rise and sustained throttling.
- UI frame drops, input latency, app stalls and impact on foreground use.

### Multi-task and transition workloads
- Text chat followed by image understanding, then voice, then file analysis.
- Repeated short prompts with a mixture of warm/cold requests.
- Idle-to-active wake-up and active-to-idle memory reclamation.
- Cancellation during inference and memory recovery afterward.
- Concurrent foreground phone activity.
- Low-memory pressure and thermal throttling scenarios.

### Speed-quality-resource acceptance
For every capability define a quality floor and a responsiveness/resource budget for each target tier. The system must meet all three:
1. Quality/reliability above the predeclared floor.
2. First useful output and end-to-end latency within the tier budget.
3. Incremental memory, storage, energy and thermal impact within the tier budget, without materially degrading normal phone responsiveness.

"Negligible resources" is the design aspiration; it must be translated into explicit measured budgets per device rather than asserted without evidence. Establish baseline budgets on physical target devices and progressively tighten them. Never omit model loading, preprocessing, decoder, runtime or cache costs.

### Report format additions
Every benchmark result must include time-to-first-useful-output, end-to-end latency, cold-start latency, warm-start latency, idle incremental RAM, peak RAM, installed artifact bytes, energy per successful task when measurable, temperature delta when measurable, and foreground jank/stall observations. Use null with an explanation where a measurement is unavailable; never fabricate.
