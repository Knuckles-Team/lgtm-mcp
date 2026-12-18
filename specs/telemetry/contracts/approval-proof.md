# Seam: the approval proof for a broader silence

Provider: scion-sdk SCION-CONNECTOR-CONTROL-R944
Consumer: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R008

## Wire shape

A destructive call carries an `ApprovalProof` that binds the tool, the digest of the arguments, the caller and an expiry. The SDK verifier port checks it and spends it once. The methods `create_silence` and `acknowledge` of `lgtm_alertmanager` are the consumer, only for a scope or a total beyond the default bound. A protected alert is never opened by a proof.

## Refusal codes

`APPROVAL_REQUIRED`: no valid proof. `APPROVAL_EXPIRED`: the proof is past its expiry. `APPROVAL_SPENT`: the proof was used. `APPROVAL_MISMATCH`: the proof binds another tool, argument digest or caller. The SDK also refuses `approval_self_approved` when the approver equals the caller.

## Authoritative types

The proof and the verifier port: scion-sdk `SCION-CONNECTOR-CONTROL-R944`. The effect table: lgtm-mcp `CONN-LGTM-MCP-TELEMETRY-R010`.

## Test vectors

`tests/test_silence_guard.py::test_broad_protected_unverified_or_over_bound_silences_are_refused` (planned).
