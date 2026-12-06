// Local development: API defaults to http://127.0.0.1:8000.
// Change this to your deployed backend URL when hosting the frontend separately.
const API_URL = "http://127.0.0.1:8000";

const form = document.getElementById("wellness-form");
const button = document.getElementById("submit-btn");
const errorBox = document.getElementById("error");

form.addEventListener("submit", async (event) => {
  event.preventDefault();
  errorBox.textContent = "";
  button.disabled = true;
  button.textContent = "Calculating…";

  const formData = new FormData(form);
  const data = Object.fromEntries(formData.entries());
  ["age", "unlocks"].forEach((key) => data[key] = Number(data[key]));
  ["screen_time", "study_hours", "activity_hours", "sleep_hours"]
    .forEach((key) => data[key] = Number(data[key]));

  try {
    const response = await fetch(`${API_URL}/predict`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(data)
    });
    const result = await response.json();
    if (!response.ok || result.error) throw new Error(result.detail?.[0]?.msg || result.error || "Could not calculate the score.");
    document.getElementById("score").innerHTML = `${result.predicted_score.toFixed(1)} <small>/ 10</small>`;
    document.getElementById("range").textContent = `${result.range} — ${result.note}`;
  } catch (error) {
    errorBox.textContent = `Error: ${error.message}. Check that the backend is running and API_URL is correct.`;
  } finally {
    button.disabled = false;
    button.textContent = "Read my signal";
  }
});
