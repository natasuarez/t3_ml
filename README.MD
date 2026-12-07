# 🧠 `t3_ml` — Sistema de Machine Learning, Visión Artificial y Asistente Conversacional

> **Proyecto académico de Inteligencia Artificial y Desarrollo Web** que integra predicción mediante Regresión Lineal (FastAPI + Django), detección de rostros en tiempo real (OpenCV en local y MediaPipe Tasks Vision en web) y un módulo de Chatbot, con despliegues activos en **Railway** y **Vercel**.

[![Frontend](https://img.shields.io/badge/Frontend-Railway-0B0D0E?style=for-the-badge&logo=railway&logoColor=white)](https://t3ml-rlfrontend.up.railway.app)
[![Backend](https://img.shields.io/badge/Backend-Railway-0B0D0E?style=for-the-badge&logo=fastapi&logoColor=white)](https://t3ml-rlbackend.up.railway.app)
[![Computer Vision](https://img.shields.io/badge/Computer%20Vision-Vercel-000000?style=for-the-badge&logo=vercel&logoColor=white)](https://t3ml-computervision-git-main-natasuarezxx-5873s-projects.vercel.app)

---

## 🌐 Despliegues en Producción

| Servicio / Módulo | Tecnología Principal | Plataforma | URL en Vivo |
| :--- | :--- | :--- | :--- |
| **Frontend (Tasador Web)** | Django + Bootstrap + Docker | Railway | https://t3ml-rlfrontend.up.railway.app/ |
| **Backend (API de Predicción)** | Python + FastAPI + Scikit-learn | Railway | https://t3ml-rlbackend.up.railway.app/ |
| **Visión Artificial (Detección Facial)** | HTML5 + JS + MediaPipe Tasks Vision | Vercel | https://t3ml-computervision-git-main-natasuarezxx-5873s-projects.vercel.app |

---

## 🏗️ Arquitectura General

```text
                        ┌────────────────────────────────────┐
                        │   Frontend Web (Django / Railway)  │
                        │   t3ml-rlfrontend.up.railway.app   │
                        └─────────────────┬──────────────────┘
                                          │ HTTP / JSON
                                          ▼
┌────────────────────┐     ┌────────────────────────────────────┐
│  data_load/        │     │   Backend API (FastAPI / Railway)  │
│  Preprocesamiento  │────►│   t3ml-rlbackend.up.railway.app   │
└────────────────────┘     └────────────────────────────────────┘
                                          ▲
┌────────────────────┐                    │
│  ml_models/chabot/ │                    │
│  bot.ipynb + .env  │                    │
└────────────────────┘                    │
                                          │
┌─────────────────────────────────────────┴────────────────────────┐
│  ml_models/computer_vision/                                      │
│  ├── Web (Vercel): index.html (Cámara + Canvas + MediaPipe)      │
│  └── Local (Jupyter): main.ipynb + haarcascade + rostros.webp    │
└──────────────────────────────────────────────────────────────────┘
ESTRUCTURA 

t3_ml/
├── .gitignore
├── README.md
├── data_load/                          # Carga, exploración y limpieza inicial de datasets
└── ml_models/
    ├── chabot/                         # Módulo de Chatbot y experimentación en notebook
    │   ├── .env                        # Variables de entorno locales (no subir a Git)
    │   └── bot.ipynb
    ├── computer_vision/                # Detección de rostros (entorno local y web)
    │   ├── haarcascade_frontalface_default.xml
    │   ├── index.html                  # App web con cámara y detección en navegador
    │   ├── main.ipynb                  # Teoría de Computer Vision + práctica con OpenCV
    │   └── rostros.webp                # Imagen de prueba para detección en imagen
    └── linear_regression/              # Pipeline de estimación con Regresión Lineal
        ├── backend/                    # API REST del modelo entrenado
        └── frontend/                   # Aplicación web en Django
            ├── config/
            ├── tasador/
            ├── Dockerfile
            ├── manage.py
            └── requirements.txt


⚙️ Módulos y Funcionalidades
Regresión Lineal — Tasador de Viviendas (ml_models/linear_regression/)

Backend (FastAPI + Scikit-learn): Expone el estado del servicio (GET /) y la estimación de precios a partir del área en metros cuadrados (GET /predict y POST /predict), cargando el modelo serializado con joblib (linear_model.joblib).

Frontend (Django): Renderiza la interfaz web para ingresar el área (m²), normaliza entradas con coma o punto decimal, consume la API de predicción y formatea los resultados en pesos colombianos (COP).

Visión Artificial — Detección Facial (ml_models/computer_vision/)

Entorno Web (MediaPipe Tasks Vision): Aplicación en index.html con acceso a cámara, renderizado en Canvas y detección facial en el navegador desplegada en Vercel.

Entorno Local (OpenCV + Jupyter): Notebook main.ipynb con fundamentos de visión por computador, detección mediante haarcascade_frontalface_default.xml y pruebas sobre rostros.webp.

Asistente Conversacional (ml_models/chabot/)

Experimentación y flujo del chatbot en bot.ipynb con configuración local mediante variables de entorno en .env.

Preparación de Datos (data_load/)

Scripts y notebooks para carga, exploración, limpieza y preprocesamiento inicial de conjuntos de datos.

