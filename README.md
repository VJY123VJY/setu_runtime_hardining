# SETU Runtime Hardening

SETU has been reconstituted as a deterministic execution layer for BHIV-aligned runtimes. The implementation here focuses on observable execution, deterministic routing, replay proof, lineage emission, telemetry, and deployment-ready documentation.

## What is included
- Deterministic routing adapter with tenant-aware selection
- Execution engine that persists runtime traces as JSON artifacts
- Replay generation from the original execution trace
- Contract validation with machine-readable reports
- Regression tests covering routing, persistence, replay, and contract validation
- Runtime-generated evidence bundle under artifacts/

## Quick start
1. Create and activate a Python virtual environment.
2. Install dependencies: `pip install -r requirements.txt`
3. Run the tests: `python -m pytest -q`
4. Generate runtime evidence: `python generate_evidence.py`

## Runtime guarantees
- Deterministic route selection for a given tenant and contract version
- Persisted artifacts for every accepted execution
- Replay chain emitted from a real execution trace
- Contract validation results written to disk
- Telemetry and lineage attached to each runtime event

## Project layout
- src/runtime.py: canonical runtime implementation
- tests/test_runtime.py: regression suite
- generate_evidence.py: runtime proof generator
- artifacts/: generated execution artifacts and evidence
- docs/: handover and operational documentation
