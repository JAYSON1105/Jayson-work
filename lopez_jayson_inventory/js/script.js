document.getElementById("loginForm").addEventListener("submit", function(event) {
    event.preventDefault();

    const validusername = "admin";
    const validPassword = "pass123";

    let username = document.getElementById("username").value;
    let password = document.getElementById("password").value;
    let errorMessage = document.getElementById("error-message");

    if (username === validusername && password === validPassword) {
        errorMessage.style.color = "green";
        errorMessage.textContent = "Login successful!";
        errorMessage.style.display = "block";
        setTimeout(() => {
            window.location.href = "dashboard.html";
        }, 1000);
    } else {
        errorMessage.style.color = "red";
        errorMessage.textContent = "Invalid username or password.";
        errorMessage.style.display = "block";
    }
});