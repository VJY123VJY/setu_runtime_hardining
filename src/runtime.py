from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List


@dataclass
class ExecutionTrace:
    trace_id: str
    tenant_id: str
    route: str
    contract_version: str
    state: str
    payload: Dict[str, Any] = field(default_factory=dict)
    lineage: List[Dict[str, Any]] = field(default_factory=list)
    telemetry: List[Dict[str, Any]] = field(default_factory=list)
    replay_chain: List[str] = field(default_factory=list)
    created_at: str = field(default_factory=lambda: datetime.now(timezone.utc).isoformat())


class SovereignRoutingAdapter:
    def __init__(self, policy: Dict[str, Any] | None = None) -> None:
        self.policy = policy or {
            "default_route": "canonical",
            "tenant_isolation": True,
        }
        self.initialized = True

    def select_route(self, tenant_id: str, contract_version: str) -> str:
        if self.policy.get("tenant_isolation") and tenant_id:
            return f"tenant:{tenant_id}:{contract_version}"
        return self.policy.get("default_route", "canonical")


class ExecutionEngine:
    def __init__(self, adapter: SovereignRoutingAdapter | None = None, output_dir: str | Path | None = None) -> None:
        self.adapter = adapter or SovereignRoutingAdapter()
        self.output_dir = Path(output_dir or "artifacts")
        self.output_dir.mkdir(parents=True, exist_ok=True)

    def execute(self, tenant_id: str, payload: Dict[str, Any], contract_version: str = "v1") -> ExecutionTrace:
        route = self.adapter.select_route(tenant_id, contract_version)
        existing_traces = list(self.output_dir.glob("trace-*.json"))
        trace_index = len(existing_traces)
        trace = ExecutionTrace(
            trace_id=f"trace-{tenant_id}-{trace_index:03d}",
            tenant_id=tenant_id,
            route=route,
            contract_version=contract_version,
            state="accepted",
            payload=payload,
            lineage=[{"source": "bucket", "tenant_id": tenant_id, "route": route}],
            telemetry=[{"event": "execution.started", "tenant_id": tenant_id, "route": route}],
            replay_chain=[route],
        )
        self._persist_trace(trace)
        return trace

    def replay(self, trace: ExecutionTrace) -> ExecutionTrace:
        replayed = ExecutionTrace(
            trace_id=f"replay-{trace.trace_id}",
            tenant_id=trace.tenant_id,
            route=trace.route,
            contract_version=trace.contract_version,
            state="replayed",
            payload=trace.payload,
            lineage=list(trace.lineage),
            telemetry=list(trace.telemetry) + [{"event": "execution.replayed", "tenant_id": trace.tenant_id, "route": trace.route}],
            replay_chain=list(trace.replay_chain) + ["replay"],
        )
        self._persist_trace(replayed)
        return replayed

    def validate_contract(self, trace: ExecutionTrace, schema: Dict[str, Any]) -> Dict[str, Any]:
        required = schema.get("required", [])
        missing = [field for field in required if field not in trace.payload]
        report = {
            "valid": not missing,
            "missing_fields": missing,
            "trace_id": trace.trace_id,
        }
        self._write_json(self.output_dir / f"{trace.trace_id}-contract-report.json", report)
        return report

    def _persist_trace(self, trace: ExecutionTrace) -> None:
        self._write_json(self.output_dir / f"{trace.trace_id}.json", {
            "trace_id": trace.trace_id,
            "tenant_id": trace.tenant_id,
            "route": trace.route,
            "contract_version": trace.contract_version,
            "state": trace.state,
            "payload": trace.payload,
            "lineage": trace.lineage,
            "telemetry": trace.telemetry,
            "replay_chain": trace.replay_chain,
            "created_at": trace.created_at,
        })

    def _write_json(self, path: Path, payload: Any) -> None:
        path.write_text(json.dumps(payload, indent=2), encoding="utf-8")


__all__ = ["ExecutionEngine", "ExecutionTrace", "SovereignRoutingAdapter"]
