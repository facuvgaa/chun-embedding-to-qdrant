# ETL Chunk Embedding

[![English](https://img.shields.io/badge/lang-en-blue.svg)](README_EN.md)
[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/)
[![Airflow](https://img.shields.io/badge/airflow-3.0.4rc2-orange.svg)](https://airflow.apache.org/)
[![Qdrant](https://img.shields.io/badge/qdrant-latest-red.svg)](https://qdrant.tech/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Pipeline ETL con Airflow para procesar PDFs, generar embeddings y cargarlos en Qdrant.

> 🚀 **Librerías propias utilizadas:**
> - [pdf-chunk-flow](https://github.com/facuvegaingenieer/pdf_chunk_flow) - Procesamiento y chunking de PDFs
> - [embedding-flow](https://github.com/facuvegaingenieer/chunk_embedding_flow) - Generación y carga de embeddings

## 🏗️ Arquitectura

```
URLs (urls.txt) 
    ↓
[PDF Download & Chunking] → Parquet con chunks
    ↓
[Embedding Generation] → Embeddings (768 dim con all-mpnet-base-v2)
    ↓
[Load to Qdrant] → Vector Database
```

### 📊 Vista del DAG en Airflow

![Airflow DAG](image/1.jpeg)

El DAG `chunkear_and_embedding` ejecuta tres tareas secuenciales:
1. **leer_urls**: Lee las URLs desde `urls.txt`
2. **chunkear_pdfs**: Descarga y procesa los PDFs en chunks
3. **generar_embeddings**: Genera embeddings y los carga en Qdrant

## 🚀 Inicio Rápido

### 1. Levantar servicios

```bash
docker-compose up -d
```

Esto levanta:
- **Qdrant**: Base de datos vectorial en `http://localhost:6333`
- **Airflow**: Orquestador ETL en `http://localhost:8080`

### 2. Acceder a Airflow

- URL: `http://localhost:8080`
- Usuario: `admin`
- Password: `admin`

### 3. Configurar URLs

Edita `dags/urls.txt` con las URLs de los PDFs a procesar:

```txt
https://www.macro.com.ar/1517360615001
https://www.macro.com.ar/1517365001285
https://www.macro.com.ar/1517362965765
```

### 4. Activar el DAG

1. Ve a la UI de Airflow
2. Busca el DAG `chunkear_and_embedding`
3. Actívalo con el toggle
4. Trigger manual o espera el schedule diario

## 📊 DAG: `chunkear_and_embedding`

### Tasks:

1. **leer_urls**: Lee URLs desde `urls.txt`
2. **chunkear_pdfs**: Descarga PDFs y los divide en chunks (Parquet)
3. **generar_embeddings**: Genera embeddings (768 dim) y los carga en Qdrant

### Schedule:

- `@daily` (00:00 UTC)
- Timezone: `America/Argentina/Tucuman`

## 🔧 Configuración

### Variables de Entorno (en docker-compose.yml):

```yaml
QDRANT_URL=http://qdrant:6333
QDRANT_API_KEY=secret
QDRANT_COLLECTION=embeddings_collection
VECTOR_SIZE=768
```

## 📦 Dependencias

Ver `requirements.txt`:

- [`pdf-chunk-flow==0.1.1`](https://github.com/facuvegaingenieer/pdf_chunk_flow): Procesamiento de PDFs (librería propia)
- [`embedding-flow==0.1.9`](https://github.com/facuvegaingenieer/chunk_embedding_flow): Generación de embeddings (librería propia)
- `apache-airflow==3.0.4rc2`: Orquestación
- `sentence-transformers`: Modelo de embeddings (all-mpnet-base-v2)
- `qdrant-client`: Cliente para Qdrant

## 🗄️ Datos

### Estructura de Parquet (chunks):

```
| text         | page | metadata |
|--------------|------|----------|
| "Chunk 1..." | 1    | {...}    |
| "Chunk 2..." | 1    | {...}    |
```

### Estructura en Qdrant:

```json
{
  "id": "uuid",
  "vector": [0.1, 0.2, ...],  // 768 dimensiones
  "payload": {
    "text": "Chunk content",
    "page": 1,
    "metadata": {...}
  }
}
```

## 🛑 Detener servicios

```bash
docker-compose down
```

Para borrar volúmenes (datos):

```bash
docker-compose down -v
```

## 📝 Logs

- **Airflow logs**: Accesibles desde la UI
- **ETL logs**: `etl_pipeline.log` (pdf-chunk-flow)
- **Embedding logs**: `appMain.log` (embedding-flow)

## 🐛 Troubleshooting

### Error: "No module named 'embedding_flow'"

El contenedor de Airflow tarda en instalar dependencias. Espera ~2-3 minutos después de `docker-compose up`.

### Error: "Connection refused" al conectar a Qdrant

Verifica que Qdrant esté corriendo:

```bash
docker ps | grep qdrant
```

### Error: "Column 'text' not found"

Verifica que los PDFs se hayan procesado correctamente en el step anterior.

## 📂 Estructura del Proyecto

```
.
├── dags/
│   ├── example_airflow_dag.py  # DAG principal
│   └── urls.txt                # URLs de PDFs
├── docker-compose.yml          # Configuración de servicios
├── requirements.txt            # Dependencias Python
└── README.md                   # Este archivo
```

## 🔐 Seguridad

**⚠️ PRODUCCIÓN**: Cambiar credenciales por defecto:

- Qdrant API Key: `QDRANT__AUTH__API_KEY`
- Airflow admin password: Modificar en `command` de docker-compose.yml

## 📚 Referencias

- [Apache Airflow Docs](https://airflow.apache.org/docs/)
- [Qdrant Docs](https://qdrant.tech/documentation/)
- [Sentence Transformers](https://www.sbert.net/)

