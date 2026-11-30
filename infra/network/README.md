# Network, VLAN, and multicast integration

The intended design includes a Pi 802.1Q subinterface connected to the Raymarine
radar subnet. Required values are not yet supplied, so no Netplan configuration
or guessed addressing is included.

Record the physical NIC, tagged switch port, VLAN ID, subnet, IP assignment,
MTU, multicast memberships, IGMP behavior, routing, and firewall boundaries.
Determine whether the radar process belongs on the host or a suitable container
network; validate multicast reception and source-interface selection explicitly.

Keep management access recoverable and scope equipment traffic to the required
subnet. Select the authenticated WAN access method separately. Private packet
captures belong in ignored `data/` storage, with a size/retention limit.
