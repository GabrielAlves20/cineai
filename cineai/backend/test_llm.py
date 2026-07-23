import asyncio
from app.services.llm_service import llm_service
from app.models.movie import Movie

async def executar_teste():
    print("🧠 Iniciando teste do LLM (Groq)...\n")

    pergunta = "Quero um filme filosófico sobre a natureza da realidade"
    print(f"👤 Usuário: '{pergunta}'\n")

    # Simulando 4 filmes que o ChromaDB retornou na Busca Semântica
    filmes_mock = [
        Movie(id=1, title="Matrix", overview="Um hacker descobre que a vida é uma simulação de computador.", genres=["Ficção Científica"], rating=8.7),
        Movie(id=2, title="O Show de Truman", overview="Um vendedor descobre que sua vida inteira é um reality show.", genres=["Drama", "Comédia"], rating=8.2),
        Movie(id=3, title="Velozes e Furiosos", overview="Corridas de rua ilegais e muita ação com carros potentes.", genres=["Ação"], rating=6.8),
        Movie(id=4, title="A Origem (Inception)", overview="Ladrões entram nos sonhos das pessoas para plantar ideias.", genres=["Ficção Científica", "Ação"], rating=8.8)
    ]

    print("🤖 Processando com a Inteligência Artificial (Groq)...\n")
    
    # Chama o LLM passando os filmes simulados
    resultado_json = await llm_service.generate_recommendation(pergunta, filmes_mock)

    print("--- 🏆 RESPOSTA DA IA (Formatada) ---")
    print(f"Texto Geral: {resultado_json.get('recommendation_text')}\n")
    
    for item in resultado_json.get('top_3', []):
        id_escolhido = item['id']
        justificativa = item['justification']
        
        # Só pra pegar o título baseado no ID para ficar bonito no print
        titulo = next(f.title for f in filmes_mock if f.id == id_escolhido)
        print(f"🎬 Filme: {titulo}")
        print(f"💡 Por que? {justificativa}\n")

if __name__ == "__main__":
    asyncio.run(executar_teste())