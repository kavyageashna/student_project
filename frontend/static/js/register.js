document.getElementById("registerForm").addEventListener("submit", registerUser);


async function registerUser(event) {

    // Stop normal form submission
    event.preventDefault();

    // Get values from HTML
    let username = document.getElementById("username").value;

    let email = document.getElementById("email").value;

    let password = document.getElementById("password").value;


    // Prepare data
    let data = {
        username: username,
        email: email,
        password: password
    };


    try {

        // Send POST request to Django
        let response = await fetch("/api/register/", {

            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(data)

        });


        // Convert response into JSON
        let result = await response.json();


        // Check response
        if (response.ok) {

            

    alert("Registration successful!");

    window.location.href = "/login/";

}

            

        else {

            document.getElementById("message").textContent =
                JSON.stringify(result);

            console.log(result);

        }

    }

    catch (error) {

        console.log("Error:", error);

        document.getElementById("message").textContent =
            "Something went wrong. Please try again.";

    }

}