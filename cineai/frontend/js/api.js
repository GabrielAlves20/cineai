/*
  api.js

  Camada isolada de comunicação com o backend (FastAPI).
  Nenhuma manipulação de DOM deve acontecer neste arquivo —
  apenas funções que fazem fetch() e retornam dados.

*/

// URL base do nosso backend rodando localmente
const API_BASE_URL = 'http://127.0.0.1:8000/api';

/**
 * Envia a busca do usuário para a IA.
 * @param {string} query - O texto digitado pelo usuário.
 * @returns {Promise<Object>} - O JSON com a recomendação da IA e a lista de filmes.
 */
async function fetchMovieRecommendations(query) {
    try {
        const response = await fetch(`${API_BASE_URL}/search/`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Accept': 'application/json'
            },
            body: JSON.stringify({
                query: query,
                top_k: 5
            })
        });

        if (!response.ok) {
            const errorData = await response.json();
            throw new Error(errorData.message || 'Erro ao processar a requisição.');
        }

        return await response.json();
    } catch (error) {
        console.error("Erro na API:", error);
        throw error;
    }
}