from pathlib import Path
import json
from src.runtime import ExecutionEngine, SovereignRoutingAdapter

root = Path(__file__).resolve().parent
artifacts = root / "artifacts"
engine = ExecutionEngine(adapter=SovereignRoutingAdapter(), output_dir=artifacts)
trace = engine.execute("tenant-evidence", {"message": "production-proof", "id": "evt-001"}, contract_version="v1")
report = engine.validate_contract(trace, {"required": ["message", "id"]})
replayed = engine.replay(trace)

bundle = {
    "trace": {
        "trace_id": trace.trace_id,
        "route": trace.route,
        "state": trace.state,
        "lineage": trace.lineage,
        "telemetry": trace.telemetry,
        "replay_chain": trace.replay_chain,
    },
    "contract_report": report,
    "replay": {
        "trace_id": replayed.trace_id,
        "state": replayed.state,
        "replay_chain": replayed.replay_chain,
    },
}
(artifacts / "evidence-bundle.json").write_text(json.dumps(bundle, indent=2), encoding="utf-8")
print(json.dumps(bundle, indent=2))
