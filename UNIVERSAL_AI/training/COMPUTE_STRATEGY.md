# Training Compute Strategy — No Personal Computer Assumed

**User-confirmed available resources:** ChatGPT and its connected tools/plugins, GitHub repository/Actions access, and the user's Vivo T4x smartphone (previously described as 8 GB RAM / 128 GB storage). No laptop, desktop, dedicated GPU, paid cloud account or separate training budget has been provided. Do not ask the user again as if these facts were unknown.

## What each resource can and cannot do

### ChatGPT and its tools
Use for research, architecture reasoning, code generation/review, dataset-policy analysis, experiment design and interpreting logs. ChatGPT conversation compute is not a persistent, user-controlled training cluster. Do not claim that a model is training in the background between turns.

### GitHub repository
Use for source code, specifications, experiment configurations, small metadata files and versioned records. Do not store large corpora, private data or large model checkpoints in normal Git history.

### GitHub Actions hosted CPU runners
The existing CI workflow already demonstrates that the repository can execute Python and install CPU PyTorch on a hosted runner. Use this as the currently available remote CPU execution route for:
- automated tests and reproducibility checks;
- tiny from-scratch model proofs;
- small architecture ablations and short bounded CPU experiments;
- preprocessing small public/licensed datasets;
- packaging and exporting small checkpoints as short-lived artifacts where appropriate.

Official GitHub documentation currently lists standard public-repository Linux runners as 4 CPU / 16 GB RAM / 14 GB SSD and says standard runners are free and unlimited for public repositories. Private repositories use account-included compute and then per-minute charges. **Repository visibility and the user's remaining allowance must be checked before scaling or scheduling longer jobs.** A GitHub-hosted standard runner is CPU compute, not a dedicated GPU. Each job runs in a fresh VM, so checkpoints must be explicitly persisted as workflow artifacts or approved storage.

Sources:
- https://docs.github.com/en/actions/reference/runners/github-hosted-runners
- https://docs.github.com/en/actions/reference/workflows-and-actions/workflow-syntax

### Vivo T4x phone
Use it as:
- the eventual target device for inference, memory, thermal, battery and responsiveness tests;
- a possible local tiny-model sandbox only after checking available storage, Android environment and actual CPU/NPU support;
- a way to inspect results and operate GitHub/ChatGPT from the phone.

Do not assume that 8 GB total RAM is all available to a training process. Do not plan meaningful foundation-model training on the phone. Do not install a large training stack or consume battery/storage for speculative experiments.

## Practical training ladder with current resources

1. **CI validation:** hosted CPU runner runs all tests on every relevant change.
2. **P0 tiny learner:** a deliberately tiny random-initialised model trains on synthetic/original toy data; saves a checkpoint and proves held-out loss reduction.
3. **P1 architecture ablations:** tiny models compare attention/recurrent/other hypotheses with strict time and RAM limits on CPU runners.
4. **P2 small public-data experiment:** only after a dataset card and licence/privacy review; bounded by available runner time and storage.
5. **Scaling decision:** before larger experiments, inspect repository visibility, Actions usage allowance, runner specifications and any available accelerator options. If only CPU compute is available, keep model sizes and runs small and honest.
6. **Android validation:** transfer only small approved checkpoints to the Vivo T4x and measure inference/resource behaviour. This is not a substitute for training compute.

## Hard limits and honesty

- Do not imply that GitHub Actions CPU runners can train a competitive general-purpose foundation model.
- Do not assume free GPU compute exists. No GPU runner is currently confirmed.
- Do not enable paid services, purchase compute, create external accounts or upload private data without explicit user approval.
- Do not start long or expensive workflows automatically. Keep each run bounded and reproducible.
- Use the existing GitHub Actions runner for the next practical milestone: pass the training tests, then run the tiny from-scratch learning proof and retain only the small experiment report/checkpoint artifact.
- If a workflow is triggered by a repository push, report the actual run status. A separate legacy Android release workflow may fail; that is not evidence that the Universal AI CPU experiment failed.
