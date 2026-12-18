# CONN-LGTM-MCP-TELEMETRY — Implementation plan

Governing spec: [spec.md](spec.md). Rows: [requirements.md](requirements.md).

## Summary

The connector gains typed clients for the metrics store, Loki and Tempo, five condensed resource tools, a silence guard, idempotent ingest, a health answer that counts served tools, and an evidence bundle for one alert.

## Technical Context

- **Language/Version**: Python 3.14 (floor 3.12)
- **Primary Dependencies**: scion-sdk, fastmcp
- **Storage**: N/A; the connector stores nothing
- **Testing**: pytest; the proof level each row names
- **Target Platform**: Linux containers
- **Project Type**: connector (MCP server)
- **Performance Goals**: every query answers or refuses within the 20 s timeout
- **Constraints**: one client method per backend operation; condensed tools per resource with a `method` parameter; shared capabilities come from the SDK
- **Scale/Scope**: 18 rows

## Constitution Check

- One owner per concept: pass. The connector owns one external stack's calls, mappings and tools only.
- Connectors depend on the SDK and are called through arbora: pass.
- No ratchets: pass. The rows add no suppression.

## Project Structure

```text
lgtm_mcp/api/api_client_prometheus.py  new
lgtm_mcp/api/api_client_loki.py  new
lgtm_mcp/api/api_client_tempo.py  new
lgtm_mcp/telemetry_bounds.py  new
lgtm_mcp/silence_guard.py  new
lgtm_mcp/rule_proposal.py  new
lgtm_mcp/evidence.py  new
lgtm_mcp/receiver_proposal.py  new
lgtm_mcp/mcp_server.py  existing
lgtm_mcp/connector_contracts.py  existing
lgtm_mcp/kg_ingest.py  existing
```

## Phase 0: Research

See [research.md](research.md).

## Phase 1: Design

- **Owner:** lgtm-mcp owns the calls, bounds and tools of this stack by the ecosystem boundaries table; the triage loop belongs to arbora and medulla.
- **Cohesion:** the three backend clients and the bounds change with the backends and live beside the tools; the silence guard and the evidence composer change for other reasons and stay in their own modules.
- **Dependency direction:** the tools call the clients and the bounds module; the evidence composer calls the tools' clients; no client imports a tool.
- **Interface depth:** one public tool per resource with a `method` parameter; the clients' internals are private. The new abstractions name two call sites each: `api_client_base.py` is used by `api_client_loki.py` and `api_client_tempo.py`.
- **Special cases:** every read goes through one bounds check and one refusal path, so no tool carries its own limit branch.
- **State:** none stored; the connector holds no lifecycle and every answer is recomputed from the backend.
- **Environment:** the three backend URLs and the timeout are connector settings; no script in an environment repository is needed.

## Phase 2: Task approach

`tasks.md` holds one task line per row, producer first: clients, then tools, then the guard, ingest, health and evidence.

## Complexity Tracking

None. The constitution check passed.

## Build contract

The repository pre-commit hooks apply: `ruff-format`, `connector-standard`, `secrets`, `tests-fast`. Each row names its proving test. No suppression and no duplicate implementation.

## Production caller chain

