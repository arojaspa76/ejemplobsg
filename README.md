# Energy Stock Options Tracker (Streamlit)

Aplicación web en Python + Streamlit para seguir acciones y cadenas de opciones de:

- Gran Tierra Energy
- Ecopetrol
- GeoPark
- Frontera Energy

## Enfoque de arquitectura

Se implementa una estructura liviana tipo "clean architecture":

- `config`: configuración y catálogo de compañías.
- `domain`: modelos y contrato del proveedor de datos (patrón Strategy mediante `Protocol`).
- `infrastructure`: implementación concreta con `yfinance`.
- `application`: caso de uso / servicio de orquestación (`TrackerService`) y factory method.
- `ui`: capa de presentación con Streamlit.

Patrones usados:

- Strategy: `MarketDataProvider` permite cambiar fuente de datos sin tocar UI.
- Dependency inversion: `TrackerService` depende de la abstracción del proveedor.
- Factory method: `TrackerService.build_default()` crea implementación por defecto.

## Estructura de carpetas

```text
.
|-- app.py
|-- .github/
|   `-- workflows/
|       |-- ci.yml
|       `-- cd-multicloud.yml
|-- docs/
|   |-- worklog.md
|   `-- cicd_multicloud.md
|-- ops/
|   `-- Dockerfile
|-- requirements.txt
|-- src/
|   `-- stock_options_tracker/
|       |-- application/
|       |   `-- tracker_service.py
|       |-- config/
|       |   `-- settings.py
|       |-- domain/
|       |   `-- models.py
|       |-- infrastructure/
|       |   `-- yfinance_provider.py
|       `-- ui/
|           `-- dashboard.py
`-- tests/
    |-- conftest.py
    `-- test_tracker_service.py
```

## Requisitos

- Python 3.12

## Instalación

```bash
py -3.12 -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Ejecución

```bash
streamlit run app.py
```

## Docker

```bash
docker build -f ops/Dockerfile -t stock-options-tracker:local .
docker run -p 8501:8501 stock-options-tracker:local
```

## CI/CD

Este proyecto incluye dos workflows:

- `CI`: `.github/workflows/ci.yml`
- `CD Multi-Cloud`: `.github/workflows/cd-multicloud.yml`

La guía detallada de configuración de secrets está en:

- `docs/cicd_multicloud.md`
- `docs/worklog.md`

## Variables de entorno

- `.env`: configuración local (no versionado).
- `.env.example`: plantilla para compartir por GitHub.

Variables soportadas:

- `APP_PAGE_TITLE`
- `APP_TITLE`
- `DEFAULT_LANGUAGE` (`en` o `es`)
- `CACHE_TTL_SECONDS`
- `OPTIONS_TABLE_HEIGHT`
- `HISTORY_WINDOW_ROWS`

## Notas sobre listados

- La app está enfocada en tickers de NYSE/NYSE American para GTE, EC y GPRK.
- Para Frontera Energy se usa `FEC.TO` (TSX) porque no se encontró listing NYSE.
