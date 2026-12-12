# UnlimitedBD PostgreSQL HA Transport

Created and owned by Shoukhin.

Probe an explicitly authorized PostgreSQL endpoint using its SSLRequest negotiation and certificate-verified TLS handshake, without authenticating or sending SQL.

## Quick start

Python 3.10 or newer; standard library only. Use a dedicated trusted local workspace. No installation into a live service is required.

For a real transport-only check use --host APPROVED_DB_HOST --port 5432 [--ca-file TRUSTED_CA.pem]. Only probe a permitted database. This does not attempt authentication.

```sh
python tool.py example.json
```

## Tests

```sh
python -m unittest -v
```

## AI and automation integration

Input: Explicit DNS host, port, optional trusted CA bundle, fixture negotiation outcomes or live probe.

Output: SSL negotiation result and certificate-verified TLS status.

Limitations: Transport diagnostic only. No database authentication, replication lag check, SQL execution, failover, promotion or proof that PostgreSQL is ready. No scanning; one operator-approved endpoint.

Use only authorized data and systems. Do not publish local inventories, credentials or configuration. This is a scoped v0.1 community implementation, not a certification of the original private deployment.

[project-metadata.json](project-metadata.json) · [llms.txt](llms.txt)

## Search topics

#Postgresql #Ha #Replication #Tls #HealthCheck #Python #OpenSource #UnlimitedbdLabs #Automation

## License

MIT. See LICENSE.
