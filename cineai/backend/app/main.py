"""
main.py

Ponto de entrada da aplicação FastAPI.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.core.config import settings
from app.core.exceptions import CineAIException, cineai_exception_handler
from app.api.routes import health, search, movies

def create_app() -> FastAPI:
    # 1. Configuração do App e do Swagger Automático
    app = FastAPI(
        title=settings.PROJECT_NAME,
        version=settings.VERSION,
        description=settings.DESCRIPTION,
        docs_url="/docs", # URL do Swagger
        redoc_url="/redoc" # URL do ReDoc
    )

    # 2. Configuração de CORS
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # 3. Tratamento de Exceções customizadas
    app.add_exception_handler(CineAIException, cineai_exception_handler)

    # 4. Inclusão das Rotas
    app.include_router(health.router, prefix="/health", tags=["Health"])
    app.include_router(search.router, prefix="/api/search", tags=["Search"])
    app.include_router(movies.router, prefix="/api/movies", tags=["Movies"])

    return app

app = create_app()

# TODO: Eventos de startup/shutdown para inicializar o cliente do ChromaDB
@app.on_event("startup")
async def startup_event():
    print(f"[{settings.PROJECT_NAME}] Inicializando serviços...")

@app.on_event("shutdown")
async def shutdown_event():
    print(f"[{settings.PROJECT_NAME}] Encerrando serviços...")