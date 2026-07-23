import asyncio
import sys
import os

# Adiciona o diretório raiz ao path para conseguir importar nossos módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.services.tmdb_service import tmdb_service
from app.services.embedding_service import generate_embedding
from app.services.vector_store_service import store_movies

async def popular_banco_em_massa():
    print("🎬 Iniciando ingestão em massa de filmes (Top Populares do TMDB)...")
    
    ids, docs, embeddings, metadatas = [], [], [], []
    filmes_processados = 0
    alvo = 50
    
    # O TMDB retorna 20 filmes por página. As 3 primeiras páginas cobrem 60 filmes.
    for pagina in range(1, 4):
        print(f"\n📄 Buscando página {pagina} do TMDB...")
        filmes_populares = await tmdb_service.get_popular_movies(page=pagina)
        
        for filme_basico in filmes_populares:
            if filmes_processados >= alvo:
                break # Para o laço se já atingimos 50 filmes
            
            try:
                # Busca os detalhes completos para pegar os gêneros exatos
                filme = await tmdb_service.get_movie_details(filme_basico.id)
                
                # Ignora filmes que não têm sinopse (não servem para o nosso RAG)
                if not filme.overview or len(filme.overview.strip()) < 10:
                    print(f"⚠️ Pulando '{filme.title}' (Sem sinopse válida)")
                    continue
                    
                # Monta o texto rico para a IA entender
                texto = f"{filme.title}. {filme.overview} Gêneros: {', '.join(filme.genres)}"
                
                ids.append(str(filme.id))
                docs.append(texto)
                
                filmes_processados += 1
                print(f"[{filmes_processados}/{alvo}] 🧠 Gerando embedding: {filme.title}")
                embeddings.append(generate_embedding(texto))
                
                # Guardamos o título no metadado para logs, mas você pode guardar o pôster e ano também se quiser exibir resultados sem bater no TMDB depois
                metadatas.append({"title": filme.title})
                
            except Exception as e:
                print(f"❌ Erro ao processar o filme ID {filme_basico.id}: {e}")

        if filmes_processados >= alvo:
            break

    print("\n💾 Salvando vetores no banco de dados (ChromaDB)...")
    store_movies(ids, docs, embeddings, metadatas)
    print(f"✅ {filmes_processados} filmes foram adicionados à sua base de dados com sucesso!")

if __name__ == "__main__":
    asyncio.run(popular_banco_em_massa())