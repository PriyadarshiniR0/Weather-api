

document.addEventListener("DOMContentLoaded", function () {

    // Highlight search input when focused
    const cityInput = document.getElementById("city");
    if (cityInput) {
        cityInput.addEventListener("focus", () => {
            cityInput.style.border = "2px solid #007bff";
            cityInput.style.boxShadow = "0px 0px 10px rgba(0,123,255,0.5)";
        });
        cityInput.addEventListener("blur", () => {
            cityInput.style.border = "1px solid #ccc";
            cityInput.style.boxShadow = "none";
        });
    }

    // Small animation on buttons
    const buttons = document.querySelectorAll(".btn");
    buttons.forEach(btn => {
        btn.addEventListener("mouseenter", () => {
            btn.style.transform = "scale(1.05)";
        });
        btn.addEventListener("mouseleave", () => {
            btn.style.transform = "scale(1)";
        });
    });

    // Show alert if search form is empty
    const searchForm = document.querySelector("form");
    if (searchForm) {
        searchForm.addEventListener("submit", (e) => {
            if (cityInput && cityInput.value.trim() === "") {
                e.preventDefault();
                alert("⚠️ Please enter a city name before searching.");
            }
        });
    }

    // Fade-in animation for weather card (if present)
    const weatherCard = document.querySelector(".card");
    if (weatherCard) {
        weatherCard.style.opacity = 0;
        weatherCard.style.transition = "opacity 1s ease-in-out";
        setTimeout(() => {
            weatherCard.style.opacity = 1;
        }, 300);
    }
});
// Simple interactive effect for welcome text
document.addEventListener("DOMContentLoaded", () => {
  const welcomeBox = document.querySelector(".welcome-box");
  if (welcomeBox) {
    welcomeBox.style.opacity = "0";
    welcomeBox.style.transform = "translateY(20px)";
    setTimeout(() => {
      welcomeBox.style.transition = "all 0.8s ease";
      welcomeBox.style.opacity = "1";
      welcomeBox.style.transform = "translateY(0)";
    }, 200);
  }
});
