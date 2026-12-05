# ADR 0009: Normal outbound internet for navigation downloads

- Status: Accepted for the current OpenCPN bench
- Date: 2026-12-05
- Refines: [ADR 0004](0004-navigation-bench-access.md), desktop network isolation

## Decision

After Chart Downloader failed because the internal-only Docker bridge had no
default gateway/external DNS, the owner explicitly requested that internet access
not be blocked. The owner states BOATPI5 will always be behind a firewall.

The child now provides a normal Docker bridge for the OpenCPN desktop's outbound
traffic. Keep the internal display bridge and existing native TLS/HTTPS/SMB access
policies. No new host service or published port, host networking, application
proxy, download allowlist or outbound filtering layer is introduced. The owner
manages upstream firewall policy; that firewall was not independently audited.
All application marine feeds/replay/outputs remain off.

The parent service selector now points to child release `online-20261205` and
`navigation-online.yaml`, using the existing fast-web settings and unchanged
desktop/web images. The browser helper remains internal-only; it needs no public
internet to serve the local desktop. Ordinary offline operation still needs
testing under WAN loss; permanent desktop internet isolation is not the desired
operating state.

## Evidence and operations

The network was attached live without restarting containers or the application.
Public DNS/verified HTTPS and the actual NOAA Lake Michigan catalog update passed;
the plugin displays 195 chart entries. Existing route objects and access services
were retained. Read the [child test and rollback record](../../PROJECTS/OpenCPN-qtVlm/docs/testing/2026-12-05-chart-download.md).
The parent selector backup is indexed there. No new full boot/soak test is claimed.

Do not restore the former isolated desktop profile merely to resume or clean up.
It would break chart/plugin downloads again. Keep boot startup independent of
downloads/builds and keep inbound TLS/authentication policies in place.

References: [Docker networking](https://docs.docker.com/engine/network/),
[Compose network configuration](https://docs.docker.com/reference/compose-file/networks/).
