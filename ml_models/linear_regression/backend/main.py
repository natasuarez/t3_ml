from pathlib import Path
import joblib
import numpy as np
from fastapi import FastAPI, HTTPException, Query
from pydantic import BaseModel, Field
from sklearn.linear_model import LinearRegression

app = FastAPI(title="API de Predicción de Precios de Viviendas")

BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "linear_model.joblib"


def _cargar_o_entrenar_modelo():
    for ruta in (MODEL_PATH, BASE_DIR / "linear_model.joblib"):
        if ruta.exists():
            try:
                return joblib.load(ruta)
            except Exception:
                pass

    X_train = np.array([[20.0], [45.0], [70.0], [100.0], [150.0]])
    y_train = np.array([
        80_000_000.0,
        180_000_000.0,
        280_000_000.0,
        400_000_000.0,
        600_000_000.0,
    ])
    modelo = LinearRegression().fit(X_train, y_train)
    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(modelo, MODEL_PATH)
    return modelo


model = _cargar_o_entrenar_modelo()


class ViviendaInput(BaseModel):
    m2: float = Field(..., gt=0, description="Superficie de la vivienda en m2")


@app.get("/")
def health_check():
    return {
        "status": "OK",
        "message": "API de Predicción de Precios de Viviendas está en funcionamiento.",
        "model_loaded": model is not None,
    }


@app.get("/predict")
def predict_get(m2: float = Query(..., gt=0, description="Superficie en m2")):
    if model is None:
        raise HTTPException(status_code=500, detail="Modelo no cargado")

    prediccion = float(model.predict(np.array([[m2]]))[0])
    return {
        "m2": m2,
        "precio_estimado": round(prediccion, 2),
        "moneda": "COP",
    }


@app.post("/predict")
def predict_post(datos: ViviendaInput):
    if model is None:
        raise HTTPException(status_code=500, detail="Modelo no cargado")

    prediccion = float(model.predict(np.array([[datos.m2]]))[0])
    return {
        "m2": datos.m2,
        "precio_estimado": round(prediccion, 2),
        "moneda": "COP",
    }