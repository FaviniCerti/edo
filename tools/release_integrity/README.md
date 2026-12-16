# Draft release-integrity checks

This experimental utility inventories a staging directory for a candidate ontology
release and verifies that the file set, sizes and SHA-256 hashes match its draft
manifest. It intentionally does not publish, tag, upload, fetch, or modify ontology
classes. It is not a release approval mechanism.

## Requirements

Python 3.11+; standard library only. The staging directory must contain only
files explicitly cleared for its intended audience. Symbolic links are rejected.
The supplied ontology commit must be a full lowercase Git SHA; this utility does
not validate that it exists or is approved.

## Run locally

```sh
python tools/release_integrity/integrity.py create /path/to/staging \
  --model example --ontology-commit <full-40-character-commit>
python tools/release_integrity/integrity.py verify /path/to/staging
cd tools/release_integrity && python -m unittest -v
```

Replace the placeholder with the actual commit before executing. The create
command refuses to overwrite an existing manifest. Verification exits nonzero
for mismatches or invalid input. Keep the manifest independently trusted:
hashing does not protect against an attacker who replaces both files and manifest.

The preliminary manifest records model, candidate commit, path, size and hash.
It does **not** yet record exporter versions, input provenance, dependency locks,
artifact approval or semantic equivalence. No production release is generated.

## Test evidence

16 December 2026: 10 unit tests passed locally on Python 3.12.16, using synthetic
temporary files only. Tests cover valid inventory, changed/missing/extra files,
traversal and duplicate paths, symlinks, invalid commit, draft-only status and
exclusion of the manifest from its own inventory. Validation against approved
release artifacts and independent reproduction remain future work.
