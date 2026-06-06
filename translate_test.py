import requests, uuid, os

KEY = os.environ.get("AZURE_TRANSLATOR_KEY")
LOCATION = os.environ.get("AZURE_TRANSLATOR_REGION", "centralindia")
ENDPOINT = "https://api.cognitive.microsofttranslator.com"

def translate(text, target_langs=["hi", "fr", "bn"]):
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

# Test it
results = translate("Hey Everyone today we are microsoft azure event")
for t in results[0]["translations"]:
    print(f"{t['to'].upper()}: {t['text']}")
