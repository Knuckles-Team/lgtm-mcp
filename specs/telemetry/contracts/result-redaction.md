# Seam: result redaction of served tool output

Provider: scion-sdk SCION-CONNECTOR-CONTROL-R025.7.1
Consumer: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R003

The consumer rows are CONN-LGTM-MCP-TELEMETRY-R003, CONN-LGTM-MCP-TELEMETRY-R012 and CONN-LGTM-MCP-TELEMETRY-R013.

## Wire shape

Every served tool result and error passes the SDK redaction before it leaves the connector. A secret value is replaced by a fixed placeholder and the line or field carries `redacted: true`.

## Refusal codes

None. Redaction never refuses; it replaces.

## Authoritative types

The redaction helper and its patterns: scion-sdk `SCION-CONNECTOR-CONTROL-R025.7.1`.

## Test vectors

`tests/test_lgtm_logs_tool.py::test_limit_range_and_line_length_are_bounded_and_a_token_is_redacted` (planned).
