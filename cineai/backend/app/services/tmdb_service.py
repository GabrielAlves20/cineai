"""
tmdb_service.py

Responsável por toda a comunicação com a API externa do TMDB
(The Movie Database).

Usado principalmente:
- No script de ingestão (scripts/ingest_movies.py), para buscar
  filmes populares/por gênero e seus metadados.
- Opcionalmente em tempo real, para enriquecer/atualizar dados
  de um filme específico (pôster, trailer, nota atual).
"""
import httpx
from typing import List, Optional
from app.core.config import settings
from app.core.exceptions import CineAIException
from app.models.movie import Movie

class TMDBService:
    """
    Serviço dedicado exclusivamente para comunicação com a API do TMDB.
    Aplica o princípio de responsabilidade única.
    """
    
    BASE_URL = "https://api.themoviedb.org/3"
    IMAGE_BASE_URL = "https://image.tmdb.org/t/p/"

    def __init__(self):
        self.api_key = settings.TMDB_API_KEY
        if not self.api_key:
            print("⚠️ AVISO: TMDB_API_KEY não configurada no arquivo .env!")

    async def _request(self, endpoint: str, params: dict = None) -> dict:
        """
        Método privado base para fazer as requisições HTTP (DRY - Don't Repeat Yourself).
        Centraliza o tratamento de erros e autenticação.
        """
        if params is None:
            params = {}
            
        params["api_key"] = self.api_key
        params["language"] = "pt-BR" # Garante sinopse e gêneros em português

        async with httpx.AsyncClient() as client:
            try:
                response = await client.get(
                    f"{self.BASE_URL}{endpoint}",
                    params=params,
                    timeout=10.0 # Timeout para não travar nossa API se o TMDB cair
                )
                response.raise_for_status() # Lança erro se o status não for 200 OK
                return response.json()
                
            except httpx.HTTPStatusError as e:
                # Tratamento para erros como 401 (Chave Inválida) ou 404 (Não Encontrado)
                raise CineAIException(
                    message=f"Erro na API do TMDB (Status {e.response.status_code})",
                    status_code=e.response.status_code,
                    details={"endpoint": endpoint}
                )
            except httpx.RequestError as e:
                # Tratamento para falhas de rede (sem internet, DNS, etc)
                raise CineAIException(
                    message="Falha de conexão com o servidor do TMDB.",
                    status_code=503,
                    details={"error": str(e)}
                )

    def build_poster_url(self, poster_path: Optional[str], size: str = "w500") -> Optional[str]:
        """
        O TMDB não devolve a URL completa do pôster, apenas o caminho (ex: /path.jpg).
        Esta função monta a URL completa.
        """
        if not poster_path:
            return None
        return f"{self.IMAGE_BASE_URL}{size}{poster_path}"

    async def get_movie_details(self, movie_id: int) -> Movie:
        """
        Obtém todos os detalhes de um filme específico (Sinopse, Gêneros, Nota, etc)
        e os converte para o nosso modelo de domínio interno.
        """
        data = await self._request(f"/movie/{movie_id}")
        
        # O TMDB retorna gêneros como: [{"id": 28, "name": "Ação"}, ...]
        # Nós extraímos apenas a lista de nomes: ["Ação", ...]
        genres = [g["name"] for g in data.get("genres", [])]
        
        # Tratamento seguro para extrair o ano da data de lançamento ("2010-07-15")
        release_date = data.get("release_date", "")
        release_year = int(release_date.split("-")[0]) if release_date else None

        # Retorna o nosso Pydantic Model (Desacopla o nosso sistema da resposta do TMDB)
        return Movie(
            id=data.get("id"),
            title=data.get("title") or data.get("original_title"),
            overview=data.get("overview", ""),
            genres=genres,
            poster_path=self.build_poster_url(data.get("poster_path")),
            rating=round(data.get("vote_average", 0.0), 1), # Arredonda a nota
            release_year=release_year
        )

    async def search_movies(self, query: str, page: int = 1) -> List[Movie]:
        """
        Pesquisa filmes por título. Retorna uma lista do nosso modelo Movie.
        """
        data = await self._request("/search/movie", params={"query": query, "page": page})
        
        movies = []
        for item in data.get("results", []):
            release_date = item.get("release_date", "")
            release_year = int(release_date.split("-")[0]) if release_date else None

            # O endpoint de busca não retorna os nomes dos gêneros, apenas os IDs.
            # Por otimização, na busca nós deixamos vazio. Se precisar, chamamos os detalhes depois.
            movies.append(Movie(
                id=item.get("id"),
                title=item.get("title"),
                overview=item.get("overview", ""),
                genres=[], 
                poster_path=self.build_poster_url(item.get("poster_path")),
                rating=round(item.get("vote_average", 0.0), 1),
                release_year=release_year
            ))
            
        return movies
    async def get_popular_movies(self, page: int = 1) -> List[Movie]:
        """
        Busca os filmes mais populares do TMDB no momento.
        Útil para popular o banco de dados em massa.
        """
        data = await self._request("/movie/popular", params={"page": page})
        
        movies = []
        for item in data.get("results", []):
            release_date = item.get("release_date", "")
            release_year = int(release_date.split("-")[0]) if release_date else None

            movies.append(Movie(
                id=item.get("id"),
                title=item.get("title"),
                overview=item.get("overview", ""),
                genres=[], # Preencheremos na chamada de detalhes
                poster_path=self.build_poster_url(item.get("poster_path")),
                rating=round(item.get("vote_average", 0.0), 1),
                release_year=release_year
            ))
            
        return movies

# Instância única (Singleton) para ser importada por toda a aplicação
tmdb_service = TMDBService()