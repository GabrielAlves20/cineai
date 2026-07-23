"""
llm_service.py

Responsável por toda a comunicação com a API da Groq (LLM).

Responsabilidades (a implementar):
- Autenticar as requisições usando GROQ_API_KEY (core/config.py).
- Montar o prompt que combina:
    * a query original do usuário
    * os filmes recuperados do ChromaDB (contexto)
- Enviar o prompt ao modelo da Groq e retornar o texto gerado
  (a explicação/recomendação em linguagem natural).
- Garantir que a resposta gerada seja ancorada apenas nos filmes
  fornecidos como contexto (evitar alucinação de filmes inexistentes
  na base).

Este serviço não conhece ChromaDB, TMDB ou embeddings diretamente —
ele recebe o contexto já pronto e apenas interage com a Groq.
"""

# TODO: importar cliente oficial da Groq (biblioteca "groq")
# TODO: instanciar client Groq usando settings.GROQ_API_KEY
# TODO: definir função build_prompt(user_query, retrieved_movies)
# TODO: definir função async generate_recommendation_text(prompt)
