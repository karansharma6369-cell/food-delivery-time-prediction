
const form = document.getElementById("predictionForm");

const predictBtn = document.getElementById("predictBtn");
const result = document.getElementById("result");
const prediction = document.getElementById("prediction");
const errorMessage = document.getElementById("error");

form.addEventListener("submit", async function (event) {

    event.preventDefault();

    // Hide previous results and errors
    result.classList.add("hidden");
    errorMessage.textContent = "";

    // Collect form data
    const inputData = {
        Distance_km: Number(document.getElementById("distance").value),

        Weather: document.getElementById("weather").value,

        Traffic_Level: document.getElementById("traffic").value,

        Time_of_Day: document.getElementById("time").value,

        Vehicle_Type: document.getElementById("vehicle").value,

        Preparation_Time_min: Number(
            document.getElementById("preparation").value
        ),

        Courier_Experience_yrs: Number(
            document.getElementById("experience").value
        )
    };

    try {

        // Loading state
        predictBtn.disabled = true;
        predictBtn.textContent = "Calculating...";

        // Send request to FastAPI
        const response = await fetch("/predict", {
            method: "POST",

            headers: {
                "Content-Type": "application/json"
            },

            body: JSON.stringify(inputData)
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.detail || "Prediction failed");
        }

        // Display prediction
        prediction.textContent = data.predicted_delivery_time;

        result.classList.remove("hidden");
        result.scrollIntoView({
        behavior: "smooth",
        block: "center"
});
    }

    catch (error) {

        errorMessage.textContent =
            "Error: " + error.message;

        console.error(error);

    }

    finally {

        predictBtn.disabled = false;
        predictBtn.textContent = "Estimate Delivery Time →";

    }

});
