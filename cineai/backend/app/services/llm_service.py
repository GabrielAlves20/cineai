"""
llm_service.py

Responsável por toda a comunicação com a API da Groq (LLM).
"""

import json
from groq import AsyncGroq
from typing import List
from app.core.config import settings
from app.core.exceptions import CineAIException
from app.models.movie import Movie

class LLMService:
    def __init__(self):
        self.api_key = settings.GROQ_API_KEY
        if not self.api_key:
            print("⚠️ AVISO: GROQ_API_KEY não configurada no arquivo .env!")
            
        # Utilizamos o cliente Assíncrono para não bloquear o FastAPI
        self.client = AsyncGroq(api_key=self.api_key)
        # O LLaMA 3 (8B) é extremamente rápido e excelente para seguir formatos JSON
        self.model = "llama-3.1-8b-instant" 

    def _build_context(self, movies: List[Movie]) -> str:
        """
        Transforma a lista de filmes retornada pelo ChromaDB em uma string formatada
        para o LLM ler e entender.
        """
        context_lines = []
        for i, movie in enumerate(movies):
            genres_str = ", ".join(movie.genres)
            context_lines.append(
                f"[{i+1}] ID: {movie.id} | Título: {movie.title} | Nota: {movie.rating}/10\n"
                f"Gêneros: {genres_str}\n"
                f"Sinopse: {movie.overview}\n"
            )
        return "\n".join(context_lines)

    async def generate_recommendation(self, user_query: str, retrieved_movies: List[Movie]) -> dict:
        """
        Envia o contexto e a pergunta para o Groq, exigindo uma resposta em JSON.
        """
        if not retrieved_movies:
            return {
                "recommendation_text": "Não encontrei filmes para essa busca.",
                "top_3": []
            }

        context = self._build_context(retrieved_movies)

        # 1. O System Prompt (A Regra)
        system_prompt = (
            "Você é um curador de cinema especialista. "
            "Sua tarefa é analisar os filmes fornecidos no contexto e escolher EXATAMENTE "
            "os 2 que melhor respondem ao pedido do usuário.\n\n"
            "REGRAS CRÍTICAS:\n"
            "1. VOCÊ SÓ PODE ESCOLHER FILMES PRESENTES NO CONTEXTO. JAMAIS invente um filme.\n"
            "2. Justifique o motivo de cada escolha ligando a sinopse ao pedido do usuário.\n"
            "3. Retorne OBRIGATORIAMENTE um JSON válido com a exata estrutura abaixo:\n"
            "{\n"
            '  "recommendation_text": "Um parágrafo amigável introduzindo suas escolhas.",\n'
            '  "selected_movies": [\n'  # <--- CHAVE GENÉRICA (nunca mais vai quebrar)
            '    {"id": <ID_DO_FILME_AQUI>, "justification": "<SUA_JUSTIFICATIVA_AQUI>"}\n'
            "  ]\n"
            "}"
        )

        # 2. O User Prompt (Os Dados)
        user_prompt = (
            f"PEDIDO DO USUÁRIO: '{user_query}'\n\n"
            f"FILMES DISPONÍVEIS (CONTEXTO):\n{context}"
        )

        try:
            response = await self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt}
                ],
                # Essa flag é o segredo: ela trava o modelo para só gerar JSON!
                response_format={"type": "json_object"}, 
                temperature=0.3, # Baixa temperatura = respostas mais focadas e menos "criativas"
            )

            # Extrai o texto da resposta e converte de String para um Dicionário Python
            raw_json = response.choices[0].message.content
            return json.loads(raw_json)

        except Exception as e:
            raise CineAIException(
                message="Falha ao gerar recomendação com a IA.",
                status_code=500,
                details={"error": str(e)}
            )

# Instância única para uso nas rotas/orquestrador
llm_service = LLMService()