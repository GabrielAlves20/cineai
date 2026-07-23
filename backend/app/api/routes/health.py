"""
health.py

Endpoint de verificação de saúde da aplicação.
"""
from fastapi import APIRouter

router = APIRouter()

@router.get("/", summary="Checagem de Saúde do Sistema")
async def health_check():
    """Retorna o status da API e futuramente das conexões com ChromaDB/Groq/TMDB."""
    return {
        "status": "online",
        "services": {
            "api": "ok",
            "chromadb": "pending_implementation",
            "llm": "pending_implementation"
        }
    }