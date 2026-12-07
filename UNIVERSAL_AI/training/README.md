# From-scratch training engine — engineering proof

This is an architecture-agnostic training engine. It does not download, select, or load a pretrained model. It accepts a project-defined torch.nn.Module; the model constructor is responsible for random initialisation, and training updates that model's own weights using byte-level next-token prediction.

## Important status

- The test-only PipelineFixtureModel exists solely to prove that training, validation, checkpoint saving and reloading work.
- It is not a selected model, architecture candidate, product brain or proposed final design.
- The first test corpus is synthetic and original. It proves the pipeline only; it cannot establish language capability.
- PyTorch is used as a tensor, automatic-differentiation and optimisation library. It is not a pretrained AI model and no pretrained weights are used.
- No GPU, cloud training service or external dataset is assumed.

## Run tests

    python -m pip install -r UNIVERSAL_AI/training/requirements.txt
    python -m unittest discover -s UNIVERSAL_AI/training/tests -v

## Training interface

train_model(model, splits, config, checkpoint_path) accepts any project-owned network with this contract:
- input: integer byte IDs shaped [batch, context_length], values 0–255;
- output: next-byte logits shaped [batch, 256];
- training: random-initialised model, cross-entropy objective, AdamW and gradient clipping;
- evaluation: held-out bytes are not used for gradient updates;
- checkpoint: atomic save with model and optimizer states, config and corpus SHA-256.

This initial interface is intentionally small and can later be extended to sequence-wide losses and alternate token representations without selecting an architecture now.

## Safety and data provenance

The engine downloads no data and makes no network requests. Before a real corpus is used, create a dataset card with source URLs, licences, attribution requirements, collection date, filtering, deduplication and a train/validation split policy. Do not put personal or private data into training without explicit permission and a documented retention policy. Training artifacts and corpora should not be committed to Git; use suitable artifact storage with access controls.
