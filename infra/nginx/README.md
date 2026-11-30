# Web entry point

Reserved for NGINX configuration after the portal/API and authentication model
are chosen. No listener is installed or started by this scaffold.

Define TLS certificates, trusted proxy boundaries, authentication, allowed
upstreams, timeouts, request sizes, and access logging. Test WebSocket upgrades
or event-stream buffering against the selected interface. Check upstream support
for route prefixes before using the registry's proposed routes.

Serve only the built portal assets and intended endpoints. Never use the
workspace root as a document root; it contains local environment files,
repositories, and private storage. Store private keys and installed certificates
in ignored local paths with documented ownership.

Future validation includes `nginx -t`, authenticated/unauthenticated requests,
stream reconnects, upstream outages, and browser behavior on the LAN and WAN.
