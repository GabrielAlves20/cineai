import asyncio
from app.services.tmdb_service import tmdb_service

async def executar_teste():
    print("🎬 Iniciando teste de comunicação com o TMDB...\n")
    
    # 1. Pesquisa de Filme
    termo = "Matrix"
    print(f"🔍 Buscando por '{termo}'...")
    resultados = await tmdb_service.search_movies(termo)
    
    if not resultados:
        print("❌ Nenhum filme encontrado ou erro na chave da API.")
        return
        
    filme_topo = resultados[0]
    print(f"✅ Encontrado: {filme_topo.title} (ID: {filme_topo.id})")
    
    # 2. Obtendo detalhes completos
    print(f"\n📄 Buscando detalhes completos do filme ID {filme_topo.id}...")
    detalhes = await tmdb_service.get_movie_details(filme_topo.id)
    
    print("\n--- 🏆 DADOS RETORNADOS ---")
    print(f"Título: {detalhes.title}")
    print(f"Ano: {detalhes.release_year}")
    print(f"Gêneros: {', '.join(detalhes.genres)}")
    print(f"Nota: ⭐ {detalhes.rating}")
    print(f"Pôster: {detalhes.poster_path}")
    print(f"Sinopse: {detalhes.overview[:100]}...") # Exibindo só os primeiros 100 caracteres

if __name__ == "__main__":
    asyncio.run(executar_teste())