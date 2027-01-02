(function () {
  "use strict";
  const STORAGE_KEY = "crypto-explore-lang";
  const GROUPS = [
  {
    "title": {
      "vi": "Phòng thí nghiệm tích hợp (10)",
      "en": "Built-in Interactive Labs (10)"
    },
    "items": [
      {
        "vi": "Mã hóa khối AES",
        "en": "AES Encryption",
        "url": "./labs/aes-encryption.html"
      },
      {
        "vi": "Hàm băm mật mã & SHA",
        "en": "Hash Functions & SHA",
        "url": "./labs/hash-functions.html"
      },
      {
        "vi": "Nền tảng Lý thuyết số cho Mật mã",
        "en": "Number Theory Foundations",
        "url": "./labs/number-theory-foundations.html"
      },
      {
        "vi": "Mã hóa khóa công khai RSA",
        "en": "RSA Encryption",
        "url": "./labs/rsa-encryption.html"
      },
      {
        "vi": "Trao đổi khóa Diffie–Hellman",
        "en": "Diffie–Hellman Key Exchange",
        "url": "./labs/diffie-hellman.html"
      },
      {
        "vi": "Mật mã Đường cong Elliptic (ECC)",
        "en": "Elliptic Curve Cryptography",
        "url": "./labs/elliptic-curve-crypto.html"
      },
      {
        "vi": "Chữ ký số & Xác thực",
        "en": "Digital Signatures",
        "url": "./labs/digital-signatures.html"
      },
      {
        "vi": "Mật mã Lượng tử & Hậu lượng tử",
        "en": "Quantum & Post-Quantum Crypto",
        "url": "./labs/quantum-cryptography.html"
      },
      {
        "vi": "Giấu tin trong ảnh (Steganography)",
        "en": "Steganography in Images",
        "url": "./labs/steganography.html"
      },
      {
        "vi": "Thuật toán Drunken Bishop (SSH Fingerprint)",
        "en": "Drunken Bishop (SSH Fingerprint)",
        "url": "./labs/drunken-bishop.html"
      }
    ]
  },
  {
    "title": {
      "vi": "CS Visual Lab — Mật mã & Nền tảng",
      "en": "CS Visual Lab — Crypto & Foundations"
    },
    "items": [
      {
        "vi": "Mã hóa AES",
        "en": "AES Encryption",
        "url": "https://cs-visual-lab.vercel.app/modules/9-1-aes"
      },
      {
        "vi": "Hàm băm SHA-256",
        "en": "SHA-256 Hashing",
        "url": "https://cs-visual-lab.vercel.app/modules/9-2-sha256"
      },
      {
        "vi": "Đại số Boolean",
        "en": "Boolean Algebra",
        "url": "https://cs-visual-lab.vercel.app/modules/16-1-boolean"
      },
      {
        "vi": "Bộ lọc Bloom",
        "en": "Bloom Filter",
        "url": "https://cs-visual-lab.vercel.app/modules/13-1-bloom"
      }
    ]
  }
];
  const btn = document.getElementById("btn-labs");
  const dialog = document.getElementById("labs-dialog");
  const closeBtn = document.getElementById("labs-close");
  const search = document.getElementById("labs-search");
  const tree = document.getElementById("labs-tree");
  const titleEl = document.getElementById("labs-title");
  const subEl = document.getElementById("labs-sub");
  const btnLang = document.getElementById("btn-lang");
  if (!btn || !dialog || !tree) return;

  function getLang() {
    try {
      const saved = localStorage.getItem(STORAGE_KEY);
      if (saved === "en" || saved === "vi") return saved;
    } catch (_) {}
    if (btnLang && btnLang.textContent.trim() === "VI") return "en";
    return "vi";
  }

  function render() {
    const lang = getLang();
    const q = (search && search.value || "").trim().toLowerCase();
    if (titleEl) titleEl.textContent = lang === "en" ? "Interactive Labs & Visualizers" : "Phòng thí nghiệm & Mô phỏng tương tác";
    if (subEl) subEl.textContent = lang === "en" ? "Interactive cryptography & foundation labs from CS Visual Lab and open sources." : "C\u00e1c m\u00f4 ph\u1ecfng m\u1eadt m\u00e3 & to\u00e1n n\u1ec1n t\u1ea3ng t\u1eeb CS Visual Lab v\u00e0 ngu\u1ed3n m\u1edf.";
    if (closeBtn) {
      closeBtn.textContent = lang === "en" ? "✕ Close" : "✕ Đóng";
      closeBtn.setAttribute("aria-label", lang === "en" ? "Close" : "Đóng");
    }
    if (search) search.placeholder = lang === "en" ? "Filter simulations..." : "Tìm nhanh mô phỏng...";

    let html = "";
    let count = 0;
    for (const g of GROUPS) {
      const filtered = g.items.filter((it) => {
        if (!q) return true;
        return it.vi.toLowerCase().includes(q) || it.en.toLowerCase().includes(q) || it.url.toLowerCase().includes(q);
      });
      if (!filtered.length) continue;
      count += filtered.length;
      html += '<div class="ov-group"><h3 class="ov-group-title">' + g.title[lang] + '</h3><div class="csvis-grid">';
      for (const it of filtered) {
        html += '<a class="csvis-card" href="' + it.url + '" target="_blank" rel="noopener noreferrer">' +
          '<span>' + it[lang] + '</span><span class="csvis-card-arrow" aria-hidden="true">↗</span></a>';
      }
      html += "</div></div>";
    }
    tree.innerHTML = count ? html : '<p class="csvis-empty">' + (lang === "en" ? "No matching labs." : "Không tìm thấy mô phỏng phù hợp.") + "</p>";
  }

  btn.addEventListener("click", () => {
    render();
    if (typeof dialog.showModal === "function") dialog.showModal();
    else dialog.setAttribute("open", "open");
    if (search) search.focus();
  });
  if (closeBtn) closeBtn.addEventListener("click", () => dialog.close());
  dialog.addEventListener("click", (e) => { if (e.target === dialog) dialog.close(); });
  if (search) search.addEventListener("input", render);
  if (btnLang) btnLang.addEventListener("click", () => setTimeout(render, 0));
})();
