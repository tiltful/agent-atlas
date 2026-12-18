# Maintenance scripts

## Validate registry

Run from the repository root:

```bash
python3 scripts/validate_registry.py
```

The validator uses only the Python standard library. It checks required registry fields, IDs, duplicates, status/type values, dates, URLs, compatibility levels, and the presence of a corresponding catalog entry.

This is a consistency check, not a security audit or a full JSON Schema validator.
