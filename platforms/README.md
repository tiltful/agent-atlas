# Platform capabilities

This directory records what agent platforms provide natively or through documented integration surfaces. It is intentionally separate from the third-party component catalog.

- `capabilities.json` is the source of truth.
- Platform IDs are stable compatibility keys; use the optional `aliases` array when a product is renamed or has common alternate names.
- `schema.json` defines its format.
- `docs/agent-capability-matrix.md` is the human-readable snapshot.

Each capability is assessed independently. Project instructions and persistent memory are separate dimensions: a context file is not automatic memory, and memory is not a substitute for project rules. Unknown means evidence is insufficient, not that the feature is absent.

## Surface and version scope

- `product_surfaces` lists the known surfaces of the host product (CLI, IDE, desktop, cloud, SDK, etc.). It does not imply feature parity.
- A capability's optional `surfaces` array narrows the claim to the exact surfaces supported by feature-specific evidence. Every value must match a declared product surface.
- If a capability has no `surfaces` array, surface applicability is unspecified. Do not infer that it works on every product surface.
- `scope` is a short human-readable qualifier. Use it to explain whether the evidence is product-level or surface-specific.
- `minimum_version: null` means Atlas has not established a documented minimum version; it does not mean every version is supported.
- Record preview/beta status, plan/edition restrictions, and feature-specific limits in `details`.

Evidence links should point to official, feature-specific documentation whenever possible. A product overview alone is not enough to claim feature parity across CLI, IDE, desktop, cloud, and SDK.
