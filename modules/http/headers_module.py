import requests

def run(url: str) -> dict:
    print("[HTTP] Analyse des headers...")

    try:
        response = requests.get(url, timeout=5)
        headers = response.headers
    except Exception as e:
        return {"error": str(e)}

    results = {}

    score = 0
    total = 6

    security_headers = {
        "Content-Security-Policy": {
            "check": lambda v: bool(v),
            "recommendation": "Définir une Content-Security-Policy pour éviter XSS"
        },
        "X-Frame-Options": {
            "check": lambda v: v in ["DENY", "SAMEORIGIN"],
            "recommendation": "Utiliser DENY ou SAMEORIGIN pour éviter clickjacking"
        },
        "Strict-Transport-Security": {
            "check": lambda v: bool(v),
            "recommendation": "Activer HSTS pour forcer HTTPS"
        },
        "X-Content-Type-Options": {
            "check": lambda v: v and v.lower() == "nosniff",
            "recommendation": "Ajouter nosniff pour éviter MIME sniffing"
        },
        "Referrer-Policy": {
            "check": lambda v: bool(v),
            "recommendation": "Définir une Referrer-Policy"
        },
        "Permissions-Policy": {
            "check": lambda v: bool(v),
            "recommendation": "Limiter les permissions navigateur"
        }
    }

    for header, config in security_headers.items():
        value = headers.get(header)

        if config["check"](value):
            status = "OK"
            score += 1
        else:
            status = "WEAK"

        results[header] = {
            "status": status,
            "value": value if value else "absent",
            "recommendation": config["recommendation"]
        }

    # Score global
    grade = round((score / total) * 100)

    return {
        "score": grade,
        "details": results
    }