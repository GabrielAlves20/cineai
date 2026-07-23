# CineAI

Sistema de recomendação de filmes usando Busca Semântica (ChromaDB +
Sentence Transformers) e Large Language Models (Groq API), com dados
reais de filmes vindos do TMDB.

## Stack

- Backend: Python + FastAPI
- Busca vetorial: ChromaDB
- Embeddings: Sentence Transformers
- LLM: Groq API
- Dados de filmes: TMDB API
- Frontend: HTML + CSS + JavaScript puro

## Estrutura do projeto

```
cineai/
├── backend/
│   ├── app/
│   │   ├── api/routes/       -> endpoints HTTP (search, movies, health)
│   │   ├── core/              -> configurações (.env, settings)
│   │   ├── services/          -> integrações (ChromaDB, Groq, TMDB, embeddings)
│   │   ├── models/             -> schemas Pydantic e modelos de domínio
│   │   ├── scripts/            -> ingestão de dados (popular o ChromaDB)
│   │   └── main.py             -> ponto de entrada da API
│   ├── data/chroma_db/         -> dados persistidos do ChromaDB
│   ├── .env.example
│   └── requirements.txt
│
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/ (api.js, app.js)
│
└── README.md
