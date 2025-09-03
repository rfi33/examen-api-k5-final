from fastapi import FastAPI
from pydantic import BaseModel
from starlette.responses import JSONResponse
from typing import List

app = FastAPI()

@app.get("/ping")
def ping():
    return "pong"

class InformationVoiture(BaseModel):
    id: str
    brand: str
    model: str
    characteristics: object
    max_speed: str
    max_fuel_capacity: str

event_store: List[InformationVoiture]= []

def model_voiture():
    return [event.model_dump() for event in event_store]

@app.post("cars")
def creation_voiture(models: List[InformationVoiture]):
    event_store.extend(models)
    return JSONResponse(
            content={
                "message": "creation avec succes",
                "event": model_voiture()
            },
            status_code=201
        )

@app.get("cars")
def tout_voiture():
    return JSONResponse(
        content={
            "message": "voici la liste des voitures",
            "event": model_voiture()
        },
        status_code=200
    )

@app.get("cars/{id}")
def id_du_voiture(idVoiture: str,models: List[InformationVoiture]):
    for voiture in models:
        if voiture["id"] == idVoiture:
            return JSONResponse(
                content={"event": voiture},
                status_code=200
            )
        return JSONResponse(
            content={
                "error": "not found id"
            },
            status_code=404
        )