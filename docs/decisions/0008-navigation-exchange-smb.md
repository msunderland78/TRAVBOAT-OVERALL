# ADR 0008: Encrypted SMB for the navigation exchange folder

- Status: Accepted for the isolated bench
- Date: 2026-12-05

## Context

The owner selected a shared folder in Mac Finder for OpenCPN file transfers and
explicitly approved the existing BOATPI5 username/password and source range
`192.168.0.0/16`. The child already binds a local exchange folder into OpenCPN.
Host file sharing belongs to this parent; object import/export belongs to the child.

## Decision

Provide one standalone Samba share, `OpenCPN-Exchange`, through the parent-owned
`navigation-smb.service`. Bind TCP 445 only to the inspected private IPv4 address.
Require SMB3, encryption, signing and the full selected password. Enforce the
requested source range with Samba host rules and systemd IP filtering. Disable
guest access, NetBIOS, discovery broadcasts, printer services and symlink traversal.

Share only the existing exchange directory, with the desktop user's ownership,
0600 files and 0700 directories. Keep live profiles/databases, charts, secrets and
certificates outside it. The container continues using its local bind mount;
neither desktop startup nor navigation availability depends on SMB being up.

Use Ubuntu's signed ARM64 Samba packages, installed at
`2:4.23.6+dfsg-1ubuntu2.4`. The default distro Samba services remain masked; an
explicit service/configuration and private passdb own this endpoint. Store hashes
only in the private passdb, no password in source/config/arguments, and no Linux
password, SSH, sudoers or Docker-group changes. Future password rotation must
update this passdb explicitly; changing GLOBAL.env does not synchronize it.

## Evidence and limits

The actual Mac mounted SMB 3.1.1 using AES-128-GCM with required signing/encryption;
Finder displayed the exports/backups. Bidirectional file hashes, nested folders,
rename, deletion and UID/mode checks pass. Wrong-tail/full-password, guest,
pre-SMB3, symlink-escape and disallowed loopback-source checks pass. See
[operations](../operations/navigation-smb.md) and the
[child file/restore record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-files-transfer.md).

Finder provides normal filesystem operations, including overwrites/deletions;
it does not inherit the narrower CLI helper's GPX validation or overwrite refusal.
Keep independent backups. WAN/VPN client trials, host reboot with the new service,
multi-client load and long-duration soak remain separate acceptance work.

## Sources

- [Samba configuration](https://www.samba.org/samba/docs/current/man-html/smb.conf.5.html)
- [Samba Mac compatibility module](https://www.samba.org/samba/docs/current/man-html/vfs_fruit.8.html)
- [Ubuntu Samba file server](https://ubuntu.com/server/docs/how-to/samba/file-server/)
- [Apple Finder server connections](https://support.apple.com/guide/mac-help/connect-mac-shared-computers-servers-mchlp1140/mac)
