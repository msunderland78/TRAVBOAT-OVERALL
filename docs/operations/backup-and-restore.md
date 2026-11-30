# Backup and restore outline

Git tracks software and reviewed configuration. It does not back up ignored
files, application databases, uploaded documents, chart licenses, or persistent
Node-RED context. The GitHub mirror is not a complete boat recovery plan.

| Data class | Backup responsibility | Restore consideration |
| --- | --- | --- |
| Parent and child repositories | Each repository owner | Fetch known tested revisions from Gitea or an offline mirror. |
| `GLOBAL.env`, service credentials, certificates | Overall deployment | Encrypted backup with restricted access; restore permissions and CA trust. |
| Documents, diagrams, maintenance history | Documents application | Preserve originals and metadata; rebuild indexes only if reproducible. |
| Databases and alarm/control audit history | Owning application | Use application-consistent exports/snapshots and tested migrations. |
| Node-RED flows, credential material, persistent context | Electrical application | Preserve required credential encryption material separately and securely. |
| Chart data and licenses | Navigation application | Respect license/activation requirements and offline availability. |
| Radar/IQ recordings and telemetry history | Owning application | Define retention and whether raw captures are worth backing up. |
| Host/network/deployment configuration | Overall deployment | Reconstruct from tracked templates plus private installation values. |

Before deployment, choose backup destinations, encryption/key custody, frequency,
retention, recovery time, and acceptable data loss. Store a copy off the Pi and
check that it can be read without the Pi. Keep local backup artifacts in the
ignored `backups/` directory or designated storage.

Restore in order: host/storage/time/network trust, repositories and deployment
configuration, application state, then read-only service validation. Verify
recorded versions and data consistency before enabling control policies. Perform
a real restore exercise; a successful backup job alone is not acceptance.
