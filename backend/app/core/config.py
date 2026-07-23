"""
config.py

Responsável por carregar e centralizar todas as configurações
da aplicação a partir de variáveis de ambiente (.env).
"""
from pydantic_settings import BaseSettings
from typing import List

class Settings(BaseSettings):
    # Configurações Gerais
    PROJECT_NAME: str = "CineAI"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "API para recomendação de filmes usando RAG (Retrieval-Augmented Generation)"
    
    # APIs Externas
    GROQ_API_KEY: str = ""
    TMDB_API_KEY: str = ""
    
    # Configurações do Sistema
    CHROMA_DB_PATH: str = "./data/chroma_db"
    EMBEDDING_MODEL_NAME: str = "all-MiniLM-L6-v2"
    DEFAULT_TOP_K: int = 5
    
    # CORS
    ALLOWED_ORIGINS: str = "*"

    @property
    def cors_origins(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",")]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

# Instância global de configurações
settings = Settings()