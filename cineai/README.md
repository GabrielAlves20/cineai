# CineAI

Sistema de recomendação de filmes usando Busca Semântica (ChromaDB +
Sentence Transformers) e Large Language Models (Groq API), com dados
reais de filmes vindos do TMDB.

> Este repositório contém apenas o **esqueleto inicial** do projeto.
> Nenhuma funcionalidade foi implementada ainda — os arquivos existem
> como estrutura e documentação (docstrings/comentários) do que cada
> um deverá fazer.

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
```

## Próximos passos

1. Copiar `backend/.env.example` para `backend/.env` e preencher as
   chaves da Groq e do TMDB.
2. Instalar as dependências (`pip install -r backend/requirements.txt`).
3. Implementar os serviços (`app/services/`).
4. Implementar o script de ingestão (`app/scripts/ingest_movies.py`)
   e executá-lo para popular o ChromaDB.
5. Implementar as rotas (`app/api/routes/`) e o `main.py`.
6. Implementar o frontend (`index.html`, `style.css`, `api.js`, `app.js`).
