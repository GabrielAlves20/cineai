"""
embedding_service.py

Responsável exclusivamente por transformar texto em vetores
numéricos (embeddings), usando a biblioteca Sentence Transformers.

Usado em dois momentos:
1. Na ingestão (scripts/ingest_movies.py): gera o embedding de
   cada filme a partir de seu texto descritivo.
2. Na busca (services/recommendation_service.py): gera o embedding
   da query digitada pelo usuário.
"""

from sentence_transformers import SentenceTransformer
from app.core.config import settings

# Carregamos o modelo em escopo global (Singleton).
# Isso garante que o modelo seja baixado e colocado na memória RAM 
# apenas uma vez quando o FastAPI iniciar, evitando lentidão nas requisições.
print(f"Carregando modelo de embeddings: {settings.EMBEDDING_MODEL_NAME}...")
try:
    model = SentenceTransformer(settings.EMBEDDING_MODEL_NAME)
except Exception as e:
    print(f"Erro ao carregar o modelo: {e}")
    model = None

def generate_embedding(text: str) -> list[float]:
    """
    Recebe um texto em linguagem natural e gera seu vetor (embedding).
    """
    if not model:
        raise RuntimeError("O modelo de embedding não foi carregado corretamente.")
    
    # O método encode gera um numpy array. 
    # Convertemos para uma lista de floats padrão do Python para compatibilidade com o ChromaDB.
    embedding = model.encode(text)
    return embedding.tolist()
