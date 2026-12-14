// data as json
const form = document.querySelector("#analytics_form");

//draw barchart replacing the previous
function draw(id, labels, values) {
    if (Chart.getChart(id)){
        Chart.getChart(id).destroy();
    }
    new Chart(id, {
        type: "bar",
        data: { labels: labels, datasets: [{ data: values, backgroundColor: "#056839" }] },
        options: { plugins: { legend: { display: false } } }
    });
}
//data with filters
function load_data() {
    fetch(form.dataset.url + "?" + new URLSearchParams(new FormData(form)))
        .then(response => response.json())
        .then(data => {
            draw("selling_chart", data.best_selling.map(row => row.product__name), data.best_selling.map(row => row.sold));
            draw("rated_chart", data.top_rated.map(row => row.name), data.top_rated.map(row => row.average));
            draw("views_chart", data.viewed.map(row => row.product__subcategory__category__name), data.viewed.map(row => row.total));
            //no sales
            document.querySelector("#no_sales_list").textContent = data.no_sales.join(", ");
        });
}
form.addEventListener("submit", event => {
    event.preventDefault();
    load_data();
});
load_data();

//date validation, the date to cannot be before the from
document.querySelector("#start").addEventListener("change", event => {
    document.querySelector("#end").min = event.target.value;
});
document.querySelector("#end").addEventListener("change", event => {
    document.querySelector("#start").max = event.target.value;
});