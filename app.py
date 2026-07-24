from flask import Flask, render_template, request, jsonify
from bs4 import BeautifulSoup
import requests

app = Flask(__name__)

def analyze_website(url):

    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/138.0.0.0 Safari/537.36"
        )
    }

    response = requests.get(url, headers=headers, timeout=10)
    response_time = response.elapsed.total_seconds()

    soup = BeautifulSoup(response.text, "html.parser")

    title = soup.title.string if soup.title else "No title found"

    meta = soup.find("meta", attrs={"name": "description"})
    if meta:
        description = meta.get("content")
    else:
        description = "No meta description found"

    h1_tags = soup.find_all("h1")
    h1_list = [h1.get_text(strip=True) for h1 in h1_tags]
    h1_count = len(h1_tags)

    images = soup.find_all("img")
    missing_alt = sum(1 for img in images if img.get("alt") is None)

    word_count = len(soup.get_text().split())

    seo_score = 100

    if missing_alt > 0:
        seo_score -= min(missing_alt * 5, 20)

    if h1_count == 0:
        seo_score -= 20

    if description == "No meta description found":
        seo_score -= 20

    if word_count < 300:
        seo_score -= 20

    seo_score = max(seo_score, 0)

    return {
        "title": title,
        "description": description,
        "status": response.status_code,
        "response_time": response_time,
        "word_count": word_count,
        "h1_count": h1_count,
        "missing_alt": missing_alt,
        "h1_list": h1_list,
        "seo_score": seo_score
    }

@app.route("/")
def home():
    return render_template("index.html", error=None)


@app.route("/analyze", methods=["POST"])
def analyze():

    url = request.form["url"]

    try:
        data = analyze_website(url)

        return render_template(
            "index.html",
            **data
        )

    except Exception:
        return render_template(
            "index.html",
            error="Invalid URL or Website is unreachable."
        )

@app.route("/api/analyze", methods=["POST"])
def api_analyze():

    try:
        data = request.get_json()

        url = data["url"]

        result = analyze_website(url)

        return jsonify(result)

    except Exception:
        return jsonify({
            "error": "Invalid URL or Website is unreachable."
        }), 400


if __name__ == "__main__":
    app.run(debug=True)