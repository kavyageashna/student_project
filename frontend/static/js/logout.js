document.getElementById("logoutBtn").addEventListener("click", logout);

async function logout() {

    console.log("Logout button clicked");

    const refreshToken = localStorage.getItem("refresh_token");

    console.log("Refresh token:", refreshToken);

    const response = await fetch("/api/logout/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            refresh: refreshToken
        })
    });

    console.log("Response status:", response.status);

    if (response.ok) {

        localStorage.removeItem("access_token");
        localStorage.removeItem("refresh_token");

        console.log("Redirecting to login");

        window.location.href = "/login/";

    } else {
        console.log("Logout failed");
        console.log(await response.text());
    }
}