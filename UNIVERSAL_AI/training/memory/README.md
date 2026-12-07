# SAAF bounded long-term memory prototype

This is a separate, bounded vector store. It is not yet wired into the language
model's training loop and is not evidence of continual weight learning.

- Stores numerical keys/values only; it never accepts raw text or prompts.
- Merges sufficiently similar observations using a running average.
- Inserts new representations into free slots.
- When full, replaces the lowest-confidence/oldest decayed slot.
- Supports confidence decay, explicit clearing and state_dict persistence.
- Capacity is fixed and reported; no background collection or cloud sync.

Before production integration, the project must define user consent, encryption
at rest, export/delete controls, recovery behavior and tests for poisoning,
privacy leakage, false merges, and interference. The current prototype is
experimental and must not be populated with personal user data.
