# From-Scratch Training Experiment Protocol

## Purpose

Establish a reproducible pipeline and compare original architecture hypotheses without selecting an architecture prematurely.

## Required record per run

- Experiment ID and hypothesis
- Git commit SHA
- Architecture implementation/version
- Random initialisation method and seed
- Parameter count
- Dataset card ID, corpus SHA-256 and split hashes
- Token/byte representation and vocabulary size
- Optimiser, learning rate, schedule, batch size and context length
- Training steps and total examples/bytes/tokens processed
- Hardware, software, precision and runtime versions
- Training and held-out loss at fixed intervals
- Checkpoint hash and resume test
- Peak RAM/VRAM, wall-clock time, throughput and energy if measurable
- Known failure cases and interpretation

## Fair comparison

- Change one primary architectural factor per ablation.
- Match parameter count and training compute where feasible; report unavoidable differences.
- Use identical train/validation/test splits.
- Keep test data untouched until final evaluation.
- Repeat seeds where compute permits and report variability.
- Compare both quality and resource consumption; never rank by loss alone.
- Preserve failed runs and negative results.

## Initial P0 gate

The first training proof passes only if:
1. Model weights are initialised randomly by our own test fixture.
2. Training loss and held-out loss are both recorded.
3. Held-out loss improves on the deterministic synthetic test.
4. Checkpoint saves atomically and reloads into a fresh model instance.
5. The corpus hash and configuration are recorded.
6. Tests run offline and require no external dataset.
7. The result is labelled an engineering proof, not an assistant capability milestone.

## Later architecture experiments

Once the engine is stable, implement alternative sequence-processing blocks as separate experiments. Do not merge them into a chosen architecture until matched-budget tests demonstrate a real advantage.
