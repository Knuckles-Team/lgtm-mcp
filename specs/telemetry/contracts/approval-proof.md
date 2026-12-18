# Seam: the approval proof for a Loki rule write

Provider: scion-sdk SCION-CONNECTOR-CONTROL-R944
Consumer: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R006

## Wire shape

A destructive call carries an `ApprovalProof` that binds the tool, the digest of the arguments, the caller and an expiry. The SDK verifier port checks it and spends it once. The tools `lgtm_rules` with `put_loki_rule` or `delete_loki_rule` are the consumer.

## Refusal codes

`APPROVAL_REQUIRED`: no valid proof. The SDK also refuses `approval_self_approved` when the approver equals the caller.

## Authoritative types

The proof and the verifier port: scion-sdk `SCION-CONNECTOR-CONTROL-R944`. The effect table: lgtm-mcp `CONN-LGTM-MCP-TELEMETRY-R010`.

## Test vectors

`tests/test_lgtm_rules_write.py::test_write_without_proof_is_refused_and_file_rules_are_never_written` (planned).
