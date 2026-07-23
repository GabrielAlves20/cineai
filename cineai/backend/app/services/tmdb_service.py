"""
tmdb_service.py

Responsável por toda a comunicação com a API externa do TMDB
(The Movie Database).

Usado principalmente:
- No script de ingestão (scripts/ingest_movies.py), para buscar
  filmes populares/por gênero e seus metadados.
- Opcionalmente em tempo real, para enriquecer/atualizar dados
  de um filme específico (pôster, trailer, nota atual).

Responsabilidades (a implementar):
- Autenticar as requisições usando TMDB_API_KEY (core/config.py).
- Expor funções assíncronas (httpx) para:
    * buscar filmes populares / por gênero / por página
    * buscar detalhes de um filme por id
    * montar a URL completa do pôster a partir do path retornado
- Tratar erros de rede e respostas inesperadas da API do TMDB.

Este serviço não conhece ChromaDB, Groq ou embeddings — sua única
responsabilidade é a integração com o TMDB.
"""

# TODO: importar httpx
# TODO: definir BASE_URL da API do TMDB
# TODO: definir função async get_popular_movies(page)
# TODO: definir função async get_movie_details(movie_id)
# TODO: definir função build_poster_url(poster_path)
