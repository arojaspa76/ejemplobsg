# Evidencia de trabajo (bitacora)

## 1) Inicializacion del proyecto

- Se inicializo Git desde el inicio del desarrollo para trazar todos los cambios.
- Se creo una arquitectura limpia para Streamlit con capas:
  - `config`
  - `domain`
  - `application`
  - `infrastructure`
  - `ui`

## 2) Desarrollo de la aplicacion

- Se implemento una app Streamlit para seguimiento de:
  - Gran Tierra Energy (`GTE`, NYSE American)
  - Ecopetrol (`EC`, NYSE)
  - GeoPark (`GPRK`, NYSE)
  - Frontera Energy (`FEC.TO`, TSX, con nota explicita al no tener NYSE)
- Se agrego i18n basico (`en`, `es`) en la UI.
- Se agrego cacheo de datos para reducir llamadas y mantener la app ligera.
- Se incorporaron pruebas unitarias de capa de aplicacion (`TrackerService`).

## 3) Entorno local Python

- Se creo entorno virtual local `.venv` con Python 3.12.
- Se instalaron dependencias dentro de `.venv`.
- Se agrego soporte de variables de entorno con `python-dotenv`.

## 4) Configuracion por variables de entorno

- Archivos creados:
  - `.env` (local, ignorado por Git)
  - `.env.example` (versionable)
- Variables configuradas:
  - `APP_PAGE_TITLE`
  - `APP_TITLE`
  - `DEFAULT_LANGUAGE`
  - `CACHE_TTL_SECONDS`
  - `OPTIONS_TABLE_HEIGHT`
  - `HISTORY_WINDOW_ROWS`

## 5) Smoke test local de Streamlit

Se ejecuto el siguiente comando para validar arranque:

```powershell
.\.venv\Scripts\python.exe -m streamlit run app.py --server.headless true --server.address 127.0.0.1 --server.port 8501
```

Resultado:

- Streamlit inicio correctamente y publico la URL local `http://127.0.0.1:8501`.
- El proceso se corto por timeout de la sesion automatizada, no por error de aplicacion.

## 6) Operacion de contenedor

- Se creo carpeta `ops/` para centralizar artefactos operativos de Docker.
- Se creo `ops/Dockerfile` con Python 3.12-slim.
- El build incluye actualizacion de `pip`, `setuptools` y `wheel`.

## 7) CI/CD multicloud

- CI:
  - `.github/workflows/ci.yml`
  - Ejecuta tests y smoke import en Python 3.12.
- CD:
  - `.github/workflows/cd-multicloud.yml`
  - Despliegue manual por `workflow_dispatch` seleccionando nube:
    - `azure`
    - `aws`
    - `gcp`

