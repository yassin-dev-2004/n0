import json
import os
from datetime import datetime


def generate_json_report(data):

    # 🔥 date format pro
    now = datetime.now()
    date_str = now.strftime("%Y%m%d%H%M")

    # 🔥 clean URL
    url = data["url"].replace("https://", "").replace("http://", "").replace("/", "")

    # 🔥 filename final
    filename = f"{date_str}-{url}.json"

    # 📁 dossier
    folder = f"reports/json/{now.strftime('%Y/%m/%d')}"
    os.makedirs(folder, exist_ok=True)

    path = os.path.join(folder, filename)

    # 💾 save
    with open(path, "w") as f:
        json.dump(data, f, indent=4)

    print(f"✅ JSON généré : {path}")