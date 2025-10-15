# 🚀 Deployment Guide

Guía para deployar ETL Chunk Embedding en diferentes ambientes.

## 📦 Despliegue en GitHub

### 1. Crear repositorio

```bash
# Inicializar git si no está inicializado
git init

# Agregar todos los archivos
git add .

# Primer commit
git commit -m "feat: initial commit - ETL pipeline with Airflow and Qdrant"

# Agregar remote
git remote add origin https://github.com/facuvgaa/chun-embedding-to-qdrant.git

# Push
git branch -M main
git push -u origin main
```

### 2. Configurar GitHub Actions

Los workflows de CI/CD se ejecutarán automáticamente en cada push/PR.

Para ver los resultados:
- Ve a tu repo → Actions
- Verás los checks: Linting, Docker Build, Integration Tests

### 3. Configurar Secrets (opcional)

Si quieres auto-deploy a Docker Hub:

1. Ve a Settings → Secrets and variables → Actions
2. Agrega:
   - `DOCKERHUB_USERNAME`: tu usuario de Docker Hub
   - `DOCKERHUB_TOKEN`: token de acceso de Docker Hub

## 🐳 Despliegue en Servidor

### Opción 1: Docker Compose (Recomendado)

```bash
# En tu servidor
git clone https://github.com/facuvgaa/chun-embedding-to-qdrant.git
cd chun-embedding-to-qdrant

# Configurar URLs
nano dags/urls.txt

# Levantar servicios
docker compose up -d

# Ver logs
docker compose logs -f
```

### Opción 2: Kubernetes

```bash
# TODO: Agregar manifiestos de K8s
```

## ☁️ Despliegue en Cloud

### AWS

#### Opción A: EC2

```bash
# 1. Lanzar EC2 (Amazon Linux 2 o Ubuntu)
# 2. Instalar Docker
sudo yum install docker -y
sudo service docker start

# 3. Instalar Docker Compose
sudo curl -L "https://github.com/docker/compose/releases/latest/download/docker-compose-$(uname -s)-$(uname -m)" -o /usr/local/bin/docker-compose
sudo chmod +x /usr/local/bin/docker-compose

# 4. Clonar y ejecutar
git clone https://github.com/facuvgaa/chun-embedding-to-qdrant.git
cd chun-embedding-to-qdrant
docker compose up -d
```

#### Opción B: ECS (Elastic Container Service)

1. Crear task definitions para Airflow y Qdrant
2. Configurar ECS cluster
3. Definir servicios
4. Configurar ALB para exponer Airflow

### Google Cloud Platform

#### Cloud Run

```bash
# Build y push imagen
gcloud builds submit --tag gcr.io/PROJECT_ID/chunk-embedding-qdrant

# Deploy
gcloud run deploy chunk-embedding-qdrant \
  --image gcr.io/PROJECT_ID/chunk-embedding-qdrant \
  --platform managed \
  --region us-central1 \
  --allow-unauthenticated
```

### Azure

#### Azure Container Instances

```bash
# Login
az login

# Crear resource group
az group create --name etl-rg --location eastus

# Deploy
az container create \
  --resource-group etl-rg \
  --name chunk-embedding-qdrant \
  --image facuvgaa/chunk-embedding-qdrant:latest \
  --dns-name-label chunk-embedding-qdrant \
  --ports 8080 6333
```

## 🔐 Configuración de Producción

### 1. Variables de entorno

Crea un archivo `.env` (NO commitear):

```env
# Qdrant
QDRANT_URL=http://qdrant:6333
QDRANT_API_KEY=tu-api-key-segura-aqui
QDRANT_COLLECTION=embeddings_collection
VECTOR_SIZE=768

# Airflow
AIRFLOW__CORE__EXECUTOR=CeleryExecutor  # Para producción
AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=postgresql+psycopg2://user:pass@postgres:5432/airflow
AIRFLOW__WEBSERVER__SECRET_KEY=genera-una-key-secreta
```

### 2. Base de datos externa (PostgreSQL)

Reemplaza SQLite por PostgreSQL en producción:

```yaml
# docker-compose.yml
services:
  postgres:
    image: postgres:16
    environment:
      POSTGRES_USER: airflow
      POSTGRES_PASSWORD: airflow
      POSTGRES_DB: airflow
    volumes:
      - postgres_data:/var/lib/postgresql/data
  
  airflow:
    # ...
    environment:
      - AIRFLOW__DATABASE__SQL_ALCHEMY_CONN=postgresql+psycopg2://airflow:airflow@postgres:5432/airflow
```

### 3. Autenticación

Cambiar password de Airflow:

```bash
# Dentro del contenedor
airflow users create \
  --username admin \
  --password TU_PASSWORD_SEGURO \
  --firstname Admin \
  --lastname User \
  --role Admin \
  --email admin@example.com
```

### 4. HTTPS/SSL

Usar reverse proxy (nginx):

```nginx
server {
    listen 443 ssl;
    server_name airflow.tudominio.com;

    ssl_certificate /etc/letsencrypt/live/tudominio.com/fullchain.pem;
    ssl_certificate_key /etc/letsencrypt/live/tudominio.com/privkey.pem;

    location / {
        proxy_pass http://localhost:8080;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
    }
}
```

## 📊 Monitoreo

### Prometheus + Grafana

```yaml
# docker-compose.monitoring.yml
services:
  prometheus:
    image: prom/prometheus
    volumes:
      - ./prometheus.yml:/etc/prometheus/prometheus.yml
    ports:
      - 9090:9090

  grafana:
    image: grafana/grafana
    ports:
      - 3000:3000
```

### Logs centralizados

```bash
# ELK Stack o usar CloudWatch/Stackdriver
```

## 🔄 CI/CD Avanzado

### Auto-deploy a producción

Agregar al workflow `.github/workflows/ci.yml`:

```yaml
deploy:
  name: Deploy to Production
  runs-on: ubuntu-latest
  needs: integration-test
  if: github.ref == 'refs/heads/main'
  
  steps:
  - name: Deploy to server
    uses: appleboy/ssh-action@master
    with:
      host: ${{ secrets.SERVER_HOST }}
      username: ${{ secrets.SERVER_USER }}
      key: ${{ secrets.SSH_PRIVATE_KEY }}
      script: |
        cd /opt/chun-embedding-to-qdrant
        git pull origin main
        docker compose down
        docker compose up -d
```

## 🛡️ Backup

### Backup de Qdrant

```bash
# Script de backup
#!/bin/bash
DATE=$(date +%Y%m%d_%H%M%S)
docker exec qdrant tar -czf /tmp/backup_${DATE}.tar.gz /qdrant/storage
docker cp qdrant:/tmp/backup_${DATE}.tar.gz ./backups/
```

### Backup de Airflow DB

```bash
# PostgreSQL backup
docker exec postgres pg_dump -U airflow airflow > backup_${DATE}.sql
```

## 📞 Soporte

¿Problemas con el deployment? Abre un [issue](https://github.com/facuvgaa/chun-embedding-to-qdrant/issues).

