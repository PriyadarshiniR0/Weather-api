// Example: Add client-side validation
document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector(".search-form");
  const input = document.querySelector("#city");

  form.addEventListener("submit", function (e) {
    if (input.value.trim() === "") {
      e.preventDefault();
      alert("⚠️ Please enter a city name before searching.");
    }
  });
});
document.addEventListener("DOMContentLoaded", function () {
  const form = document.querySelector(".search-form");
  const input = document.querySelector("#city");
  const wrapper = document.getElementById("weather-wrapper");
  const weatherSpan = document.getElementById("weather-type");

  // Form validation
  form.addEventListener("submit", function (e) {
    if (input.value.trim() === "") {
      e.preventDefault();
      alert("⚠️ Please enter a city name before searching.");
    }
  });

  // Change background based on weather
  if (weatherSpan) {
    const weather = weatherSpan.dataset.weather.toLowerCase();

    if (weather.includes("sun") || weather.includes("clear")) {
      wrapper.classList.add("sunny-bg");
    } else if (weather.includes("rain") || weather.includes("drizzle")) {
      wrapper.classList.add("rainy-bg");
    } else if (weather.includes("snow")) {
      wrapper.classList.add("snowy-bg");
    } else if (weather.includes("cloud")) {
      wrapper.classList.add("cloudy-bg");
    }
  }
});