1. `CONN-LGTM-MCP-TELEMETRY-R001`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; new `lgtm_mcp/api/api_client_prometheus.py`, `api_client_loki.py` and `api_client_tempo.py` extend `api_client_base.py`; `lgtm_mcp/auth.py::get_client` composes them; settings `LGTM_PROMETHEUS_URL`, `LGTM_LOKI_URL`, `LGTM_TEMPO_URL`.
2. `CONN-LGTM-MCP-TELEMETRY-R002`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/mcp_server.py` registers `register_telemetry_tools`; `lgtm_mcp/api/api_client_prometheus.py::query`, `query_range`, `series`; bounds are constants in `lgtm_mcp/telemetry_bounds.py`.
3. `CONN-LGTM-MCP-TELEMETRY-R003`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/api/api_client_loki.py::query_range`, `labels`; the tool registers beside `lgtm_metrics`; the SDK redaction helper is used as is.
4. `CONN-LGTM-MCP-TELEMETRY-R004`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/api/api_client_tempo.py::get_trace`, `search`; the tool registers beside the others.
5. `CONN-LGTM-MCP-TELEMETRY-R005`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `api_client_prometheus.py::rules` and `api_client_loki.py::list_rules`; the tool is one resource tool with a `method` parameter.
6. `CONN-LGTM-MCP-TELEMETRY-R006`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/rule_proposal.py::render_rule_change` returns the rule file text and calls no backend; every `lgtm_rules` method is read.
7. `CONN-LGTM-MCP-TELEMETRY-R007`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `api_client_alertmanager.py::get_status`, `get_receivers` (existing, lines 7 to 18) gain the masking step; a write method name is refused with `SUBSCRIPTION_IS_FILE_CONFIG`.
8. `CONN-LGTM-MCP-TELEMETRY-R008`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/silence_guard.py::check_silence` called by the silence tools before `api_client_alertmanager.py::create_silence` (lines 31 to 48).
9. `CONN-LGTM-MCP-TELEMETRY-R009`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/kg_ingest.py::ingest_alerts` builds the id from fingerprint and `startsAt`; `lgtm_mcp/mcp_server.py::lgtm_ingest_alerts` returns the counts.
10. `CONN-LGTM-MCP-TELEMETRY-R010`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/connector_contracts.py` (EFFECTS and ToolUseContract entries for the new tools); `lgtm_mcp/mcp_server.py` registers them.
11. `CONN-LGTM-MCP-TELEMETRY-R011`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/mcp_server.py` adds a health route using the SDK health hook; the declared count comes from `connector_contracts.py`.
12. `CONN-LGTM-MCP-TELEMETRY-R012`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/evidence.py::alert_evidence` composes the clients of the earlier rows; no new backend call exists.
13. `CONN-LGTM-MCP-TELEMETRY-R013`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/api/api_client_grafana.py` gains `create_annotation` and `list_annotations` (the Grafana annotations API); the tool registers beside the others; the idempotency check lists by the two tags before it creates.
14. `CONN-LGTM-MCP-TELEMETRY-R014`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/silence_guard.py::check_silence` with the 30 min cap passed as a parameter; `api_client_alertmanager.py::create_silence`; the annotation call of `CONN-LGTM-MCP-TELEMETRY-R013`.
15. `CONN-LGTM-MCP-TELEMETRY-R015`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/silence_guard.py::check_owner` reads the silence with `api_client_alertmanager.py::get_silence` before `delete_silence`.
16. `CONN-LGTM-MCP-TELEMETRY-R016`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/receiver_proposal.py::render_receiver` returns text and calls no backend; `heartbeat` reads `api_client_alertmanager.py::get_alerts` filtered on `alertname=Watchdog`.
17. `CONN-LGTM-MCP-TELEMETRY-R017`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/api/api_client_prometheus.py::alert_history` composes the two series queries and folds the samples into intervals.
18. `CONN-LGTM-MCP-TELEMETRY-R018`: the lgtm-mcp console script (scion_sdk.cli:serve) -> lgtm_mcp:connector (Connector(api=Api, tools=lgtm_mcp.mcp_server)) -> scion_sdk.mcp tool surface; `lgtm_mcp/api/api_client_prometheus.py::verify` runs `query_range` and applies the comparison to the samples.

## Cross-repo seams

- `CONN-LGTM-MCP-TELEMETRY-R002`, `CONN-LGTM-MCP-TELEMETRY-R003`, `CONN-LGTM-MCP-TELEMETRY-R004`, `CONN-LGTM-MCP-TELEMETRY-R005`, `CONN-LGTM-MCP-TELEMETRY-R007`, `CONN-LGTM-MCP-TELEMETRY-R008`, `CONN-LGTM-MCP-TELEMETRY-R011`, `CONN-LGTM-MCP-TELEMETRY-R012`, `CONN-LGTM-MCP-TELEMETRY-R013` to `CONN-LGTM-MCP-TELEMETRY-R018`: [contracts/arbora-triage-reads.md](contracts/arbora-triage-reads.md). The consumer is the arbora native-monitoring spec, filed by another lane.
- `CONN-LGTM-MCP-TELEMETRY-R008` and `SCION-CONNECTOR-CONTROL-R944`: [contracts/approval-proof.md](contracts/approval-proof.md).
- `CONN-LGTM-MCP-TELEMETRY-R008` and `CONN-LGTM-MCP-TELEMETRY-R015` with the arbora case lookup: [contracts/case-verifier.md](contracts/case-verifier.md).
