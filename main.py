import os

import requests
from flask import Flask, jsonify, request

app = Flask(__name__)

# Default target signed by the Russian Trusted Sub CA (Минцифры).
# Pass ?url= to test another CA, e.g. https://ct.tlscc.ru for TCI ECDSA.
DEFAULT_TARGET = "https://roskazna.gov.ru"


@app.get("/")
def health():
    return jsonify(status="ok")


@app.get("/check-tls")
def check_tls():
    """Do an outbound HTTPS GET and report whether the TLS chain verified"""
    target = request.args.get("url", DEFAULT_TARGET)
    ca_bundle = os.environ.get("REQUESTS_CA_BUNDLE")

    try:
        resp = requests.get(target, timeout=15)
        return jsonify(
            success=True,
            target=target,
            status_code=resp.status_code,
            ca_bundle=ca_bundle,
        )
    except requests.exceptions.SSLError as exc:
        return jsonify(success=False, target=target, ca_bundle=ca_bundle, error=f"ssl: {exc}")
    except requests.exceptions.RequestException as exc:
        return jsonify(success=False, target=target, ca_bundle=ca_bundle, error=str(exc))
