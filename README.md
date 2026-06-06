# Universal Translator

A web app that translates text into 137+ languages using Microsoft Azure AI Translator API, built with Python Flask.

![Python](https://img.shields.io/badge/Python-3.10+-blue) ![Flask](https://img.shields.io/badge/Flask-3.x-green) ![Azure](https://img.shields.io/badge/Azure-Cognitive%20Services-0078D4)

---

## Features

- Translate any text into 137+ languages simultaneously
- Search and filter languages instantly
- Select All / Clear All language shortcuts
- Copy translated text with one click
- RTL (right-to-left) support for Arabic, Hebrew, Urdu, etc.
- Shows both English name and native script for each language
- Powered by Microsoft Azure AI Translator API

---

## Project Structure

```
universal-translator/
├── app.py                  # Flask backend + Azure API integration
├── translate_test.py       # Standalone test script
├── requirements.txt        # Python dependencies
├── Procfile                # Render deployment config
├── templates/
│   └── index.html          # Frontend UI
└── .gitignore
```

---

## Getting Started

### Prerequisites

- Python 3.10+
- A [Microsoft Azure](https://portal.azure.com) account with a Translator resource

### 1. Clone the repo

```bash
git clone https://github.com/YOUR_USERNAME/universal-translator.git
cd universal-translator
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Add your Azure API key

Open `app.py` and replace the values:

```python
KEY      = "your-azure-api-key"
LOCATION = "your-azure-region"   # e.g. centralindia, eastus
```

### 4. Run locally

```bash
python app.py
```

Open your browser at **http://localhost:5000**

---

## Deployment (Render)

1. Push this repo to GitHub
2. Go to [render.com](https://render.com) → **New → Web Service**
3. Connect your GitHub repo and fill in:

| Field | Value |
|---|---|
| Runtime | `Python 3` |
| Build Command | `pip install -r requirements.txt` |
| Start Command | `gunicorn app:app` |

4. Click **Deploy** — you'll get a live public URL.

---

## How It Works

```
User types text
      ↓
Flask backend receives POST /translate
      ↓
Calls Azure Cognitive Services Translator API
      ↓
Returns translations for all selected languages
      ↓
Frontend renders result cards with native script
```

The list of supported languages is fetched live from Azure's `/languages` endpoint, so new languages are picked up automatically as Microsoft adds them.

---

## API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| `GET` | `/` | Serves the frontend UI |
| `POST` | `/translate` | Translates text into selected languages |

### POST `/translate`

**Request body:**
```json
{
  "text": "Hello, how are you?",
  "langs": ["hi", "fr", "es", "de"]
}
```

**Response:**
```json
{
  "translations": [
    { "code": "hi", "name": "Hindi", "nativeName": "हिन्दी", "dir": "ltr", "text": "नमस्ते, आप कैसे हैं?" },
    { "code": "fr", "name": "French", "nativeName": "Français", "dir": "ltr", "text": "Bonjour, comment allez-vous?" }
  ]
}
```

---

## Dependencies

| Package | Purpose |
|---|---|
| `flask` | Web framework |
| `requests` | HTTP calls to Azure API |
| `gunicorn` | Production WSGI server |

---

## License

MIT
