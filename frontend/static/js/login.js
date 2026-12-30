document.getElementById("loginForm")
.addEventListener("submit", loginUser);


async function loginUser(event) {

    event.preventDefault();

    let username = document.getElementById("username").value;

    let password = document.getElementById("password").value;


    let data = {
        username: username,
        password: password
    };


    try {

        let response = await fetch("/api/login/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });


        let result = await response.json();


        if (response.ok) {

            localStorage.setItem("access_token", result.access);

            localStorage.setItem("refresh_token", result.refresh);

            alert("Login successful!");

            window.location.href = "/dashboard/";

        }

        else {

            document.getElementById("message").textContent =
                JSON.stringify(result);

        }

    }

    catch (error) {

        console.log(error);

    }

}