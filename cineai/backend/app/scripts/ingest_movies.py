"""
ingest_movies.py

Script de INGESTÃO de dados. Deve ser executado manualmente
(ex: `python -m app.scripts.ingest_movies`) antes de o sistema
estar pronto para uso, e pode ser reexecutado para atualizar
a base de filmes.

Fluxo que este script deve realizar (a implementar):
1. Buscar filmes no TMDB via tmdb_service (populares, por gênero,
   por página, etc.), até atingir a quantidade desejada.
2. Para cada filme, montar um texto descritivo combinando título,
   sinopse, gêneros (e outros campos relevantes) — o
   "embedding_text" definido em app/models/movie.py.
3. Gerar o embedding desse texto via embedding_service.
4. Inserir o filme (id, embedding, texto, metadados) no ChromaDB
   via vector_store_service.
5. Registrar/logar o progresso (quantos filmes foram inseridos,
   erros encontrados, etc.).

Este script NÃO deve ser chamado a partir das rotas da API —
é uma rotina offline, separada do ciclo de request/response.
"""

# TODO: importar tmdb_service, embedding_service, vector_store_service
# TODO: definir função async run_ingestion()
# TODO: bloco if __name__ == "__main__" para execução via linha de comando
