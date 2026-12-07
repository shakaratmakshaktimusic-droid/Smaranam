# Universal AI Stable Contracts — Version 1

**Purpose:** allow the model, runtime, modality processors and memory implementations to improve independently without breaking the rest of the system.

**Core rule:** upgrade internals; preserve external behaviour. A device tier never automatically increases the system's model size or resource budget.

## 1. What must remain stable

The following contracts are owned by the system, not by any individual model vendor:

1. **Request protocol:** request ID, task type, typed input references, deadline, cancellation token, privacy scope, permission scope and provenance.
2. **Result protocol:** typed result, streaming chunks, completion/error/uncertain status, confidence where meaningful, provenance and resource usage.
3. **Model execution:** load/unload, warm-up, inference, streaming, cancellation, cache lifecycle and resource estimate.
4. **Tokenizer:** explicit tokenizer identity/version, token IDs, special tokens and encode/decode behaviour. Tokenizer changes require an explicit compatibility/migration declaration.
5. **Modality input/output:** typed observations and generated artifacts with source, timestamps, dimensions/sample rate, confidence and bounded payload references.
6. **Memory:** scoped store/read/search/update/delete, consent, expiry, provenance and schema version.
7. **Runtime:** supported operators, backend selection, execution, measurement, cancellation and unload.
8. **Android actions:** declared action, permission requirements, preconditions, user confirmation policy, execution result and rollback/compensation.
9. **Policy/provenance:** versioned safety decisions, source classifications, citations and audit records.

## 2. Resource budget is a hard contract

Every module must declare:
- maximum installed bytes;
- maximum additional idle RAM;
- maximum peak RAM for each supported workload class;
- cold/warm load latency;
- target TTFT and end-to-end latency;
- energy and thermal envelope;
- required CPU/GPU/NPU operators;
- whether it keeps weights resident after task completion.

Values are ceilings, not targets. Unknown values are marked unknown and block release for the relevant device tier. No silent fallback to a larger model.

## 3. Module replacement, not system replacement

A new quantizer, attention implementation, tokenizer adapter, encoder, decoder, memory backend or runtime is introduced behind its existing contract. The old implementation remains available until the candidate passes tests.

Do not allow:
- a model checkpoint to redefine the system's task protocol;
- a runtime update to change memory semantics;
- an encoder to bypass privacy/permission controls;
- a model to perform Android actions directly without the action broker;
- an optional modality module to become a dependency for text-only operation;
- automatic downloads, model expansion or cloud fallback.

## 4. Upgrade sequence

1. Freeze current module version and hashes.
2. Install candidate in an isolated slot; never overwrite the active module first.
3. Validate manifest, licence, hashes, ABI and contract version.
4. Run API/contract tests and golden input/output tests.
5. Run privacy, permission, cancellation, malformed-input and failure-injection tests.
6. Run identical quality and resource workloads on each supported hardware tier.
7. Promote only if quality floors pass and all resource ceilings hold.
8. Migrate persistent state only through a tested versioned adapter.
9. Keep one-step rollback to the prior module and its data adapter.

## 5. Versioning policy

- Major: incompatible contract change; requires explicit migration and dual-version period.
- Minor: backwards-compatible optional capability.
- Patch: bug fix with unchanged contract.
- Every persisted record includes schema version.
- Every model module records model hash, tokenizer hash, licence, training-data provenance summary and conversion-tool versions.

## 6. Failure isolation

If a module is missing, invalid, out of memory, unsupported by the device or too slow:
- unload it safely;
- preserve the rest of the assistant;
- return an honest capability-unavailable/uncertain result;
- use only a pre-approved lower-cost implementation if one passes the same quality floor;
- never silently send private data to a cloud service.

## 7. Definition of done

An upgrade is complete only when the new module passes all contract, regression, privacy, licence, resource and rollback tests. A successful compile is not sufficient.
