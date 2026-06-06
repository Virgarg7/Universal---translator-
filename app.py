from flask import Flask, request, jsonify, render_template
import requests, uuid, os

app = Flask(__name__)

KEY = os.environ.get("AZURE_TRANSLATOR_KEY")
LOCATION = os.environ.get("AZURE_TRANSLATOR_REGION", "centralindia")
ENDPOINT = "https://api.cognitive.microsofttranslator.com"


def get_all_languages():
    url = f"{ENDPOINT}/languages?api-version=3.0&scope=translation"
    response = requests.get(url)
    data = response.json()
    return {
        code: {"name": info["name"], "nativeName": info["nativeName"], "dir": info.get("dir", "ltr")}
        for code, info in sorted(data["translation"].items(), key=lambda x: x[1]["name"])
    }


def translate(text, target_langs):
    url = f"{ENDPOINT}/translate?api-version=3.0"
    params = [("to", lang) for lang in target_langs]
    headers = {
        "Ocp-Apim-Subscription-Key": KEY,
        "Ocp-Apim-Subscription-Region": LOCATION,
        "Content-Type": "application/json",
        "X-ClientTraceId": str(uuid.uuid4())
    }
    body = [{"text": text}]
    response = requests.post(url, params=params, headers=headers, json=body)
    return response.json()


@app.route("/")
def index():
    languages = get_all_languages()
    return render_template("index.html", languages=languages)


@app.route("/translate", methods=["POST"])
def translate_api():
    data = request.get_json()
    text = data.get("text", "").strip()
    target_langs = data.get("langs", [])

    if not text:
        return jsonify({"error": "No text provided"}), 400
    if not target_langs:
        return jsonify({"error": "No languages selected"}), 400

    result = translate(text, target_langs)
    languages = get_all_languages()
    translations = [
        {
            "code": t["to"],
            "name": languages.get(t["to"], {}).get("name", t["to"]),
            "nativeName": languages.get(t["to"], {}).get("nativeName", t["to"]),
            "dir": languages.get(t["to"], {}).get("dir", "ltr"),
            "text": t["text"]
        }
        for t in result[0]["translations"]
    ]
    return jsonify({"translations": translations})


if __name__ == "__main__":
    app.run(debug=True, port=5000)
