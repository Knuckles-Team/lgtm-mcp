# Seam: the triage reads of the arbora native-monitoring loop

Provider: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R012
Consumer: arbora ARBORA-MONITORING-R001

The provider rows are CONN-LGTM-MCP-TELEMETRY-R002, CONN-LGTM-MCP-TELEMETRY-R003, CONN-LGTM-MCP-TELEMETRY-R004, CONN-LGTM-MCP-TELEMETRY-R005, CONN-LGTM-MCP-TELEMETRY-R007, CONN-LGTM-MCP-TELEMETRY-R008, CONN-LGTM-MCP-TELEMETRY-R011 and CONN-LGTM-MCP-TELEMETRY-R012. The consumer row is the first row of the arbora native-monitoring spec, written by another lane; the id is the expected first row and the consumer lane confirms it when its spec lands.

## Wire shape

Arbora calls the tools through `act` with `op=fleet.call`, `server=lgtm-mcp`, `tool` one of `lgtm_metrics`, `lgtm_logs`, `lgtm_traces`, `lgtm_rules`, `lgtm_alertmanager` and `arguments.method` the method named in the row. A read answer is a typed JSON object with `truncated` and `missing` fields where a bound applies. A silence call carries `created_by` of the form `case:<id>`.

## Refusal codes

`QUERY_RANGE_TOO_LONG`, `QUERY_STEP_TOO_SMALL`, `QUERY_TOO_MANY_SERIES`, `QUERY_TIMEOUT`, `LOG_RANGE_TOO_LONG`, `LOG_LIMIT_TOO_LARGE`, `TRACE_NOT_FOUND`, `TRACE_WINDOW_TOO_LONG`, `APPROVAL_REQUIRED`, `RULES_ARE_FILE_CONFIG`, `SUBSCRIPTION_IS_FILE_CONFIG`, `SILENCE_CASE_REQUIRED`, `SILENCE_TOO_BROAD`, `SILENCE_TOO_LONG`, `SURFACE_NOT_SERVED`, `BACKEND_UNREACHABLE`.

## Authoritative types

The answer shapes: lgtm-mcp `CONN-LGTM-MCP-TELEMETRY-R002` to `CONN-LGTM-MCP-TELEMETRY-R012`. The case id and the triage machine: the arbora native-monitoring spec and the medulla decision-engine rows it cites.

## Test vectors

`tests/test_alert_evidence.py::test_a_failed_part_is_named_and_the_rest_returned` (planned) and `tests/test_silence_guard.py::test_broad_long_or_anonymous_silences_are_refused` (planned).
