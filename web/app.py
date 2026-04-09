from flask import Flask, render_template, request
import requests

app = Flask(__name__)

@app.route("/")
def home():
    return render_template("home.html")

@app.route("/scan", methods=["GET"])
def scan_page():
    return render_template("scan.html")

@app.route("/scan", methods=["POST"])
def scan():

    url = request.form.get("url")

    html_content = None
    error = None

    try:
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            html_content = response.text[:3000]
        else:
            error = f"HTTP {response.status_code}"

    except:
        error = "Site inaccessible"

    return render_template("result.html", url=url, html=html_content, error=error)

if __name__ == "__main__":
    app.run(debug=True)