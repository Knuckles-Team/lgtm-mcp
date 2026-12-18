# Seam: the case verifier port for silences

Provider: scion-sdk SCION-CONNECTOR-CONTROL-R951
Consumer: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R008
Consumer: lgtm-mcp CONN-LGTM-MCP-TELEMETRY-R016

The consumer rows are CONN-LGTM-MCP-TELEMETRY-R008, CONN-LGTM-MCP-TELEMETRY-R014, CONN-LGTM-MCP-TELEMETRY-R015 and CONN-LGTM-MCP-TELEMETRY-R016. The connector depends on the SDK only, so it calls the SDK port; the port reaches the case lookup of the engine through the SDK's Medulla client adapter, and the case store of the engine is the only authority.

## Wire shape

The port call is `verify_case(case_id, fingerprint, principal)`. The answer is `{exists, terminal, holds_lease, fingerprint_matches}`. The connector accepts a silence only when `exists` and `fingerprint_matches` are true, `terminal` is false and `holds_lease` is true. With no answer the connector refuses and never guesses.

## Refusal codes

`SILENCE_CASE_UNKNOWN`: the case does not exist or is terminal. `SILENCE_CASE_UNVERIFIABLE`: the port gave no answer. `SILENCE_NOT_OWNED`: the caller does not hold the lease of the case that made the silence.

## Authoritative types

The case record and its machine: the arbora native-monitoring spec and the medulla rows it cites. The port type: `SCION-CONNECTOR-CONTROL-R951`.

## Test vectors

`tests/test_silence_guard.py::test_broad_protected_unverified_or_over_bound_silences_are_refused` (planned) and `tests/test_unsilence.py::test_a_silence_of_another_case_or_a_forged_case_id_is_not_expired` (planned).
