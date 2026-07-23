"""
embedding_service.py

Responsável exclusivamente por transformar texto em vetores
numéricos (embeddings), usando a biblioteca Sentence Transformers.

Usado em dois momentos:
1. Na ingestão (scripts/ingest_movies.py): gera o embedding de
   cada filme a partir de seu texto descritivo.
2. Na busca (services/recommendation_service.py): gera o embedding
   da query digitada pelo usuário.

Responsabilidades (a implementar):
- Carregar o modelo definido em core/config.py (EMBEDDING_MODEL_NAME)
  uma única vez (evitar recarregar a cada chamada).
- Expor uma função/método que recebe um texto (ou lista de textos)
  e retorna o(s) vetor(es) correspondente(s).

Importante: o mesmo modelo deve ser usado tanto na ingestão quanto
na busca, para garantir que os vetores estejam no mesmo espaço
semântico e possam ser comparados entre si.
"""

# TODO: importar SentenceTransformer
# TODO: carregar modelo a partir de settings.EMBEDDING_MODEL_NAME
# TODO: definir função generate_embedding(text) / generate_embeddings(texts)
