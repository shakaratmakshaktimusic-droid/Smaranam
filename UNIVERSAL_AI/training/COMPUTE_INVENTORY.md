# Training Compute Inventory

**Status:** user-confirmed inventory recorded. The user has ChatGPT and connected tools/plugins, GitHub repository access, and a Vivo T4x phone previously described as 8 GB RAM / 128 GB storage. The user has no separate computer or GPU available. GitHub-hosted CPU runners are the only currently identified remote execution option; exact repo visibility and remaining Actions allowance still need verification.

Before a run larger than the CPU smoke test, record:

| Item | Value | Evidence |
|---|---|---|
| Machine type and model | TBD | User-confirmed or system report |
| Operating system | TBD | System report |
| CPU model / cores | TBD | System report |
| Total RAM and available RAM | TBD | System report |
| GPU / accelerator model | TBD | System report |
| Dedicated GPU memory | TBD | System report |
| Driver and compute runtime | TBD | System report |
| Free disk space | TBD | System report |
| Internet/data transfer constraints | TBD | User-confirmed |
| Maximum affordable compute spend | TBD | User-confirmed; zero is valid |
| Permitted cloud services | TBD | User-confirmed |
| Training-data storage location | TBD | Explicitly approved |
| Artifact/checkpoint backup location | TBD | Explicitly approved |

## Rules

- Do not infer that the Android phone is the training machine.
- Do not assume access to a GPU, Colab, cloud credits or paid services.
- Do not upload private data or checkpoints to a cloud provider without explicit approval.
- Do not start a large run before estimating storage, duration, memory and cost.
- The CPU smoke test is a pipeline check only; it does not require the user's computer.
- If no accelerator is available, continue architecture research and tiny CPU proofs without pretending they scale to a useful foundation model.
- Any cloud training must be opt-in, cost-bounded, data-minimised and documented.
