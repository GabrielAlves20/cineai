from pydantic import BaseModel
from typing import List, Optional

class Movie(BaseModel):
    """Representação interna de um filme no sistema."""
    id: int
    title: str
    overview: str
    genres: List[str]
    poster_path: Optional[str] = None
    rating: Optional[float] = None
    release_year: Optional[int] = None
    justification: Optional[str] = None # <- Novo campo adicionado!