# Module Upgrade Acceptance Tests

A new implementation must pass these tests before replacing a known-good component.

## A. Compatibility
- [ ] Manifest validates against the versioned schema.
- [ ] Contract API version is supported.
- [ ] Model/tokenizer hashes and provenance are recorded.
- [ ] Licence permits the intended research, distribution and product use.
- [ ] Required operators and Android ABIs exist on the target device.
- [ ] Existing persisted memory remains readable or a tested migration exists.

## B. Behaviour preservation
- [ ] Golden task suite has no unacceptable regression.
- [ ] Streaming output, cancellation and error statuses remain correct.
- [ ] Existing modalities and tool calls remain available.
- [ ] Missing optional modules do not break unrelated capabilities.
- [ ] Uncertain/unsupported requests are not falsely reported as successful.

## C. Privacy and safety
- [ ] Offline tests produce no network requests.
- [ ] No prompt, file, image, audio, screen or memory data is transmitted.
- [ ] Module cannot broaden Android permissions by itself.
- [ ] Android actions still pass through the permission/confirmation broker.
- [ ] Memory read/write/delete scopes and user consent are preserved.
- [ ] Policy/provenance decisions remain auditable.

## D. Resource limits
- [ ] Installed bytes remain within the fixed tier ceiling.
- [ ] Idle incremental RAM remains within ceiling.
- [ ] Peak RAM remains within ceiling under concurrent foreground app load.
- [ ] Cold and warm start, TTFT and end-to-end latency meet limits.
- [ ] Sustained energy and thermal rise meet limits.
- [ ] Foreground UI jank/stall does not exceed limits.
- [ ] No larger model or extra experts are loaded automatically on stronger devices.

## E. Recovery
- [ ] Out-of-memory and process-death recovery tested.
- [ ] Corrupt/incomplete module install rejected.
- [ ] Candidate can be disabled without losing user data.
- [ ] One-step rollback restores previous module and compatible state.
- [ ] No cloud fallback occurs during local module failure.

## Release decision

**PASS only when every mandatory test passes on every device tier claimed as supported.** If a tier cannot be tested, label it unverified rather than claiming compatibility.
