"""
schemas.py

Modelos Pydantic que definem os contratos de entrada e saída
da API (request/response). Usados diretamente pelas rotas em
app/api/routes/ para validação automática do FastAPI.
"""
from pydantic import BaseModel, Field
from typing import List
from app.models.movie import Movie

class SearchRequest(BaseModel):
    query: str = Field(..., description="Descrição em linguagem natural do que deseja assistir", min_length=3)
    top_k: int = Field(default=5, description="Quantidade de filmes para retornar", ge=1, le=20)

class SearchResponse(BaseModel):
    recommendation_text: str = Field(..., description="Texto gerado pela IA explicando as recomendações")
    movies: List[Movie] = Field(default_factory=list, description="Lista de filmes embasando a resposta")

class ErrorResponse(BaseModel):
    error: bool
    message: str
