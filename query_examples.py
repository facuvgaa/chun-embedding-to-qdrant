#!/usr/bin/env python3
"""
Ejemplos de consultas a Qdrant después de cargar los embeddings
"""

from qdrant_client import QdrantClient
from sentence_transformers import SentenceTransformer
import os

# Configuración
QDRANT_URL = os.getenv("QDRANT_URL", "http://localhost:6333")
QDRANT_API_KEY = os.getenv("QDRANT_API_KEY", "secret")
COLLECTION_NAME = os.getenv("QDRANT_COLLECTION", "embeddings_collection")

# Inicializar cliente
client = QdrantClient(url=QDRANT_URL, api_key=QDRANT_API_KEY)

# Inicializar modelo para queries
model = SentenceTransformer("all-mpnet-base-v2")


def search_similar_text(query: str, limit: int = 5):
    """
    Busca chunks de texto similares a la query
    
    Args:
        query: Texto de búsqueda
        limit: Número máximo de resultados
    
    Returns:
        Lista de resultados con score y payload
    """
    # Generar embedding de la query
    query_embedding = model.encode(query).tolist()
    
    # Buscar en Qdrant
    results = client.search(
        collection_name=COLLECTION_NAME,
        query_vector=query_embedding,
        limit=limit,
        with_payload=True
    )
    
    return results


def count_embeddings():
    """Cuenta cuántos embeddings hay en la colección"""
    collection_info = client.get_collection(COLLECTION_NAME)
    return collection_info.points_count


def get_sample_records(limit: int = 3):
    """Obtiene registros de muestra"""
    results = client.scroll(
        collection_name=COLLECTION_NAME,
        limit=limit,
        with_payload=True,
        with_vectors=False  # No necesitamos los vectores para ver el payload
    )
    return results[0]  # scroll retorna (records, next_page_offset)


# ============================================
# EJEMPLOS DE USO
# ============================================

if __name__ == "__main__":
    print("🔍 Ejemplos de consultas a Qdrant\n")
    print("=" * 60)
    
    # 1️⃣ Contar embeddings
    try:
        count = count_embeddings()
        print(f"\n📊 Total de embeddings en la colección: {count}")
    except Exception as e:
        print(f"\n❌ Error al contar embeddings: {e}")
        exit(1)
    
    # 2️⃣ Ver registros de muestra
    print("\n" + "=" * 60)
    print("📄 Registros de muestra:")
    print("=" * 60)
    
    try:
        samples = get_sample_records(limit=2)
        for i, record in enumerate(samples, 1):
            print(f"\nRegistro {i}:")
            print(f"  ID: {record.id}")
            print(f"  Payload keys: {list(record.payload.keys())}")
            if 'text' in record.payload:
                text_preview = record.payload['text'][:100] + "..." if len(record.payload['text']) > 100 else record.payload['text']
                print(f"  Text preview: {text_preview}")
            if 'page' in record.payload:
                print(f"  Page: {record.payload['page']}")
    except Exception as e:
        print(f"❌ Error al obtener muestras: {e}")
    
    # 3️⃣ Búsqueda semántica de ejemplo
    print("\n" + "=" * 60)
    print("🔎 Búsqueda semántica de ejemplo")
    print("=" * 60)
    
    example_queries = [
        "¿Cuáles son los términos y condiciones?",
        "información sobre tasas de interés",
        "requisitos para abrir una cuenta"
    ]
    
    for query in example_queries:
        print(f"\n💬 Query: '{query}'")
        print("-" * 60)
        
        try:
            results = search_similar_text(query, limit=3)
            
            if not results:
                print("  ⚠️ No se encontraron resultados")
                continue
            
            for i, result in enumerate(results, 1):
                score = result.score
                text = result.payload.get('text', 'N/A')
                text_preview = text[:150] + "..." if len(text) > 150 else text
                page = result.payload.get('page', 'N/A')
                
                print(f"\n  Resultado {i} (score: {score:.4f}):")
                print(f"    Página: {page}")
                print(f"    Texto: {text_preview}")
        
        except Exception as e:
            print(f"  ❌ Error en búsqueda: {e}")
    
    print("\n" + "=" * 60)
    print("✅ Ejemplos completados")
    print("=" * 60)
    
    # Instrucciones adicionales
    print("\n💡 Para usar este script:")
    print("   1. Asegúrate de que Qdrant esté corriendo")
    print("   2. Ejecuta el DAG de Airflow primero para cargar embeddings")
    print("   3. Luego ejecuta: python query_examples.py")
    print("\n📚 Documentación: https://qdrant.tech/documentation/")

