document.getElementById('ingredients-form').addEventListener('submit', async (e) => {
    e.preventDefault();

    const ingredients = document.getElementById('ingredients').value;

    try {
        const response = await fetch('/suggest', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({ prompt: ingredients })
        });

        const data = await response.json();

        // data.suggestion devrait être un array de recettes
        const recipesDiv = document.getElementById('recipes');
        recipesDiv.innerHTML = ''; // vider les anciennes cartes

        // ici on suppose que OpenAI renvoie un array JSON de 3 recettes
        data.suggestion.forEach(recipe => {
            const card = document.createElement('div');
            card.classList.add('col');

            card.innerHTML = `
                <div class="card h-100">
                    <div class="card-body">
                        <h5 class="card-title">${recipe.title}</h5>
                        <p class="card-text">${recipe.ingredients.join(', ')}</p>
                        <p class="card-text"><small class="text-muted">${recipe.instructions}</small></p>
                    </div>
                </div>
            `;
            recipesDiv.appendChild(card);
        });

    } catch (err) {
        console.error(err);
        alert('Erreur lors de la récupération des recettes');
    }
});
