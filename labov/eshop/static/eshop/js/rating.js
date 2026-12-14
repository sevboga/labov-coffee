//rate wiht fetch
const rating_box = document.querySelector("#rating_stars");

//filling the star to the number sellected
function show_stars(number){
    document.querySelectorAll(".rating_star i").forEach((star, index) => { star.className = index < number ? "bi bi-star-fill" : "bi bi-star"; });
}

if (rating_box) {
    show_stars(rating_box.dataset.stars);

    document.querySelectorAll(".rating_star").forEach(button => {
        button.addEventListener("click", () => {
            const data = new FormData();
            data.append("stars", button.dataset.value);
            data.append("csrfmiddlewaretoken", rating_box.querySelector("[name=csrfmiddlewaretoken]").value);

            fetch(rating_box.dataset.url , { method: "POST", body: data})
            .then(response => response.json())
            .then(result => {
                if (result.error) {
                    alert(result.error);
                } else {
                    show_stars(result.stars);
                    document.querySelector("#rating_average").innerHTML = `<i class="bi bi-star-fill text-gold"></i> ${result.average} / 5 (${result.count} ratings)`;
                }
            });
        });
    });
}