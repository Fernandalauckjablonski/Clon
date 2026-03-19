from database import criar_tabela, salvar_swipe
import json
from datetime import datetime
from fastapi import FastAPI
from pydantic import BaseModel
from model import predict_from_sensors
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

criar_tabela() 
 # cria tabela quando o servidor inicia
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],     # liberar tudo
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class SensorData(BaseModel):
    touch: list
    accel: list

@app.get("/")
def home():
    return {"status": "BeCAPTCHA server online"}

import json

ULTIMO_SWIPE = "ultimo_swipe.json"

@app.post("/classificar")
def classificar(data: dict):
    touch = data.get("touch", [])
    accel = data.get("accel", [])

    # salvar último swipe (para dashboard)
    with open(ULTIMO_SWIPE, "w") as f:
        json.dump({"touch": touch, "accel": accel}, f)

    # classificar
    resultado = predict_from_sensors(touch, accel)

    # salvar no banco
    salvar_swipe(
        timestamp=datetime.now().isoformat(),
        touch=json.dumps(touch),
        accel=json.dumps(accel),
        resultado=str(resultado)
    )

    return {"resultado": resultado}

@app.get("/ultimo")
def get_ultimo():
    try:
        with open(ULTIMO_SWIPE, "r") as f:
            return json.load(f)
    except:
        return {"touch": [], "accel": []}

from fastapi.responses import HTMLResponse

@app.get("/dashboard")
def dashboard():
    with open("web/dashboard.html", "r") as f:
        return HTMLResponse(f.read())
