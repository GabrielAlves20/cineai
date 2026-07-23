"""
search.py

Endpoint principal do sistema: busca semântica de filmes a partir
de uma descrição em linguagem natural feita pelo usuário.
"""

from fastapi import APIRouter
from app.models.schemas import SearchRequest, SearchResponse
from app.services import recommendation_service

router = APIRouter()

@router.post("/", response_model=SearchResponse, summary="Buscar Recomendações")
async def search_movies(request: SearchRequest):
    """
    Recebe uma requisição em linguagem natural, processa via RAG e retorna as recomendações.
    """
    response = await recommendation_service.process_search(request)
    return response
