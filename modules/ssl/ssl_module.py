import ssl
import socket
from datetime import datetime

def run(url: str) -> dict:
    print("[SSL] Analyse du certificat...")

    try:
        hostname = url.replace("https://", "").replace("http://", "").split("/")[0]

        context = ssl.create_default_context()

        with socket.create_connection((hostname, 443), timeout=5) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                cert = ssock.getpeercert()

        issuer = dict(x[0] for x in cert['issuer'])
        subject = dict(x[0] for x in cert['subject'])

        expiration_date = datetime.strptime(cert['notAfter'], "%b %d %H:%M:%S %Y %Z")
        now = datetime.utcnow()

        # 🔥 analyse
        valid = expiration_date > now

        score = 0
        total = 3

        if valid:
            score += 1

        if subject.get("commonName"):
            score += 1

        if issuer.get("organizationName"):
            score += 1

        grade = round((score / total) * 100)

        return {
            "score": grade,
            "details": {
                "common_name": {
                    "value": subject.get("commonName"),
                    "status": "OK" if subject.get("commonName") else "WEAK",
                    "recommendation": "Le certificat doit avoir un Common Name"
                },
                "issuer": {
                    "value": issuer.get("organizationName"),
                    "status": "OK" if issuer.get("organizationName") else "WEAK",
                    "recommendation": "Certificat doit être émis par une autorité valide"
                },
                "expiration_date": {
                    "value": expiration_date.strftime("%Y-%m-%d"),
                    "status": "OK" if valid else "EXPIRED",
                    "recommendation": "Renouveler le certificat avant expiration"
                }
            }
        }

    except Exception as e:
        return {"error": str(e)}