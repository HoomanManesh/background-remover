# HM Background Remover

A full-stack background removal web app. Upload any image and get a clean transparent PNG back instantly.

```
Browser UI  →  Flask (app.py)  →  Python engine (bg_engine.py)  →  image back to browser
```

## Tech stack
| Layer | Technology | Role |
|---|---|---|
| Frontend | HTML / CSS / JS | Drag & drop UI, live preview |
| Bridge | Flask (Python) | Serves UI, handles file upload/download |
| Engine | withoutbg | Background removal |

---

## Requirements
- Python 3.8+

Check with:
```bash
python --version
```

---

## Setup & run

```bash
# 1. Clone
git clone https://github.com/HoomanManesh/hm-background-remover.git
cd hm-background-remover

# 2. Create a virtual environment (recommended)
python -m venv venv

# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run
python app.py
```

Open **http://localhost:5000**

---

## Project structure

```
hm-background-remover/
├── static/
│   └── index.html     ← Frontend UI (drag & drop, preview, download)
├── uploads/           ← Temp folder for incoming images (auto-created)
├── outputs/           ← Temp folder for processed images (auto-created)
├── app.py             ← Flask server (thin bridge)
├── bg_engine.py       ← Background removal engine (your core logic)
├── requirements.txt
└── README.md
```

---

## How it works

1. User drags or selects an image in the browser
2. Browser sends it to `/api/remove-bg` via a POST request
3. Flask saves it temporarily and calls `bg_engine.py`
4. `bg_engine.py` runs your `withoutbg` code on it
5. The resulting PNG (with transparent background) is sent back to the browser
6. User sees a before/after preview and can download the result