#!/bin/bash
set -e

echo "📦 Instalando torch CPU..."
pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu

echo "📦 Instalando dependencias ML..."
pip install --no-cache-dir sentence-transformers transformers pandas pyarrow qdrant-client python-dotenv

echo "📦 Instalando librerías ETL..."
pip install --no-cache-dir pdf-chunk-flow==0.1.1 embedding-flow==0.1.9 --no-deps

echo "🗄️  Inicializando base de datos de Airflow..."
airflow db migrate

echo "🚀 Iniciando Airflow 3.0 aesthetic mode..."
export AIRFLOW__API__AUTH_BACKENDS=airflow.api.auth.backend.basic_auth
airflow dag-processor &
airflow api-server --port 8080 &
airflow scheduler

