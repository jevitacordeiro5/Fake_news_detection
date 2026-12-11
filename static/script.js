
const newsInput = document.getElementById("newsInput");

newsInput.addEventListener("input", function () {
    document.getElementById("charCount").textContent =
        this.value.length + " characters";
});

async function checkNews() {

    const news = newsInput.value.trim();

    const result = document.getElementById("result");
    const error = document.getElementById("error");
    const loading = document.getElementById("loading");
    const button = document.getElementById("checkBtn");

    result.hidden = true;
    error.hidden = true;

    if (news.length === 0) {
        error.textContent = "Please enter a news article.";
        error.hidden = false;
        return;
    }

    loading.hidden = false;
    button.disabled = true;

    try {

        const response = await fetch("/predict", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                news: news
            })
        });

        const data = await response.json();

        if (!response.ok) {
            throw new Error(data.error || "Prediction failed.");
        }

        document.getElementById("prediction").textContent =
            data.prediction;

        document.getElementById("confidence").textContent =
            "Model confidence score: " + data.confidence + "%";

        result.hidden = false;

        const heading = document.getElementById("prediction");

        if (data.prediction === "Fake News") {
            heading.style.color = "#f87171";
        } else {
            heading.style.color = "#4ade80";
        }

    } catch (err) {

        error.textContent = err.message;
        error.hidden = false;

    } finally {

        loading.hidden = true;
        button.disabled = false;
    }
}

function clearNews() {

    newsInput.value = "";

    document.getElementById("charCount").textContent =
        "0 characters";

    document.getElementById("result").hidden = true;
    document.getElementById("error").hidden = true;
}
