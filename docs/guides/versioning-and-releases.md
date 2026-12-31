# Versioning and releases

The [changelog](../../CHANGELOG.md) identifies `2026.12.30` as the planned
development version. This date applies to the repository revision. The
Fall 2026 course term and the [0.1.0 release](../releases/v0.1.0.md) of
December 26, 2026 retain their original dates.

Use `YYYY.MM.DD` for the first development version on a date. Append `.1`,
`.2` and so on for further revisions that day. Keep `pyproject.toml`,
`CITATION.cff`, `codemeta.json`, `docs/manuscript/config.yaml` and the
planned changelog heading in sync. Omit `date-released` until publication.

Before release, follow the [offline verification guide](../verification.md),
run the [tests](testing.md) and add release notes under `docs/releases/`.
At release, replace the planned heading with a dated entry and record the
release date in `CITATION.cff`. Tag only with maintainer authorization.
Never move or delete tags or minted DOIs.
