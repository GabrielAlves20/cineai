"""
vector_store_service.py

Responsável por toda a comunicação com o ChromaDB.

Responsabilidades (a implementar):
- Instanciar o cliente persistente do ChromaDB, apontando para
  o diretório definido em core/config.py (CHROMA_DB_PATH).
- Criar ou obter a coleção "movies".
- Expor função para inserir filmes na coleção (id, embedding,
  document, metadata) — usada pelo script de ingestão.
- Expor função de consulta por similaridade (query by embedding),
  retornando os top-k filmes mais próximos semanticamente,
  com suporte opcional a filtros por metadata (ex: gênero, ano).

Este serviço não sabe nada sobre TMDB, Groq ou HTTP — sua única
responsabilidade é a camada vetorial.
"""

# TODO: importar chromadb
# TODO: instanciar client = chromadb.PersistentClient(path=...)
# TODO: obter/criar coleção "movies"
# TODO: definir função add_movies(ids, embeddings, documents, metadatas)
# TODO: definir função query_similar_movies(query_embedding, top_k, filters=None)
