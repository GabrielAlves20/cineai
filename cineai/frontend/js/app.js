/*
  app.js

  Lógica de interface do CineAI: captura interação do usuário,
  chama as funções de api.js e renderiza os resultados na tela.


*/
document.addEventListener('DOMContentLoaded', () => {
    const searchInput = document.getElementById('search-input');
    const searchBtn = document.getElementById('search-btn');
    const loadingDiv = document.getElementById('loading');
    const resultsSection = document.getElementById('results-section');
    const aiIntroText = document.getElementById('ai-intro-text');
    const movieGrid = document.getElementById('movie-grid');

    // Executa a busca ao clicar no botão
    searchBtn.addEventListener('click', handleSearch);

    // Permite buscar apertando "Enter" (sem o Shift)
    searchInput.addEventListener('keypress', (e) => {
        if (e.key === 'Enter' && !e.shiftKey) {
            e.preventDefault();
            handleSearch();
        }
    });

    async function handleSearch() {
        const query = searchInput.value.trim();
        
        if (!query) {
            alert("Por favor, descreva o que você quer assistir!");
            return;
        }

        // Esconde resultados anteriores e mostra o loading animado
        resultsSection.classList.add('hidden');
        loadingDiv.classList.remove('hidden');
        movieGrid.innerHTML = ''; // Limpa o grid

        try {
            // Chama a função isolada no api.js
            const data = await fetchMovieRecommendations(query);
            
            // Renderiza os dados na tela
            renderResults(data);
            
        } catch (error) {
            alert(`Erro na busca: ${error.message}`);
        } finally {
            // Esconde o loading, independentemente de sucesso ou erro
            loadingDiv.classList.add('hidden');
        }
    }

    function renderResults(data) {
        // Preenche o texto introdutório da Inteligência Artificial
        aiIntroText.textContent = data.recommendation_text;

        // Itera sobre a lista de filmes retornada pela API
        data.movies.forEach(movie => {
            // Fallback de imagem caso o filme não tenha pôster
            const posterUrl = movie.poster_path ? movie.poster_path : 'https://via.placeholder.com/500x750?text=Sem+P%C3%B4ster';
            const year = movie.release_year ? movie.release_year : 'N/A';
            const genres = movie.genres.length > 0 ? movie.genres.slice(0, 2).join(', ') : 'Desconhecido';
            
            // Monta o Card do filme com o HTML estruturado
            const card = document.createElement('div');
            card.className = 'movie-card';
            card.innerHTML = `
                <div class="poster-wrapper">
                    <img src="${posterUrl}" alt="Pôster de ${movie.title}" loading="lazy">
                    <div class="rating-badge">
                        <i class="ph-fill ph-star"></i>
                        <span>${movie.rating.toFixed(1)}</span>
                    </div>
                </div>
                <div class="card-content">
                    <h3 class="card-title" title="${movie.title}">${movie.title}</h3>
                    <div class="card-meta">
                        <span>${year}</span>
                        <span>${genres}</span>
                    </div>
                    <div class="ai-justification">
                        ${movie.justification || 'Este filme tem uma forte similaridade semântica com o que você pediu.'}
                    </div>
                </div>
            `;
            movieGrid.appendChild(card);
        });

        // Revela a seção de resultados com animação de FadeIn (CSS)
        resultsSection.classList.remove('hidden');
        
        // Rola a página suavemente para os resultados
        resultsSection.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }
});
