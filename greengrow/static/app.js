document.addEventListener("DOMContentLoaded", () => {
  const form = document.getElementById("suggestForm");
  const result = document.getElementById("result");
  const error = document.getElementById("error");

  form.addEventListener("submit", async (e) => {
    e.preventDefault();
    result.classList.add("hidden");
    error.classList.add("hidden");

    const crop = document.getElementById("crop").value;
    const soil = document.getElementById("soil").value;
    const area = document.getElementById("area").value;

    try {
      const res = await fetch("/api/suggest", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ crop, soil, area }),
      });

      const data = await res.json();
      document.getElementById("r-crop").textContent = data.crop;
      document.getElementById("r-soil").textContent = data.soil;
      document.getElementById("r-fert").textContent = data.fertilizer;
      document.getElementById("r-qty").textContent = data.quantity;
      document.getElementById("r-npk").textContent = data.npk;
      document.getElementById("r-tip").textContent = data.eco_tip;
      result.classList.remove("hidden");
    } catch {
      error.textContent = "Something went wrong.";
      error.classList.remove("hidden");
    }
  });
});
