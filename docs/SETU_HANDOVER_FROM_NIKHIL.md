# SETU Handover from Nikhil

## Architectural intent
SETU is the canonical execution orchestration layer that ingests execution requests, routes them deterministically, validates their contracts, persists runtime traces, and produces replayable evidence.

## Runtime decisions
- The routing adapter is deliberately explicit and deterministic.
- Artifact persistence is file-based so the runtime is observable without external infrastructure.
- Replay is based on a replay chain emitted from a real execution trace.
- Contract validation is report-driven and written to disk for auditability.

## Known limitations
- This implementation uses local file artifacts instead of a distributed persistence backend.
- No external message queue or database integration is wired yet.
- The runtime is intentionally minimal to preserve deterministic behavior.

## Operational procedures
1. Run tests to verify the runtime behavior.
2. Generate evidence to produce replay and lineage artifacts.
3. Review the generated JSON artifacts in artifacts/.
4. Use the deployment guide for local or container-based deployment.

## Ownership transition
The runtime is now owned as a deterministic execution layer with documented reproduction steps, tests, and evidence generation.
