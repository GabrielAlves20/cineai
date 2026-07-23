"""
movies.py

Endpoints auxiliares relacionados a filmes individuais.
"""

from fastapi import APIRouter, Path
from app.models.movie import Movie
from app.core.exceptions import CineAIException

router = APIRouter()

@router.get("/{movie_id}", response_model=Movie, summary="Obter Detalhes do Filme")
async def get_movie(movie_id: int = Path(..., description="ID do filme no TMDB")):
    """
    Retorna os metadados de um filme específico (mockado por enquanto).
    """
    if movie_id == 0:
         raise CineAIException(message="Filme não encontrado.", status_code=404)
         
    return Movie(
        id=movie_id,
        title="Filme de Teste",
        overview="Sinopse de teste...",
        genres=["Drama"]
    )
