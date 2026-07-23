# CineAI - Motor de Recomendação Semântica

![Python](https://img.shields.io/badge/Python-3.11+-blue.svg)
![FastAPI](https://img.shields.io/badge/FastAPI-0.109+-009688.svg)
![Groq](https://img.shields.io/badge/Groq-LLaMA_3-orange.svg)
![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-FF69B4.svg)
![VanillaJS](https://img.shields.io/badge/Frontend-Vanilla_JS-F7DF1E.svg)

O **CineAI** é uma aplicação web de inteligência artificial que revoluciona a forma de descobrir filmes. Utilizando o padrão **RAG (Retrieval-Augmented Generation)**, ele permite que o usuário pesquise filmes descrevendo sentimentos, climas ou cenários em linguagem natural, indo muito além das buscas tradicionais por título ou gênero.

## Como Funciona a Arquitetura (Pipeline RAG)

1. **Vetorização:** A frase do usuário ("Quero um filme filosófico sobre o espaço") é convertida em um vetor denso através de modelos *Sentence Transformers*.
2. **Busca Semântica:** O *ChromaDB* calcula a Similaridade do Cosseno e recupera as obras matematicamente mais próximas no espaço multidimensional.
3. **Curadoria com IA Generativa:** A lista de candidatos é injetada via prompt no LLM (*Groq API*), que atua como um crítico de cinema, selecionando os melhores filmes e gerando uma justificativa única para o usuário.
4. **Enriquecimento:** Os pôsteres e notas oficiais são recuperados via *TMDB API*.

## Estrutura do Projeto

```text
cineai/
├── backend/
│   ├── app/
│   │   ├── api/routes/        # Endpoints REST (Search, Movies, Health)
│   │   ├── core/              # Configurações globais, variáveis de ambiente (.env) e Exceções
│   │   ├── models/            # Pydantic Schemas e Entidades de Domínio
│   │   ├── services/          # Regras de negócio (LLM, TMDB, Embeddings, Chroma)
│   │   └── scripts/           # Ingestão de dados do catálogo
│   └── data/chroma_db/        # Persistência do banco vetorial local
└── frontend/
    ├── css/style.css          # Design responsivo Dark Theme / Glassmorphism
    ├── js/                    # Integração com API nativa via Fetch
    └── index.html             # UI minimalista sem frameworks pesados