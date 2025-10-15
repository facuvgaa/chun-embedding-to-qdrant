#!/bin/bash

echo "🚀 Iniciando ETL Chunk Embedding..."
echo ""

# Verificar si Docker está corriendo
if ! docker info > /dev/null 2>&1; then
    echo "❌ Docker no está corriendo. Por favor, inicia Docker Desktop."
    exit 1
fi

# Levantar servicios
echo "📦 Levantando servicios (Qdrant + Airflow)..."
docker compose up -d

echo ""
echo "⏳ Esperando que los servicios estén listos..."
echo "   (Esto puede tomar 2-3 minutos mientras se instalan dependencias)"
echo ""

# Esperar a que Qdrant esté listo
echo "🔍 Verificando Qdrant..."
until curl -s http://localhost:6333/healthz > /dev/null 2>&1; do
    sleep 2
done
echo "✅ Qdrant está listo en http://localhost:6333"

# Esperar a que Airflow esté listo
echo "🔍 Verificando Airflow..."
echo "   (Instalando dependencias, puede tomar unos minutos...)"
until curl -s http://localhost:8080/health > /dev/null 2>&1; do
    sleep 5
done
echo "✅ Airflow está listo en http://localhost:8080"

echo ""
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo "🎉 ¡Servicios listos!"
echo "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━"
echo ""
echo "📊 Airflow UI:  http://localhost:8080"
echo "   Usuario:     admin"
echo "   Password:    admin"
echo ""
echo "🗄️  Qdrant UI:   http://localhost:6333/dashboard"
echo "   API Key:     secret"
echo ""
echo "📝 Para ver logs:"
echo "   docker compose logs -f airflow"
echo ""
echo "🛑 Para detener:"
echo "   docker compose down"
echo ""

