import os
import hmac
import hashlib
import json
from urllib.parse import parse_qsl
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

app = FastAPI(title="BLACK MARKET API")import os
import hmac
import hashlib
import json
from urllib.parse import parse_qsl
from datetime import datetime, timezone
from pathlib import Path

from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, Header
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse

load_dotenv()

BOT_TOKEN = os.getenv("BOT_TOKEN")

app = FastAPI(title="BLACK MARKET API")

app.add_middleware(
CORSMiddleware,
allow_origins=[""],
allow_credentials=False,
allow_methods=[""],
allow_headers=["*"],
)

def verify_telegram_data(init_data: str):
if not BOT_TOKEN:
raise HTTPException(
status_code=500,
detail="BOT_TOKEN не настроен"
)

data = dict(parse_qsl(init_data, keep_blank_values=True))
received_hash = data.pop("hash", None)

if not received_hash:
    raise HTTPException(status_code=401, detail="Нет hash")

try:
    auth_date = int(data.get("auth_date", "0"))
except ValueError:
    raise HTTPException(status_code=401, detail="Неверная дата")

now = datetime.now(timezone.utc).timestamp()

if not auth_date or now - auth_date > 86400 or auth_date > now + 60:
    raise HTTPException(status_code=401, detail="Данные устарели")

data_check_string = "\n".join(
    f"{key}={value}" for key, value in sorted(data.items())
)

secret_key = hmac.new(
    b"WebAppData",
    BOT_TOKEN.encode(),
    hashlib.sha256
).digest()

calculated_hash = hmac.new(
    secret_key,
    data_check_string.encode(),
    hashlib.sha256
).hexdigest()

if not hmac.compare_digest(calculated_hash, received_hash):
    raise HTTPException(status_code=401, detail="Неверная подпись")

user_data = json.loads(data.get("user", "{}"))
return user_data
@app.get("/")
def home():
return FileResponse(
str(Path(file).parent / "index.html")
)

@app.get("/health")
def health():
return {"status": "ok"}

@app.post("/auth/telegram")
def telegram_auth(
x_telegram_init_data: str = Header(default=None)
):
if not x_telegram_init_data:
raise HTTPException(
status_code=400,
detail="Нет данных Telegram"
)

user = verify_telegram_data(x_telegram_init_data)

return {
    "status": "authenticated",
    "user": user
}

app.add_middleware(
CORSMiddleware,
allow_origins=[""],
allow_credentials=False,
allow_methods=[""],
allow_headers=["*"],
)

def verify_telegram_data(init_data: str):
if not BOT_TOKEN:
raise HTTPException(
status_code=500,
detail="BOT_TOKEN не настроен"
)

data = dict(parse_qsl(init_data, keep_blank_values=True))
received_hash = data.pop("hash", None)

if not received_hash:
    raise HTTPException(status_code=401, detail="Нет hash")

try:
    auth_date = int(data.get("auth_date", "0"))
except ValueError:
    raise HTTPException(status_code=401, detail="Неверная дата")

now = datetime.now(timezone.utc).timestamp()

if not auth_date or now - auth_date > 86400 or auth_date > now + 60:
    raise HTTPException(status_code=401, detail="Данные устарели")

data_check_string = "\n".join(
    f"{key}={value}" for key, value in sorted(data.items())
)

secret_key = hmac.new(
    b"WebAppData",
    BOT_TOKEN.encode(),
    hashlib.sha256
).digest()

calculated_hash = hmac.new(
    secret_key,
    data_check_string.encode(),
    hashlib.sha256
).hexdigest()

if not hmac.compare_digest(calculated_hash, received_hash):
    raise HTTPException(status_code=401, detail="Неверная подпись")

user_data = json.loads(data.get("user", "{}"))
return user_data
@app.get("/")
def home():
return FileResponse(
str(Path(file).parent / "index.html")
)

@app.get("/health")
def health():
return {"status": "ok"}

@app.post("/auth/telegram")
def telegram_auth(
x_telegram_init_data: str = Header(default=None)
):
if not x_telegram_init_data:
raise HTTPException(
status_code=400,
detail="Нет данных Telegram"
)

user = verify_telegram_data(x_telegram_init_data)

return {
    "status": "authenticated",
    "user": user
}
