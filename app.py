from fastapi import FastAPI, Form, Request
from fastapi.responses import RedirectResponse, HTMLResponse
from fastapi.templating import Jinja2Templates
import random, string, json, os

app = FastAPI()
templates = Jinja2Templates(directory="templates")

FILE = "urls.json"

if not os.path.exists(FILE):
    with open(FILE, "w") as f:
        json.dump({}, f)

def load_data():
    with open(FILE, "r") as f:
        return json.load(f)

def save_data(data):
    with open(FILE, "w") as f:
        json.dump(data, f, indent=4)

def generate_code():
    return ''.join(random.choices(string.ascii_letters + string.digits, k=6))

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    data = load_data()
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "history": data}
    )

@app.post("/shorten")
def shorten(url: str = Form(...)):
    if not url.startswith(("http://", "https://")):
        return {"error": "Invalid URL"}

    data = load_data()
    code = generate_code()

    while code in data:
        code = generate_code()

    data[code] = {"url": url, "clicks": 0}
    save_data(data)

    return RedirectResponse("/", status_code=303)

@app.get("/{code}")
def redirect_url(code: str):
    data = load_data()

    if code not in data:
        return {"error": "Short URL not found"}

    data[code]["clicks"] += 1
    save_data(data)

    return RedirectResponse(data[code]["url"])