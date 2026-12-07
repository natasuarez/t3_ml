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

    # Respaldo si el archivo .joblib no está presente en el entorno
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