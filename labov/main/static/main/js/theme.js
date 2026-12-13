// dark mode / from light to dark & vice versa
const theme_button = document.querySelector("#theme_button");
const html_element = document.querySelector("html");

// the paths are taken fom the layout.html directly {%static%}, avoifing the hard copying and less altering in future changes
const logo_light = theme_button.dataset.light;
const logo_dark = theme_button.dataset.dark;

function changeTheme(theme) {
    html_element.setAttribute("data-bs-theme", theme);
    //save theme on localstorage
    localStorage.setItem("theme", theme);

    //changing logos
    document.querySelectorAll(".site_logo").forEach(logo => {
        if (theme === "dark") {
            logo.setAttribute("src", logo_dark);
        }
        else {
            logo.setAttribute("src", logo_light);
        }
    });

    //theme button
    if (theme === "dark") {
        theme_button.innerHTML = '<i class="bi bi-sun-fill"></i>';
        theme_button.setAttribute("aria-label", "Switch theme to light mode");
    }
    else {
        theme_button.innerHTML = '<i class="bi bi-moon-fill"></i>';
        theme_button.setAttribute("aria-label", "Switch theme to dark mode");
    }
}
//click buttn
theme_button.addEventListener("click", () => {
    if (html_element.getAttribute("data-bs-theme") === "dark") {
            changeTheme("light");
        }
        else {
            changeTheme("dark");
        }
});

//load last saved theme
const saved_theme = localStorage.getItem("theme") || "light";
changeTheme(saved_theme);

//indicating the current tab
document.querySelectorAll(".labov-navbar .nav-link").forEach(link => {
    if (link.getAttribute("href") === location.pathname) {
        link.classList.add("active");
        link.setAttribute("aria-current", "page");
    }
});

//message toast: appear for 3sec
document.querySelectorAll(".toast").forEach(toast => {
    new bootstrap.Toast(toast, {delay: 3000}).show();
});

//quantity udate

document.querySelectorAll(".quantity_input").forEach(input => {
    input.addEventListener("change", () => {
        input.form.submit();
    });
});