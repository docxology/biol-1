# Testing

CI (`.github/workflows/ci.yml`) runs the repository-standard sanity tests with `python -m pytest -q`.

Run the local test checks with:

```bash
python -m pytest -q
```

Keep tests deterministic, offline, and based on real files or crafted temporary fixtures.
