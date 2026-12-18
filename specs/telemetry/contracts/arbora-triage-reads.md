# Seam: the triage reads of the arbora native-monitoring loop

Provider: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R012
Consumer: arbora ARBORA-MONITORING-R008

The provider rows are CONN-LGTM-MCP-TELEMETRY-R002, CONN-LGTM-MCP-TELEMETRY-R003, CONN-LGTM-MCP-TELEMETRY-R004, CONN-LGTM-MCP-TELEMETRY-R005, CONN-LGTM-MCP-TELEMETRY-R007, CONN-LGTM-MCP-TELEMETRY-R008, CONN-LGTM-MCP-TELEMETRY-R011, CONN-LGTM-MCP-TELEMETRY-R012 and CONN-LGTM-MCP-TELEMETRY-R013 to CONN-LGTM-MCP-TELEMETRY-R018. The consumer rows are the evidence row R008 and the verify row R026 of the arbora native-monitoring spec; the case lookup seam is in [case-verifier.md](case-verifier.md).

## Wire shape

Arbora calls the tools through `act` with `op=fleet.call`, `server=lgtm-mcp`, `tool` one of `lgtm_metrics`, `lgtm_logs`, `lgtm_traces`, `lgtm_rules`, `lgtm_alertmanager`, `lgtm_grafana` and `arguments.method` the method named in the row. A read answer is a typed JSON object with `truncated` and `missing` fields where a bound applies. A silence call carries `created_by` of the form `case:<id>`; the connector verifies it through the case verifier port and trusts no caller string. The verify call has the request fields `query`, `window_secs` (30 to 3600), `comparison`, `threshold`, `for_secs` and optional `fingerprint`, and the answer `verdict` (`pass` or `fail`), `alert_state` and `evidence`; arbora maps `pass` to clear and `fail` to not clear, and there is no third verdict. The connector bounds (24 h of metrics, 6 h and 5000 lines of logs) are outer limits; arbora enforces its own tighter bounds (6 h of logs, 2000 lines) before the call.

## Refusal codes

`QUERY_RANGE_TOO_LONG`, `QUERY_STEP_TOO_SMALL`, `QUERY_TOO_MANY_SERIES`, `QUERY_TIMEOUT`, `LOG_RANGE_TOO_LONG`, `LOG_LIMIT_TOO_LARGE`, `TRACE_NOT_FOUND`, `TRACE_WINDOW_TOO_LONG`, `APPROVAL_REQUIRED`, `RULES_ARE_FILE_CONFIG`, `SUBSCRIPTION_IS_FILE_CONFIG`, `SILENCE_CASE_REQUIRED`, `SILENCE_CASE_UNKNOWN`, `SILENCE_CASE_UNVERIFIABLE`, `SILENCE_TOO_BROAD`, `SILENCE_PROTECTED`, `SILENCE_BOUND_EXCEEDED`, `APPROVAL_EXPIRED`, `APPROVAL_SPENT`, `APPROVAL_MISMATCH`, `LABEL_INVALID`, `SURFACE_NOT_SERVED`, `SILENCE_NOT_OWNED`, `SILENCE_NOT_FOUND`, `ACK_WINDOW_TOO_LONG`, `ANNOTATION_CASE_REQUIRED`, `ANNOTATION_PHASE_INVALID`, `RECEIVER_INVALID`, `VERIFY_COMPARISON_INVALID`, `ALERT_NOT_FOUND`, `BACKEND_UNREACHABLE`.

## Authoritative types

The answer shapes: lgtm-mcp `CONN-LGTM-MCP-TELEMETRY-R002` to `CONN-LGTM-MCP-TELEMETRY-R012`. The case id and the triage machine: the arbora native-monitoring spec and the medulla decision-engine rows it cites.

## Test vectors

`tests/test_alert_evidence.py::test_a_failed_part_is_named_and_the_rest_returned` (planned) and `tests/test_silence_guard.py::test_broad_protected_unverified_or_over_bound_silences_are_refused` (planned).
