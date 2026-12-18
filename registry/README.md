# Registry

The registry contains machine-readable records for distributable or installable agent capabilities.

- [Catalog entries](entries.json) — upstream projects, capability mappings, compatibility, evidence, install metadata, and security notes.
- [Capability vocabulary](capabilities.json) — controlled problem-oriented capability IDs used to connect user tasks to catalog records.
- [Entry schema](schema.json) and [capability schema](capabilities.schema.json) — structural contracts.

## Discovery model

Each entry has one or more capability IDs describing what it helps an agent accomplish. These are distinct from type (what kind of component it is) and category (where it belongs in the taxonomy). Search should start from the user's task and required outcomes, map them to capabilities, then filter candidates by actual host compatibility, evidence, security, cost, and overlap.

Capability labels are retrieval hints, not endorsements or proof that an item meets a requirement. Optional security.data_flows metadata records known data movement; a missing field means not assessed, not that no data leaves the environment. Verify every serious candidate against its current upstream source.
