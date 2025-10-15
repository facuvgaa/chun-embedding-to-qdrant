# ETL Chunk Embedding

[![Spanish](https://img.shields.io/badge/lang-es-yellow.svg)](README.md)
[![Python](https://img.shields.io/badge/python-3.12-blue.svg)](https://www.python.org/)
[![Airflow](https://img.shields.io/badge/airflow-3.0.4rc2-orange.svg)](https://airflow.apache.org/)
[![Qdrant](https://img.shields.io/badge/qdrant-latest-red.svg)](https://qdrant.tech/)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

ETL pipeline with Airflow to process PDFs, generate embeddings, and load them into Qdrant.

> 🚀 **Custom libraries used:**
> - [pdf-chunk-flow](https://github.com/facuvegaingenieer/pdf_chunk_flow) - PDF processing and chunking
> - [embedding-flow](https://github.com/facuvegaingenieer/chunk_embedding_flow) - Embedding generation and loading

## 🏗️ Architecture

```
URLs (urls.txt) 
    ↓
[PDF Download & Chunking] → Parquet with chunks
    ↓
[Embedding Generation] → Embeddings (768 dim with all-mpnet-base-v2)
    ↓
[Load to Qdrant] → Vector Database
```

### 📊 Airflow DAG View

![Airflow DAG](image/1.jpeg)

The `chunkear_and_embedding` DAG executes three sequential tasks:
1. **leer_urls**: Reads URLs from `urls.txt`
2. **chunkear_pdfs**: Downloads and processes PDFs into chunks
3. **generar_embeddings**: Generates embeddings and loads them into Qdrant

## 🚀 Quick Start

### 1. Start Services

```bash
docker compose up -d
```

This starts:
- **Qdrant**: Vector database at `http://localhost:6333`
- **Airflow**: ETL orchestrator at `http://localhost:8080`

### 2. Access Airflow

- URL: `http://localhost:8080`
- Username: `admin`
- Password: `admin`

### 3. Configure URLs

Edit `dags/urls.txt` with the PDF URLs to process:

```txt
https://www.macro.com.ar/1517360615001
https://www.macro.com.ar/1517365001285
https://www.macro.com.ar/1517362965765
```

### 4. Activate the DAG

1. Go to the Airflow UI
2. Find the `chunkear_and_embedding` DAG
3. Activate it with the toggle
4. Manual trigger or wait for the daily schedule

## 📊 DAG: `chunkear_and_embedding`

### Tasks:

1. **leer_urls**: Reads URLs from `urls.txt`
2. **chunkear_pdfs**: Downloads PDFs and splits them into chunks (Parquet)
3. **generar_embeddings**: Generates embeddings (768 dim) and loads them into Qdrant

### Schedule:

- `@daily` (00:00 UTC)
- Timezone: `America/Argentina/Tucuman`

## 🔧 Configuration

### Environment Variables (in docker-compose.yml):

```yaml
QDRANT_URL=http://qdrant:6333
QDRANT_API_KEY=secret
QDRANT_COLLECTION=embeddings_collection
VECTOR_SIZE=768
```

## 📦 Dependencies

See `requirements.txt`:

- [`pdf-chunk-flow==0.1.1`](https://github.com/facuvegaingenieer/pdf_chunk_flow): PDF processing (custom library)
- [`embedding-flow==0.1.9`](https://github.com/facuvegaingenieer/chunk_embedding_flow): Embedding generation (custom library)
- `apache-airflow==3.0.4rc2`: Orchestration
- `sentence-transformers`: Embedding model (all-mpnet-base-v2)
- `qdrant-client`: Qdrant client

## 🗄️ Data

### Parquet Structure (chunks):

```
| text         | page | metadata |
|--------------|------|----------|
| "Chunk 1..." | 1    | {...}    |
| "Chunk 2..." | 1    | {...}    |
```

### Qdrant Structure:

```json
{
  "id": "uuid",
  "vector": [0.1, 0.2, ...],  // 768 dimensions
  "payload": {
    "text": "Chunk content",
    "page": 1,
    "metadata": {...}
  }
}
```

## 🛑 Stop Services

```bash
docker compose down
```

To delete volumes (data):

```bash
docker compose down -v
```

## 📝 Logs

- **Airflow logs**: Accessible from the UI
- **ETL logs**: `etl_pipeline.log` (pdf-chunk-flow)
- **Embedding logs**: `appMain.log` (embedding-flow)

## 🐛 Troubleshooting

### Error: "No module named 'embedding_flow'"

The Airflow container takes time to install dependencies. Wait ~2-3 minutes after `docker compose up`.

### Error: "Connection refused" when connecting to Qdrant

Verify that Qdrant is running:

```bash
docker ps | grep qdrant
```

### Error: "Column 'text' not found"

Verify that the PDFs were processed correctly in the previous step.

## 📂 Project Structure

```
.
├── dags/
│   ├── example_airflow_dag.py  # Main DAG
│   └── urls.txt                # PDF URLs
├── docker-compose.yml          # Services configuration
├── requirements.txt            # Python dependencies
└── README.md                   # This file
```

## 🔐 Security

**⚠️ PRODUCTION**: Change default credentials:

- Qdrant API Key: `QDRANT__AUTH__API_KEY`
- Airflow admin password: Modify in `command` of docker-compose.yml

## 📚 References

- [Apache Airflow Docs](https://airflow.apache.org/docs/)
- [Qdrant Docs](https://qdrant.tech/documentation/)
- [Sentence Transformers](https://www.sbert.net/)

