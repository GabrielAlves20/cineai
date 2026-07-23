"""
vector_store_service.py

Responsável por toda a comunicação com o ChromaDB.

"""

import chromadb
from app.core.config import settings

# 1. Inicializa o cliente persistente (salva os dados no disco, na pasta configurada)
chroma_client = chromadb.PersistentClient(path=settings.CHROMA_DB_PATH)

# 2. Cria ou recupera a coleção. 
# Usamos 'cosine' (Similaridade de Cosseno), que é a métrica matemática recomendada
# para comparar vetores gerados pelo Sentence Transformers.
collection = chroma_client.get_or_create_collection(
    name="movies_collection",
    metadata={"hnsw:space": "cosine"}
)

def store_movies(ids: list[str], documents: list[str], embeddings: list[list[float]], metadatas: list[dict]):
    """
    Armazena um lote de filmes no ChromaDB.
    - ids: Identificadores únicos (ex: IDs do TMDB como string).
    - documents: O texto original (título + sinopse + gêneros) que gerou o vetor.
    - embeddings: Os vetores numéricos gerados pelo embedding_service.
    - metadatas: Dicionários com dados extras (título, nota, ano, poster) para facilitar a exibição.
    """
    # O método 'upsert' insere novos registros ou atualiza registros que já existam com o mesmo ID
    collection.upsert(
        ids=ids,
        documents=documents,
        embeddings=embeddings,
        metadatas=metadatas
    )

def search_top_10_similar_movies(query_embedding: list[float]) -> dict:
    """
    Realiza a busca por similaridade.
    Retorna os 10 filmes mais relevantes baseados na query do usuário.
    """
    results = collection.query(
        query_embeddings=[query_embedding],
        n_results=10  # Fixado em 10 conforme solicitado
    )
    
    return results
