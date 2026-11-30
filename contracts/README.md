# Shared contracts

This directory will hold versioned API/event definitions and sanitized examples
shared by independent applications. It is the coordination point for interface
changes; it is not a selected messaging platform.

The telemetry example is a **draft illustration**, not a production schema or
claim of compatibility with Signal K or another marine standard. Signal K is
selected for the shared NMEA/radar telemetry interface; use its model for that
implementation rather than treating this illustration as the wire format.
Document path/transport mapping, source priority, freshness thresholds, ordering,
identity, and compatibility policy. Other domain contracts remain to be defined.

The example uses fictional identifiers and measurements. Its fields illustrate:

| Field | Intended meaning |
| --- | --- |
| `schema_version` | Envelope version, initially a draft string. |
| `type` | Event class; telemetry is distinct from alarms and commands. |
| `source` | Stable producer and sensor identities, separate from CAN addresses. |
| `observed_at` / `received_at` | UTC source/adapter observation time and ingestion time. |
| `clock_source` | How the observation timestamp was assigned. |
| `quality` | Explicit validity/simulation status; consumers also calculate age. |
| `measurements` | Named values with defined units and equipment references. |

See [integration conventions](../docs/integration.md). Alarm and command contracts
will be added only after ownership and lifecycle semantics are specified.
