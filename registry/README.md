# Registry

This directory contains machine-readable metadata for third-party catalog entries. Host-native agent features are maintained separately in [the platform registry](../platforms/README.md).

- `schema.json` defines the record format.
- `entries.json` is the normalized catalog source of truth.
- Profiles reference stable `id` values rather than duplicating metadata.

Keep the registry synchronized with the human-readable pages in `catalog/`. Do not add speculative entries as verified.

## Validation

Run:

```bash
python -m pip install -r requirements-dev.txt
python scripts/validate_registry.py
```

The validator checks JSON Schema conformance, cross-file IDs, evidence URLs, status semantics, and freshness warnings. A successful validation proves structural consistency, not that upstream claims or security reviews are correct.
