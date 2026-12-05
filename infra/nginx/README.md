# Web entry point

The [navigation template](navigation-bench.conf.example) now backs an
owner-authorized private HTTPS bench entry. The general portal/API model remains
future work. See the [operations record](../../docs/operations/navigation-private-https.md)
and [ADR 0005](../../docs/decisions/0005-navigation-private-https-bench.md).

The [credential helper](navigation-credentials.py) serves dynamic noVNC mandatory
settings only through an owner-only Unix socket after NGINX's full-password
check. It has no secret file or network listener. Run its synthetic-credential
tests with `make check`; installation and rollback belong to the operations record.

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
