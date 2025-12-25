// ==========================
// AI PROMPT BANK – main.js
// ==========================

// Küçük yardımcı fonksiyonlar
console.log("🚀 AI Prompt Bank script yüklendi!");

// Prompt kopyalama olayını merkezi hale getirelim
document.addEventListener("DOMContentLoaded", () => {
  const copyButtons = document.querySelectorAll(".copy-btn");

  copyButtons.forEach((btn) => {
    btn.addEventListener("click", () => {
      const target = btn.previousElementSibling;
      if (target && target.tagName === "PRE") {
        navigator.clipboard.writeText(target.innerText);
        btn.innerText = "✅ Kopyalandı!";
        setTimeout(() => (btn.innerText = "Kopyala"), 1500);
      }
    });
  });
});

// Gelecekte arama fonksiyonu buraya gelecek
// searchPrompt("kelime") şeklinde yazacağız.
// ==========================
// 🔍 Arama Fonksiyonu
// ==========================
document.addEventListener("DOMContentLoaded", () => {
  const searchInput = document.getElementById("searchInput");
  const promptCards = document.querySelectorAll(".prompt-card");

  if (searchInput) {
    searchInput.addEventListener("keyup", () => {
      const query = searchInput.value.toLowerCase();

      promptCards.forEach(card => {
        const title = card.querySelector(".prompt-title").innerText.toLowerCase();
        const desc = card.querySelector(".prompt-desc").innerText.toLowerCase();

        if (title.includes(query) || desc.includes(query)) {
          card.style.display = "block";
        } else {
          card.style.display = "none";
        }
      });
    });
  }
});