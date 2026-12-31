# Contract — STEWRD-CAP-1

| `steward keys encrypt` | `--recipient`, `-r`, `--output`, `-o`, `--json`, `--format` | `<file>` | STEWRD-CAP-1 | age-encrypts a file to a recipient. |
| `steward keys decrypt` | `--identity`, `-i`, `--output`, `-o`, `--json`, `--format` | `<file>` | STEWRD-CAP-1 | age-decrypts a file with an identity. |
| `steward keys rotate` | `--scope`, `--new-identity`, `--inventory`, `--json`, `--format` | — | STEWRD-CAP-1 | Rotates an issued identity, re-encrypting every secret it protects. |
| `steward keys list` | `--inventory`, `--json`, `--format` | — | STEWRD-CAP-1 | Lists the known credential identities from `.steward/keys-inventory.yaml`, never a secret value. |
| `steward keys audit` | `--drift`, `--path`, `--secrets`, `--inventory`, `--json`, `--format` | — | STEWRD-CAP-1, STEWRD-CAP-164 | Scans for host-unscoped credential attachment (`--drift`) or plaintext secrets (`--secrets`); `--inventory` checks that no payload serves both GitHub Enterprise scopes. |
| `steward keys revoke` | `--scope`, `--inventory`, `--json`, `--format` | — | STEWRD-CAP-1 | Marks a credential retired and prints manual remediation guidance. |
