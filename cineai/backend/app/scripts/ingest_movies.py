"""
ingest_movies.py

Script de INGESTÃO de dados. Deve ser executado manualmente
(ex: `python -m app.scripts.ingest_movies`) antes de o sistema
estar pronto para uso, e pode ser reexecutado para atualizar
a base de filmes.
"""

import asyncio
import sys
import os

# Adiciona o diretório raiz ao path para conseguir importar nossos módulos
sys.path.append(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))

from app.services.tmdb_service import tmdb_service
from app.services.embedding_service import generate_embedding
from app.services.vector_store_service import store_movies

async def popular_banco():
    print("🎬 Iniciando ingestão de filmes reais para teste...")
    
    # Lista de filmes variados para termos um bom contexto de busca
    titulos_para_buscar = [
        "Matrix", "Interestelar", "O Senhor dos Anéis: A Sociedade do Anel", 
        "De Volta para o Futuro", "Vingadores: Ultimato", "O Show de Truman", 
        "Blade Runner 2049", "A Origem", "Questão de Tempo", "Mad Max: Estrada da Fúria"
    ]
    
    ids, docs, embeddings, metadatas = [], [], [], []
    
    for titulo in titulos_para_buscar:
        # 1. Busca o filme no TMDB
        resultados = await tmdb_service.search_movies(titulo)
        if resultados:
            # 2. Pega os detalhes completos do primeiro resultado
            filme = await tmdb_service.get_movie_details(resultados[0].id)
            
            # 3. Monta o texto que será transformado em vetor
            texto = f"{filme.title}. {filme.overview} Gêneros: {', '.join(filme.genres)}"
            
            ids.append(str(filme.id))
            docs.append(texto)
            print(f"🧠 Gerando embedding para: {filme.title}...")
            embeddings.append(generate_embedding(texto))
            metadatas.append({"title": filme.title})
            
    # 4. Salva tudo no ChromaDB
    print("\n💾 Salvando no banco de dados...")
    store_movies(ids, docs, embeddings, metadatas)
    print("✅ Banco populado com sucesso! Sistema pronto para uso.")

if __name__ == "__main__":
    asyncio.run(popular_banco())