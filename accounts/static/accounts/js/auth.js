// Small interactions for the form: tabs, password visibility and strength.
document.addEventListener("DOMContentLoaded", function () {
    const tabs = document.querySelectorAll(".tab-button");
    const forms = document.querySelectorAll(".auth-form");

    tabs.forEach(function (tab) {
        tab.addEventListener("click", function () {
            const selected = tab.dataset.tab;
            tabs.forEach(function (item) {
                const active = item === tab;
                item.classList.toggle("active", active);
                item.setAttribute("aria-selected", active ? "true" : "false");
            });
            forms.forEach(function (form) {
                form.classList.toggle("visible", form.id === selected + "-form");
            });
        });
    });

    document.querySelectorAll(".toggle-password").forEach(function (button) {
        button.addEventListener("click", function () {
            const input = button.parentElement.querySelector("input");
            const show = input.type === "password";
            input.type = show ? "text" : "password";
            button.setAttribute("aria-label", show ? "Hide password" : "Show password");
            button.innerHTML = show
                ? '<i class="fa-regular fa-eye-slash"></i>'
                : '<i class="fa-regular fa-eye"></i>';
        });
    });

    const password = document.querySelector("#signup-form input[name='password1']");
    const fill = document.getElementById("strength-fill");
    const label = document.getElementById("strength-label");

    if (password && fill && label) {
        password.addEventListener("input", function () {
            const value = password.value;
            let score = 0;
            if (value.length >= 8) score++;
            if (/[a-z]/.test(value) && /[A-Z]/.test(value)) score++;
            if (/[0-9]/.test(value)) score++;
            if (/[^A-Za-z0-9]/.test(value)) score++;

            const levels = [
                { width: "0%", text: "Password strength", color: "#eceef2" },
                { width: "33%", text: "Weak", color: "#e16b6b" },
                { width: "66%", text: "Fair", color: "#e4ad45" },
                { width: "100%", text: "Strong", color: "#3aa779" }
            ];
            const level = value.length === 0 ? levels[0] : levels[Math.min(score, 3)];
            fill.style.width = level.width;
            fill.style.backgroundColor = level.color;
            label.textContent = level.text;
        });
    }
});
