"""
recommendation_service.py

Serviço ORQUESTRADOR do fluxo de recomendação. É o único serviço
que as rotas da API devem chamar diretamente para o endpoint de busca.
"""
from app.models.schemas import SearchRequest, SearchResponse
from app.models.movie import Movie
from app.core.exceptions import CineAIException

async def process_search(request: SearchRequest) -> SearchResponse:
    """
    Orquestrador principal. 
    TODO: Implementar o fluxo real (Embedding -> ChromaDB -> Groq).
    """
    # Exemplo de tratamento de exceção customizada
    if request.query.lower() == "erro":
        raise CineAIException(
            message="Query inválida simulada para testar o tratamento de erros.",
            status_code=422
        )

    # Mock de filmes para o retorno base
    mock_movies = [
        Movie(
            id=27205,
            title="A Origem (Inception)",
            overview="Um ladrão que rouba segredos corporativos através do uso da tecnologia de compartilhamento de sonhos...",
            genres=["Ação", "Ficção científica", "Aventura"],
            poster_path="/9gk7adHYeDvHkCSEqAvQNLV5Uge.jpg",
            rating=8.4,
            release_year=2010
        )
    ]

    return SearchResponse(
        recommendation_text=f"Baseado na sua busca por '{request.query}', aqui está uma recomendação fictícia. No futuro, isso será gerado pelo Groq usando o ChromaDB!",
        movies=mock_movies
    )
