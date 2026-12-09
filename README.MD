# 🧠 t3_ml — Plataforma Integral de Inteligencia Artificial, Machine Learning y Desarrollo Web

Proyecto académico de **Inteligencia Artificial y Desarrollo Web** que reúne múltiples soluciones de Machine Learning, Visión Artificial y Procesamiento de Lenguaje Natural en un mismo ecosistema modular, con servicios desplegados en producción en **Streamlit Community Cloud**, **Railway** y **Vercel**.

> **⚠️ Aviso Académico y Clínico:** El módulo de apoyo diagnóstico mediante Random Forest tiene fines estrictamente educativos y demostrativos. Sus predicciones y alertas clínicas no sustituyen la valoración, el criterio ni el diagnóstico definitivo de un profesional de la salud.

---

## 🌐 Despliegues en Producción

| Servicio / Módulo | Tecnología Principal | Plataforma | URL en Vivo |
| :--- | :--- | :--- | :--- |
| **Clasificador Clínico (Random Forest)** | Python + Streamlit + Scikit-learn + Plotly | Streamlit Cloud | [https://randomforestnata3494620.streamlit.app/](https://randomforestnata3494620.streamlit.app/) |
| **Frontend Web (Tasador de Viviendas)** | Django + Bootstrap + Docker | Railway | [https://t3ml-rlfrontend.up.railway.app/](https://t3ml-rlfrontend.up.railway.app/) |
| **Backend API (Regresión Lineal)** | Python + FastAPI + Scikit-learn + Joblib | Railway | [https://t3ml-rlbackend.up.railway.app/](https://t3ml-rlbackend.up.railway.app/) |
| **Visión Artificial (Detección Facial)** | HTML5 + JavaScript + MediaPipe Tasks Vision | Vercel | [https://t3ml-computervision.vercel.app/](https://t3ml-computervision.vercel.app/) |

---

## 🏗️ Arquitectura General del Sistema

```text
                        ┌──────────────────────────────────────────────┐
                        │  Clasificador Clínico (Random Forest)        │
                        │  Streamlit Cloud                             │
                        │  randomforestnata3494620.streamlit.app       │
                        └──────────────────────▲───────────────────────┘
                                               │
┌────────────────────┐  ┌──────────────────────┴───────────────────────┐
│  data_load/        │  │  ml_models/random_forest/                    │
│  Preprocesamiento  │──┤  Crear_dataset.py ─► Entrenar_modelo.py      │
│  y Limpieza        │  │  ─► models/*.joblib ─► Predecir_enfermedad.py│
└─────────┬──────────┘  └──────────────────────────────────────────────┘
          │
          ├─────────────► ┌────────────────────────────────────────────┐
          │               │  Backend API (Regresión Lineal / Railway)  │
          │               │  t3ml-rlbackend.up.railway.app             │
          │               └────────────────────▲───────────────────────┘
          │                                    │ HTTP / JSON
          │               ┌────────────────────┴───────────────────────┐
          │               │  Frontend Web (Django / Railway)           │
          │               │  t3ml-rlfrontend.up.railway.app            │
          │               └────────────────────────────────────────────┘
          │
          ├─────────────► ┌────────────────────────────────────────────┐
          │               │  ml_models/computer_vision/                │
          │               │  ├── Web (Vercel): index.html + MediaPipe  │
          │               │  └── Local: main.ipynb + OpenCV Haar       │
          │               └────────────────────────────────────────────┘
          │
          └─────────────► ┌────────────────────────────────────────────┐
                          │  ml_models/chabot/                         │
                          │  Asistente Conversacional (bot.ipynb)      │
                          └────────────────────────────────────────────┘

t3_ml/
├── .gitignore                              # Exclusión de .venv, .env, __pycache__ y archivos temporales
├── README.md                               # Documentación general del proyecto y enlaces en vivo
├── requirements.txt                        # Dependencias principales para el despliegue en Streamlit
├── data_load/                              # Carga, exploración, limpieza y preparación de datasets
└── ml_models/
    ├── chabot/                             # Módulo de Asistente Conversacional
    │   ├── .env                            # Variables de entorno locales (ignorado por Git)
    │   └── bot.ipynb                       # Flujo y experimentación del chatbot
    ├── computer_vision/                    # Detección de rostros (entorno local y web)
    │   ├── haarcascade_frontalface_default.xml
    │   ├── index.html                      # Aplicación web con cámara y Canvas (desplegada en Vercel)
    │   ├── main.ipynb                      # Fundamentos de Computer Vision y práctica con OpenCV
    │   └── rostros.webp                    # Imagen de prueba para detección facial estática
    ├── linear_regression/                  # Pipeline de estimación inmobiliaria con Regresión Lineal
    │   ├── backend/                        # API REST desarrollada con FastAPI
    │   │   ├── model/
    │   │   ├── Dockerfile
    │   │   ├── linear_model.joblib
    │   │   ├── main.py
    │   │   ├── requirements.txt
    │   │   └── train.py
    │   └── frontend/                       # Aplicación web cliente desarrollada en Django
    │       ├── config/
    │       ├── tasador/
    │       ├── Dockerfile
    │       ├── manage.py
    │       └── requirements.txt
    └── random_forest/                      # Sistema de apoyo diagnóstico con Random Forest
        ├── data/                           # Datasets generados y procesados para entrenamiento
        ├── models/                         # Modelos entrenados serializados (.joblib / .pkl)
        ├── Crear_dataset.py                # Generación y estructuración del conjunto de datos clínico
        ├── Entrenar_modelo.py              # Entrenamiento, validación y serialización del clasificador
        ├── Predecir_enfermedad.py          # Interfaz interactiva desplegada en Streamlit Cloud
        └── requirements.txt                # Dependencias específicas del módulo Random Forest

⚙️ Módulos y Funcionalidades
1. Clasificador Clínico y Apoyo Diagnóstico — Random Forest (ml_models/random_forest/)
Sistema interactivo desplegado en Streamlit Community Cloud que evalúa síntomas y variables clínicas para estimar probabilidades diagnósticas mediante un modelo Random Forest.

Generación y Entrenamiento (Crear_dataset.py y Entrenar_modelo.py): Construye el conjunto de datos de entrenamiento, ajusta el clasificador de bosques aleatorios y serializa el modelo entrenado dentro de models/.

Aplicación Interactiva (Predecir_enfermedad.py):

Captura variables clínicas y síntomas del paciente mediante controles interactivos en Streamlit.

Calcula la predicción principal y la distribución de probabilidades por patología (infarto, neumonía, gripe, ansiedad, gastroenteritis).

Visualiza los resultados mediante gráficos dinámicos con Plotly (st.plotly_chart).

Emite alertas clínicas contextualizadas según la severidad del resultado (por ejemplo, activación de alerta máxima ante sospecha de infarto o recomendación de radiografía de tórax ante sospecha de neumonía).

2. Tasador de Viviendas — Regresión Lineal (ml_models/linear_regression/)
Arquitectura desacoplada cliente-servidor que predice el valor comercial de una propiedad en función de su área construida.

Backend API (FastAPI + Scikit-learn):

Carga el modelo entrenado linear_model.joblib al iniciar el servicio.

Expone verificación de estado en GET / y predicción en GET /predict y POST /predict.

Documentación interactiva automática disponible vía Swagger UI (/docs) en t3ml-rlbackend.up.railway.app.

Frontend Web (Django + Bootstrap):

Interfaz responsiva desplegada en t3ml-rlfrontend.up.railway.app.

Valida y normaliza entradas numéricas (soportando tanto punto . como coma , decimal).

Consume el endpoint de FastAPI vía HTTP/JSON y formatea el valor estimado en pesos colombianos (COP).

3. Visión Artificial — Detección Facial (ml_models/computer_vision/)
Implementación dual para comparar el procesamiento de imágenes en navegador frente al procesamiento clásico en Python local.

Entorno Web (MediaPipe Tasks Vision): Aplicación ligera en index.html desplegada en t3ml-computervision.vercel.app que accede a la cámara web en tiempo real y dibuja las detecciones faciales sobre un elemento HTML5 <canvas>.

Entorno Local (OpenCV + Jupyter): Cuaderno main.ipynb con fundamentos teóricos de visión por computador y detección de rostros utilizando clasificadores en cascada (haarcascade_frontalface_default.xml) sobre imágenes de prueba (rostros.webp).

4. Asistente Conversacional (ml_models/chabot/)
Prototipo de asistente conversacional desarrollado en bot.ipynb, estructurado para integrar modelos de lenguaje y gestionar credenciales de API de forma segura mediante variables de entorno (.env).

5. Preparación y Preprocesamiento de Datos (data_load/)
Scripts y notebooks orientados a la ingestión, limpieza, exploración estadística y transformación inicial de los datos que alimentan los modelos supervisados del repositorio.

🛠️ Stack Tecnológico
Lenguajes: Python 3, JavaScript (ES6+), HTML5, CSS3

Machine Learning & Datos: Scikit-learn, Pandas, NumPy, Joblib

Visualización e Interfaces Web: Streamlit, Plotly, Django, Bootstrap

APIs y Backend: FastAPI, Uvicorn

Visión Artificial: OpenCV (cv2), MediaPipe Tasks Vision

Contenedores y Despliegue: Docker, Streamlit Community Cloud, Railway, Vercel, Git & GitHub
