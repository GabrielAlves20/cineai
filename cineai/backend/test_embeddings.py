from app.services.embedding_service import generate_embedding
from app.services.vector_store_service import store_movies, search_top_10_similar_movies

def executar_teste():
    print("🎬 Iniciando teste do Motor Semântico do CineAI...\n")

    # 1. Nossa base de filmes fictícia
    filmes_mock = [
        {
            "id": "1", 
            "title": "Matrix", 
            "desc": "Um hacker descobre que a realidade é uma simulação virtual controlada por máquinas.", 
            "genre": "Ficção Científica"
        },
        {
            "id": "2", 
            "title": "O Senhor dos Anéis", 
            "desc": "Um hobbit precisa viajar até um vulcão para destruir um anel mágico e salvar a Terra-Média.", 
            "genre": "Fantasia"
        },
        {
            "id": "3", 
            "title": "Interestelar", 
            "desc": "Astronautas viajam por um buraco de minhoca no espaço buscando um novo planeta para a humanidade.", 
            "genre": "Ficção Científica"
        }
    ]

    # 2. Preparando os dados
    print("🧠 1/3 Gerando embeddings para os filmes (isso pode demorar na 1ª vez)...")
    ids = [f["id"] for f in filmes_mock]
    # O texto que o modelo vai "ler" para entender o filme:
    docs = [f"{f['title']}. {f['desc']} Gênero: {f['genre']}" for f in filmes_mock]
    embeddings = [generate_embedding(doc) for doc in docs]
    metadatas = [{"title": f["title"], "genre": f["genre"]} for f in filmes_mock]

    print(f"✅ Embeddings gerados! O vetor tem {len(embeddings[0])} dimensões.\n")

    # 3. Salvando no ChromaDB
    print("💾 2/3 Salvando no banco de dados ChromaDB...")
    store_movies(ids=ids, documents=docs, embeddings=embeddings, metadatas=metadatas)
    print("✅ Filmes salvos com sucesso!\n")

    # 4. Testando a Busca Semântica
    # Repare que eu não uso nenhuma palavra idêntica ao texto do filme 'Interestelar'
    pergunta_usuario = "quero ver uma viagem cósmica com naves"
    print(f"🔍 3/3 Buscando por: '{pergunta_usuario}'")
    
    vetor_pergunta = generate_embedding(pergunta_usuario)
    resultados = search_top_10_similar_movies(vetor_pergunta)

    print("\n--- 🏆 RESULTADOS DA BUSCA ---")
    # O ChromaDB retorna listas dentro de listas, por isso o índice [0]
    for i in range(len(resultados['ids'][0])):
        filme = resultados['metadatas'][0][i]['title']
        distancia = resultados['distances'][0][i]
        
        # O modelo cosino retorna a "distância" do vetor. Quanto menor o número, mais parecido é o significado.
        print(f"#{i+1} | Filme: {filme} (Distância Matemática: {distancia:.4f})")

if __name__ == "__main__":
    executar_teste()