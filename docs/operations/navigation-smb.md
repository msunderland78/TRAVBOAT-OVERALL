# Navigation exchange share

Implemented 2026-12-05 under [ADR 0008](../decisions/0008-navigation-exchange-smb.md).
The owner approved a Finder share with the same BOATPI5 login as VNC and access
limited to `192.168.0.0/16`. No SSH tunnel is needed.

## Operator connection

In Finder, choose **Go → Connect to Server** (Command-K), enter
`smb://<BOATPI5_IP>/OpenCPN-Exchange`, and connect as a **Registered User** with the
usual BOATPI5 username/full password. The exact address is in the child's ignored
`local/OPENCPN-ACCESS.md`. Add the address to Connect to Server favorites if useful.
No password was saved to the Mac Keychain by this implementation.

This is OpenCPN's `/exchange` directory. Copy a GPX into it, then import it through
Route & Mark Manager. Export GPX or save an object backup into `/exchange`, then
copy it onto the Mac. The child's
[file guide](../../PROJECTS/OpenCPN-qtVlm/docs/opencpn-file-management.md) explains
object versus file operations, backups, layers and known import limitations.
Use unique versioned filenames; network-file deletion/overwrite has no configured
server recycle bin. The share contains no live database or secret-bearing archive.

The owner's subsequent legacy NOAA RNC request uses
`Charts/NOAA-RNC/Archives` for the download and `Charts/NOAA-RNC/Charts` for
extracted charts within this same export. OpenCPN registers the latter directory
through its existing local `/exchange` mount. Thus this specific chart library is
Finder-writable; the original ENC libraries and profiles remain outside the share.
No Samba service/configuration or source-policy change was needed. The owner's
archive is now extracted into `Charts/NOAA-RNC/Charts/NOAA_RNC`: 3,146 files passed
CRC and disk-hash checks, sample Mac SMB reads match, and 2,106 raster charts are
indexed with a representative display check. The ZIP and verification manifest
remain in Archives. See the child file guide for chart-data limitations.

## Installation and boundary

Installed from signed Ubuntu resolute-security ARM64 packages: `samba` and
`smbclient` at `2:4.23.6+dfsg-1ubuntu2.4`, with 17 new packages and no upgrades or
removals. Samba is GPL-3.0-or-later, with component notices retained in the package
copyright files. `fruit` and `streams_xattr` modules were verified in the installed
packages; the Ceph-pulling compatibility metapackage was unnecessary.

| Component | Ownership and settings |
| --- | --- |
| Service | `/etc/systemd/system/navigation-smb.service`, root 0644, enabled; foreground smbd with bounded restart policy |
| Configuration | `/etc/travboat/navigation-smb.conf`, root 0600; rendered from [template](../../infra/samba/navigation-exchange.conf.example) |
| Unit template | [navigation-smb.service.example](../../infra/ubuntu/navigation-smb.service.example) |
| Binding | Inspected private IPv4 only, TCP 445; no 139 or IPv6 listener |
| Access | Named existing desktop user only; no guest; Samba subnet allow/deny plus systemd `IPAddressDeny=any` / `IPAddressAllow=192.168.0.0/16` |
| Protocol | Minimum SMB3; server encryption required; signing mandatory; Mac actually negotiated SMB 3.1.1/AES-128-GCM |
| Storage | Existing child exchange directory only, UID/GID 1000, directories 0700 and files 0600; no followed symlinks |
| Authentication | `/var/lib/travboat-navigation-smb/private/passdb.tdb`; private directory root 0700 and hash DB root-only; no Unix password sync |
| State/cache | `/var/lib/travboat-navigation-smb/{state,cache}` root 0755; service umask 0077 protects created files |
| Runtime/logs | `/run/navigation-smb` 0755, `/var/log/navigation-smb` 0700; ncalrpc stays under this runtime; per-log size bound 1000 KiB |
| Isolation | Read-only system/home, private tmp/devices, limited capabilities, explicit writable exchange/state/log/runtime paths |
| Distro services | `smbd`, `nmbd`, `samba-ad-dc` masked before installation; no discovery or printer service started |

Template variables `BIND_ADDRESS`, `LOGIN_USER`, `EXCHANGE_DIR`, `STATE_DIR` and
`CONFIG_FILE` use inspected installation data. Never feed GLOBAL.env to Samba.
Read required keys as data and provision the password through protected stdin to
`smbpasswd -s -a -c <config>`; do not put it on a command line. Rotations can use
interactive `sudo smbpasswd -c /etc/travboat/navigation-smb.conf <user>`.
The Samba credential is independent of the HTTPS/PAM hashes and Linux account.
Package versions are recorded installation pins, not an instruction to suppress
future security maintenance.

## Check, recover and roll back

On BOATPI5, with the normal authorized sudo method:

```sh
sudo testparm --suppress-prompt /etc/travboat/navigation-smb.conf
sudo systemctl status navigation-smb.service
sudo journalctl -u navigation-smb.service --since today
sudo smbstatus --configfile=/etc/travboat/navigation-smb.conf
```

On a connected Mac, `smbutil statshares -a` reports the negotiated protocol,
encryption and signing. Finder network discovery is not required; use the explicit
address on routed networks. A VPN connection must present a source within the
owner-selected range, and the route/firewall must allow TCP 445.

If only file transfer fails, inspect this service and its logs; OpenCPN continues
using local storage. Stop/start the sharing service independently. To roll back
the feature, eject the Mac share and run
`sudo systemctl disable --now navigation-smb.service`; retain exchange files and
the protected passdb/config for recovery. Keep the distro units masked. Do not
delete user data, unmask default listeners or restart navigation as a workaround.
For disaster recovery include this new config/unit/private state in the next
protected host backup; the earlier preboot archive predates Samba.

A stopped-service snapshot of the installed SMB configuration, unit and private
state was independently copied to the child's ignored
`backups/opencpn/2026-12-05/navigation-smb-installed.tar.gz` and hash-verified,
mode 0600. It contains authentication hashes and is never placed in the share.
Service stop/start and fresh Mac reconnect passed; the live OpenCPN container
identity/state stayed unchanged and health passed while SMB was stopped.

Initial startup exposed two required private paths: ncalrpc and early logging.
Both were corrected to the service-owned runtime/log directories before successful
start. The final config passes testparm; all protocol/login/transfer tests ran
against that final service. Evidence and package-before inventory are indexed by
the child's ignored `local/validation/2026-12-05-files-transfer/` and host private
`config/smb-before-20261205/`. Actual routed iPad/Windows/other Mac SMB use and
boot/soak with this service have not been claimed.
