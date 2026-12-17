# Seam: machine observation link (MEDULLA-MACHINE-R004.4)

Provider: lgtm-mcp CONN-LGTM-MCP-CONNECTOR-CONTENT-R006
Consumer: medulla MEDULLA-MACHINE-R004.4

## Wire shape

The connector's monitoring sources (the alerts, metrics and traces of the pinned LGTM stack) join each observation to the machine-key anchor of the key it records — the `uuid`, `serial`, `bmc` or `host` form the machine graph carries (`MEDULLA-MACHINE-R004.3` anchor; `MEDULLA-MACHINE-R004.1` property) — emitting one `:observes` edge per observation (`CONN-LGTM-MCP-CONNECTOR-CONTENT-R006`). The engine's machine family ingests the monitoring records as probe snapshots whose `:probeKind` names the monitoring stack and whose `:connector` names this connector (`MEDULLA-MACHINE-R004.4`).

## Refusal codes

`LINK_KEY_INVALID` on the connector side: an observation that records no machine key emits no edge, and a value that is no machine key refuses that one edge, counted in the sync report while the observation and the run stay. The engine's machine refusals are the machine family's.

## Authoritative types

The machine-key forms and the `:observes` property are the machine graph's (`machine-v1.ttl`); the recorded keys and the served observation records are the venue stack's; the probe snapshot class is the engine's (`MEDULLA-MACHINE-R004.2`).

## Test vectors

`tests/test_machine_observation_link.py::test_observation_edge_names_the_machine_it_describes` (planned) proves the connector edge; the engine proves the snapshot ingestion in its machine suite.
