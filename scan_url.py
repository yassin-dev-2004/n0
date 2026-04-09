import sys
from datetime import datetime

# Utils
from utils.validators_url import validate_url
from utils.generate_html import generate_html_report
from utils.generate_pdf import generate_pdf
from utils.generate_json import generate_json_report
from utils.paths import get_paths

# Modules
from modules.http.headers_module import run as run_http
from modules.ssl.ssl_module import run as run_ssl
from modules.pagespeed.pagespeed_module import run as run_pagespeed


modules = ["http", "ssl", "pagespeed"]


def calculate_global_score(results):
    scores = []

    for module in results.values():
        if isinstance(module, dict) and "score" in module:
            scores.append(module["score"])

    return int(sum(scores) / len(scores)) if scores else 0


def calculate_grade(score):
    if score >= 90:
        return "A+"
    elif score >= 80:
        return "A"
    elif score >= 70:
        return "B"
    elif score >= 60:
        return "C"
    else:
        return "D"


def main():

    if len(sys.argv) < 2:
        print("Usage: python scan_url.py <URL> [N0|N1]")
        sys.exit(1)

    url = sys.argv[1]
    mode = "N0"

    if len(sys.argv) == 3:
        mode = sys.argv[2].upper()

    if not validate_url(url):
        print("❌ URL invalide")
        sys.exit(1)

    print(f"✅ URL valide | Mode : {mode}")

    results = {}

    for module in modules:
        print(f"🔍 Exécution du module : {module}")

        try:
            if module == "http":
                results[module] = run_http(url)

            elif module == "ssl":
                results[module] = run_ssl(url)

            elif module == "pagespeed":
                results[module] = run_pagespeed(url)

        except Exception as e:
            results[module] = {"error": str(e)}

    # =========================
    # 🔥 ICI IMPORT BLUR (CORRECT)
    # =========================
    if mode == "N0":
        from utils.blur import blur_data   # 👈 IMPORT ICI
        results = blur_data(results)

    global_score = calculate_global_score(results)
    grade = calculate_grade(global_score)

    report_data = {
        "url": url,
        "results": results,
        "date": datetime.now().strftime("%d/%m/%Y %H:%M"),
        "score": global_score,
        "grade": grade,
        "mode": mode
    }

    html_path, pdf_path = get_paths()

    generate_json_report(report_data)
    generate_html_report(report_data, html_path)
    generate_pdf(html_path, pdf_path)

    print("\n📊 Score global :", global_score)
    print("🏆 Grade :", grade)
    print("✅ Scan terminé !")


if __name__ == "__main__":
    main()