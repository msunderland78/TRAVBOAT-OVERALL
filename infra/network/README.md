# Network, VLAN, and multicast integration

The intended design includes a Pi 802.1Q subinterface connected to the Raymarine
radar subnet. Required values are not yet supplied, so no Netplan configuration
or guessed addressing is included.

The selected radar starting point is Exodus Radar with mayara and Signal K.
Adapt its upstream network assumptions to the boat's VLAN design. Coordinate
the Waveshare ESP32's PoE Ethernet connection, the Cerbo-to-Pi boundary, and
shared Signal K access with the [integration plan](../../docs/integration.md).

Record the physical NIC, tagged switch port, VLAN ID, subnet, IP assignment,
MTU, multicast memberships, IGMP behavior, routing, and firewall boundaries.
Determine whether the radar process belongs on the host or a suitable container
network; validate multicast reception and source-interface selection explicitly.

Keep management access recoverable and scope equipment traffic to the required
subnet. Select the authenticated WAN access method separately. Private packet
captures belong in ignored `data/` storage, with a size/retention limit.
