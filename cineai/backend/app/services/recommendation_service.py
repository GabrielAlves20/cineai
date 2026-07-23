from app.models.schemas import SearchRequest, SearchResponse
from app.models.movie import Movie
from app.core.exceptions import CineAIException

# Importando os serviços que criamos
from app.services.embedding_service import generate_embedding
from app.services.vector_store_service import search_top_10_similar_movies
from app.services.llm_service import llm_service
from app.services.tmdb_service import tmdb_service

async def process_search(request: SearchRequest) -> SearchResponse:
    """
    Orquestra o pipeline RAG completo: Embeddings -> ChromaDB -> Groq -> TMDB -> Resposta.
    """
    
    # --- PASSO 1 e 2: FastAPI -> Embeddings ---
    try:
        query_vector = generate_embedding(request.query)
    except Exception as e:
        raise CineAIException("Erro interno ao processar a semântica da busca.", 500)

    # --- PASSO 3: Embeddings -> ChromaDB ---
    chroma_results = search_top_10_similar_movies(query_vector)
    
    if not chroma_results['ids'] or not chroma_results['ids'][0]:
        raise CineAIException(
            "Nenhum filme no banco de dados. Por favor, popule o ChromaDB primeiro.", 
            status_code=404
        )

    # Convertendo os dados puros do ChromaDB para uma lista de objetos 'Movie' 
    # (Apenas o básico necessário para o LLM ter contexto)
    top_10_movies = []
    for i in range(len(chroma_results['ids'][0])):
        movie = Movie(
            id=int(chroma_results['ids'][0][i]),
            title=chroma_results['metadatas'][0][i].get('title', 'Título Desconhecido'),
            overview=chroma_results['documents'][0][i],
            genres=[] # O documento de texto do Chroma já tem o contexto que a IA precisa
        )
        top_10_movies.append(movie)

    # --- PASSO 4: Top 10 -> Groq ---
    # O LLM avalia os 10 filmes e retorna um JSON com o texto geral e os top 3 IDs escolhidos
    llm_response = await llm_service.generate_recommendation(request.query, top_10_movies)
    
    # --- PASSO 5: Groq -> TMDB ---
    final_movies = []
    
    # Busca a chave correta. Se a IA errar, temos fallbacks de segurança
    movie_list = llm_response.get("selected_movies") or llm_response.get("top_2") or llm_response.get("top_3") or []
    
    for item in movie_list:
        try:
            # Pegamos o ID escolhido pela IA e batemos no TMDB para pegar dados frescos
            tmdb_movie = await tmdb_service.get_movie_details(item["id"])
            
            # Injetamos a justificativa dada pela IA no nosso objeto
            tmdb_movie.justification = item.get("justification")
            
            final_movies.append(tmdb_movie)
        except Exception as e:
            print(f"Aviso: Falha ao buscar detalhes do filme ID {item.get('id', 'desconhecido')} no TMDB. Erro: {e}")
            continue

    # --- PASSO 6: TMDB -> Resposta ---
    return SearchResponse(
        recommendation_text=llm_response.get("recommendation_text", "Aqui estão as recomendações:"),
        movies=final_movies
    )