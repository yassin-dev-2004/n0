import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("PAGESPEED_API_KEY")

def run(url: str) -> dict:
    print("[PAGESPEED] Analyse performance...")

    try:
        api_url = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed"

        params = {
            "url": url,
            "key": API_KEY,
            "strategy": "mobile"
        }

        response = requests.get(api_url, params=params)
        data = response.json()

        # 🔥 DEBUG (temporaire)
        print("DEBUG PAGESPEED:", data)

        # 🔥 Vérification API
        if "lighthouseResult" not in data:
            return {
                "error": data.get("error", "API response invalide")
            }

        lighthouse = data["lighthouseResult"]
        score = lighthouse["categories"]["performance"]["score"] * 100

        audits = lighthouse["audits"]

        return {
            "score": int(score),
            "details": {
                "LCP": audits["largest-contentful-paint"]["displayValue"],
                "CLS": audits["cumulative-layout-shift"]["displayValue"],
                "FCP": audits["first-contentful-paint"]["displayValue"],
                "Speed Index": audits["speed-index"]["displayValue"]
            }
        }

    except Exception as e:
        return {"error": str(e)}