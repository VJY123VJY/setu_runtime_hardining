from pathlib import Path

from src.runtime import ExecutionEngine, SovereignRoutingAdapter


def test_adapter_initializes_and_routes_by_tenant(tmp_path):
    adapter = SovereignRoutingAdapter()
    assert adapter.initialized is True
    assert adapter.select_route("tenant-a", "v1") == "tenant:tenant-a:v1"


def test_engine_executes_trace_and_persists_artifacts(tmp_path):
    engine = ExecutionEngine(output_dir=tmp_path)
    trace = engine.execute("tenant-a", {"message": "hello"}, contract_version="v2")

    assert trace.state == "accepted"
    assert trace.route == "tenant:tenant-a:v2"
    assert (tmp_path / f"{trace.trace_id}.json").exists()


def test_contract_validation_reports_missing_fields(tmp_path):
    engine = ExecutionEngine(output_dir=tmp_path)
    trace = engine.execute("tenant-b", {"message": "ok"}, contract_version="v1")
    report = engine.validate_contract(trace, {"required": ["message", "id"]})

    assert report["valid"] is False
    assert report["missing_fields"] == ["id"]


def test_replay_produces_new_trace_chain(tmp_path):
    engine = ExecutionEngine(output_dir=tmp_path)
    trace = engine.execute("tenant-c", {"message": "replay"}, contract_version="v1")
    replayed = engine.replay(trace)

    assert replayed.state == "replayed"
    assert replayed.replay_chain[-1] == "replay"
    assert replayed.telemetry[-1]["event"] == "execution.replayed"
