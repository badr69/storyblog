document.addEventListener("DOMContentLoaded", () => {
    const container = document.getElementById("posts-container");

    // TODO: Récupérer les posts depuis l'API
    fetch("/api/posts")
        .then(response => response.json())
        .then(posts => {
            if (posts.length === 0) {
                container.innerHTML = "<p class='text-center'>Aucun post disponible.</p>";
                return;
            }

            posts.forEach(post => {
                // TODO: Créer la card pour chaque post
                const card = document.createElement("div");
                card.className = "card mb-4 shadow-sm";

                // TODO: Ajouter contenu de la card avec lien détails et bouton signaler
                card.innerHTML = `
                    <div class="card-body">
                        <h5 class="card-title">${post.title}</h5>
                        <p class="card-text">${post.content}</p>
                        <!-- Lien vers les détails du post -->
                        <a href="/posts/${post.id}" class="btn btn-primary btn-sm">Voir détails</a>
                        <!-- Bouton signaler abus -->
                        <button class="btn btn-danger btn-sm ms-2" onclick="signalAbuse(${post.id})">Signaler abus</button>
                    </div>
                `;

                container.appendChild(card);
            });
        })
        .catch(error => {
            console.error("Erreur lors du chargement des posts :", error);
            container.innerHTML = "<p class='text-danger text-center'>Erreur de chargement des posts.</p>";
        });
});

// TODO: Fonction pour signaler un abus
function signalAbuse(postId) {
    // FIXME: Ajouter authentification si nécessaire
    fetch(`/posts/${postId}/report`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reason: "contenu abusif" }) // TODO: Permettre choix du motif
    })
    .then(response => {
        if (response.ok) {
            alert("Merci ! Le post a été signalé.");
        } else {
            alert("Erreur lors du signalement.");
        }
    })
    .catch(error => {
        console.error("Erreur:", error);
        alert("Erreur réseau.");
    });
}


// document.addEventListener("DOMContentLoaded", () => {
//     const container = document.getElementById("posts-container");
//
//     // Récupérer les posts depuis l'API
//     fetch("/api/posts")
//         .then(response => response.json())
//         .then(posts => {
//             if (posts.length === 0) {
//                 container.innerHTML = "<p class='text-center'>Aucun post disponible.</p>";
//                 return;
//             }
//
//             posts.forEach(post => {
//                 // Créer la card pour chaque post
//                 const card = document.createElement("div");
//                 card.className = "card mb-4 shadow-sm";
//
//                 card.innerHTML = `
//                     <div class="card-body">
//                         <h5 class="card-title">${post.title}</h5>
//                         <p class="card-text">${post.content}</p>
//                     </div>
//                 `;
//
//                 container.appendChild(card);
//             });
//         })
//         .catch(error => {
//             console.error("Erreur lors du chargement des posts :", error);
//             container.innerHTML = "<p class='text-danger text-center'>Erreur de chargement des posts.</p>";
//         });
// });
