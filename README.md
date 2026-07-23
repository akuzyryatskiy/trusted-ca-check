# trusted-ca-check

Tiny Flask app for the apps-api e2e smoke `test_trusted_ca_smoke.py`.

- `GET /` — health, returns `{"status": "ok"}`
- `GET /check-tls?url=<https url>` — does an outbound `requests.get(url)` and
  returns `{"success": true, ...}` when the TLS chain verifies, or
  `{"success": false, "error": "ssl: ..."}` on a verification failure.

Deployed as a `python` / `flask` app with `russian_trusted_ca=true`, the image
bakes the Mincifry certs into the system store and points `REQUESTS_CA_BUNDLE`
at it, so a request to a Russian-Trusted-CA-signed host (roskazna.gov.ru)
succeeds only when the certs are present.
