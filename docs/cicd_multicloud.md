# CI/CD Multi-Cloud (guia paso a paso, nivel principiante)

Este proyecto incluye dos workflows:

- `CI`: `.github/workflows/ci.yml`
- `CD Multi-Cloud`: `.github/workflows/cd-multicloud.yml`

## 1) Que hace cada workflow

- `CI`
  - Instala dependencias con Python 3.12.
  - Ejecuta pruebas unitarias.
  - Hace un smoke test de import (`app.py`).
- `CD Multi-Cloud`
  - Se ejecuta manualmente (`Run workflow`).
  - Te deja elegir una nube: `azure`, `aws` o `gcp`.
  - Construye imagen Docker con `ops/Dockerfile`.
  - Publica imagen y despliega la app.

## 2) Donde crear los secrets en GitHub

1. Entra a tu repositorio en GitHub.
2. Clic en `Settings`.
3. Clic en `Secrets and variables`.
4. Clic en `Actions`.
5. Clic en `New repository secret`.
6. Pega nombre y valor.
7. Clic en `Add secret`.

Haz esto para cada secret.

## 3) Azure: secrets y como conseguirlos

### Secrets requeridos

- `AZURE_CREDENTIALS`
- `AZURE_CONTAINER_REGISTRY`
- `AZURE_CONTAINER_REGISTRY_USERNAME`
- `AZURE_CONTAINER_REGISTRY_PASSWORD`
- `AZURE_RESOURCE_GROUP`
- `AZURE_WEBAPP_NAME`

### Paso a paso

1. En Azure Portal abre `Cloud Shell`.
2. Crea un Service Principal:
```bash
az ad sp create-for-rbac \
  --name "github-actions-stock-options" \
  --role contributor \
  --scopes /subscriptions/<SUBSCRIPTION_ID> \
  --sdk-auth
```
3. Copia el JSON completo y guardalo como `AZURE_CREDENTIALS`.
4. En tu `Container Registry` (ACR), copia:
   - Login server -> `AZURE_CONTAINER_REGISTRY`
   - Access keys / username -> `AZURE_CONTAINER_REGISTRY_USERNAME`
   - Access keys / password -> `AZURE_CONTAINER_REGISTRY_PASSWORD`
5. En tu `Web App` copia:
   - Resource group -> `AZURE_RESOURCE_GROUP`
   - Web app name -> `AZURE_WEBAPP_NAME`

## 4) AWS: secrets y como conseguirlos

### Secrets requeridos

- `AWS_ACCESS_KEY_ID`
- `AWS_SECRET_ACCESS_KEY`
- `AWS_REGION`
- `AWS_ECR_REPOSITORY`
- `AWS_APP_RUNNER_SERVICE_ARN`
- `AWS_APP_RUNNER_ECR_ACCESS_ROLE_ARN`

### Paso a paso

1. En AWS Console abre `IAM`.
2. Crea usuario para CI/CD (acceso programático).
3. Asigna permisos para ECR + App Runner (y pass-role si aplica).
4. Guarda:
   - Access key ID -> `AWS_ACCESS_KEY_ID`
   - Secret access key -> `AWS_SECRET_ACCESS_KEY`
5. En ECR crea/usa un repositorio:
   - Nombre del repo -> `AWS_ECR_REPOSITORY`
6. En App Runner abre tu servicio:
   - Service ARN -> `AWS_APP_RUNNER_SERVICE_ARN`
7. Obtén el rol que App Runner usa para leer ECR privado:
   - Role ARN -> `AWS_APP_RUNNER_ECR_ACCESS_ROLE_ARN`
8. Define la región (ejemplo `us-east-1`) -> `AWS_REGION`

## 5) GCP: secrets y como conseguirlos

### Secrets requeridos

- `GCP_SA_KEY`
- `GCP_PROJECT_ID`
- `GCP_GAR_REGION`
- `GCP_GAR_REPOSITORY`
- `GCP_CLOUD_RUN_SERVICE`
- `GCP_CLOUD_RUN_REGION`

### Paso a paso

1. En Google Cloud Console abre `IAM & Admin` -> `Service Accounts`.
2. Crea una service account para GitHub Actions.
3. Asigna roles:
   - Artifact Registry Writer
   - Cloud Run Admin
   - Service Account User
4. Crea una Key tipo JSON y descárgala.
5. Copia todo el contenido JSON en `GCP_SA_KEY`.
6. En Artifact Registry:
   - Region -> `GCP_GAR_REGION`
   - Nombre repo -> `GCP_GAR_REPOSITORY`
7. En Cloud Run:
   - Nombre servicio -> `GCP_CLOUD_RUN_SERVICE`
   - Región -> `GCP_CLOUD_RUN_REGION`
8. En el proyecto:
   - Project ID -> `GCP_PROJECT_ID`

## 6) Como correr deploy manual

1. Ve a `Actions`.
2. Abre `CD Multi-Cloud`.
3. Clic en `Run workflow`.
4. Elige `cloud` (`azure`, `aws`, `gcp`).
5. (Opcional) escribe `image_tag`.
6. Clic en `Run workflow`.

## 7) Checklist final rapido

- Secrets cargados con nombres exactos.
- Repositorio de contenedores existe.
- Servicio destino existe (Web App, App Runner, Cloud Run).
- Identidad usada por CI/CD tiene permisos.

