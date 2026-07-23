from fastapi import Request
from fastapi.responses import JSONResponse

class CineAIException(Exception):
    """Exceção base customizada para a aplicação."""
    def __init__(self, message: str, status_code: int = 400, details: dict = None):
        self.message = message
        self.status_code = status_code
        self.details = details or {}

async def cineai_exception_handler(request: Request, exc: CineAIException):
    """Handler global para formatar as exceções customizadas em JSON."""
    return JSONResponse(
        status_code=exc.status_code,
        content={
            "error": True,
            "message": exc.message,
            "details": exc.details,
            "path": request.url.path
        }
    )