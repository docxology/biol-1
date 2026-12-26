# Inventory interface

The [inventory producer](../inventory.py) is the public distribution’s local
Python CLI. It reads Git tree entries at its `AUDITED` commit and uses blob
IDs to compare distribution paths. The checkout must contain that commit.
See the [offline verification guide](../verification.md) for setup.

| Command | Result |
| --- | --- |
| `python3 docs/inventory.py` | Writes one JSON summary to standard output. Git and Python 3 are sufficient. |
| `python3 docs/inventory.py --stage` | Also needs Matplotlib and writes `output/inventory.json`, the distribution coverage chart and figure registry in `output/figures/`, and renderer inputs in `output/manuscript/`. |

The JSON returns `audited_commit`, resource counts for individual collections,
`organized.paths` and `organized.unique_blobs`, and a `mirrors` entry for each
bulk directory. Each mirror reports `paths`, `unique_blobs`,
`missing_from_organized`, and `extra_to_organized`. Path counts can include
several copies of the same Git object.

Within the producer, `inventory()` groups the selected tree blobs by top-level
folder. `summarize(groups)` computes the distribution summary. `stage(results)`
writes the optional local artifacts. These functions are implementation details.
Git errors stop the command. The summarizer also raises an error if expected
PDF/DOCX pairs are incomplete, if a lab handout or lab dashboard is missing
from the module bundles or appears in more than one bundle, or if a module
practice quiz is missing from, extra to, or does not match the blob in its
module bundle or root quiz folder.

- [Generated API index](index.md)
