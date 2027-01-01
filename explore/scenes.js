window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Cryptography \u2014 From Bits to Secure Protocols" : "M\u1eadt m\u00e3 h\u1ecdc \u2014 T\u1eeb Bit \u0111\u1ebfn Giao th\u1ee9c B\u1ea3o m\u1eadt", L === "en" ? "Click any pillar with \u2197 to zoom into its inner mechanism" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t c\u00f3 d\u1ea5u \u2197 \u0111\u1ec3 ph\u00f3ng s\u00e2u v\u00e0o c\u01a1 ch\u1ebf b\u00ean trong");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 SYMMETRIC" : "TR\u1ee4 C\u1ed8T 1 \u00b7 \u0110\u1ed0I X\u1ee8NG",
      title: L === "en" ? "Symmetric Ciphers & Hashing" : "M\u00e3 h\u00f3a \u0111\u1ed1i x\u1ee9ng & H\u00e0m b\u0103m",
      sub: "AES \u00b7 ChaCha20 \u00b7 SHA-256",
      formula: "c = E_k(m), h = H(m)",
      targetId: "symmetric-hash", go: go
    });
    K.block(svg, "lock-crypto", 66, 212, 104, 92, { label: "AES Block", targetId: "symmetric-hash", go: go });
    K.block(svg, "hash-table", 188, 212, 104, 92, { label: "SHA-256", targetId: "symmetric-hash", go: go });
    K.block(svg, "automata-fsm", 94, 344, 170, 108, { label: "Key Schedule", targetId: "symmetric-hash", go: go });
    K.mathPill(svg, 179, 498, 224, "SubBytes \u2192 ShiftRows \u2192 MixColumns", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 ASYMMETRIC" : "TR\u1ee4 C\u1ed8T 2 \u00b7 B\u1ea4T \u0110\u1ed0I X\u1ee8NG",
      title: L === "en" ? "Public-Key Cryptography" : "M\u1eadt m\u00e3 kh\u00f3a c\u00f4ng khai",
      sub: "RSA \u00b7 Diffie-Hellman \u00b7 ECC",
      formula: "c = m^e mod n",
      targetId: "public-key", go: go
    });
    K.block(svg, "key-pair", 367, 212, 104, 92, { label: "Key Pair", targetId: "public-key", go: go });
    K.block(svg, "complex-plane", 489, 212, 104, 92, { label: "Group / EC", targetId: "public-key", go: go });
    K.block(svg, "lock-crypto", 395, 344, 170, 108, { label: "Encrypt/Sign", targetId: "public-key", go: go });
    K.mathPill(svg, 480, 498, 224, "e\u00b7d \u2261 1 (mod \u03c6(n))", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 PROTOCOLS" : "TR\u1ee4 C\u1ed8T 3 \u00b7 GIAO TH\u1ee8C",
      title: L === "en" ? "TLS, PKI & Protocols" : "TLS, PKI & \u1ee8ng d\u1ee5ng",
      sub: "TLS 1.3 \u00b7 X.509 \u00b7 AEAD",
      formula: "ClientHello \u21c4 ServerHello",
      targetId: "protocols", go: go
    });
    K.block(svg, "message-queue", 668, 212, 104, 92, { label: "TLS Frame", targetId: "protocols", go: go });
    K.block(svg, "api-gateway", 790, 212, 104, 92, { label: "PKI / CA", targetId: "protocols", go: go });
    K.block(svg, "cloud-network", 696, 344, 170, 108, { label: "Secure Web", targetId: "protocols", go: go });
    K.mathPill(svg, 781, 498, 224, "1-RTT Handshake (TLS 1.3)", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Đối xứng & Băm",
                  "en": "Symmetric & Hash"
            },
            "desc": {
                  "vi": "AES và SHA-256 bảo vệ dữ liệu tốc độ cao với hiệu ứng thác đổ.",
                  "en": "AES and SHA-256 protect bulk data with strong avalanche diffusion."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Khóa công khai",
                  "en": "Public-Key Crypto"
            },
            "desc": {
                  "vi": "RSA và ECC dựa trên độ khó phân tích thừa số và logarit rời rạc: $g^{ab} \\bmod p$.",
                  "en": "RSA and ECC rely on factoring and discrete logarithm hardness: $g^{ab} \\bmod p$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Giao thức bảo mật",
                  "en": "Secure Protocols"
            },
            "desc": {
                  "vi": "TLS 1.3 kết hợp ECDHE, chữ ký số và AEAD tạo kênh truyền an toàn.",
                  "en": "TLS 1.3 combines ECDHE, signatures, and AEAD for end-to-end security."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["symmetric-hash"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Symmetric Ciphers & Hashing" : "M\u00e3 h\u00f3a \u0111\u1ed1i x\u1ee9ng & H\u00e0m b\u0103m", L === "en" ? "AES block round pipeline and cryptographic hash compression" : "Chu tr\u00ecnh m\u00e3 h\u00f3a kh\u1ed1i AES v\u00e0 n\u00e9n kh\u1ed1i h\u00e0m b\u0103m m\u1eadt m\u00e3");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "SubBytes & Shift" : "Thay th\u1ebf & D\u1ecbch",
      sub: "S-Box phi tuy\u1ebfn",
      formula: "S[i,j] \u2190 SBox(S[i,j])"
    });
    K.block(svg, "hash-table", 102, 256, 140, 118, { label: "S-Box" });
    K.mathPill(svg, 172, 428, 208, "GF(2^8) inverse", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "MixColumns" : "Tr\u1ed9n c\u1ed9t",
      sub: "Khu\u1ebfch t\u00e1n tuy\u1ebfn t\u00ednh",
      formula: "c(x) = {03}x^3+...+{02}"
    });
    K.block(svg, "matrix-grid", 410, 256, 140, 118, { label: "Mix Matrix" });
    K.mathPill(svg, 480, 428, 208, "4\u00d74 over GF(2^8)", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "AddRoundKey & Hash" : "Kh\u00f3a v\u00f2ng & B\u0103m",
      sub: "XOR kh\u00f3a ph\u1ee5",
      formula: "S \u2190 S \u2295 K_r"
    });
    K.block(svg, "lock-crypto", 718, 256, 140, 118, { label: "Round Key" });
    K.mathPill(svg, 788, 428, 208, "SHA-256: 64 rounds", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Avalanche: 1 bit input \u2192 ~50% output bits flip", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Tính phi tuyến",
                  "en": "Non-linearity"
            },
            "desc": {
                  "vi": "S-Box phá vỡ quan hệ tuyến tính giữa bản rõ và bản mã.",
                  "en": "S-Box destroys linear relations between plaintext and ciphertext."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Khuếch tán",
                  "en": "Diffusion"
            },
            "desc": {
                  "vi": "MixColumns lan truyền thay đổi 1 byte ra toàn bộ cột trong $\\mathrm{GF}(2^8)$.",
                  "en": "MixColumns spreads a 1-byte change across the entire column in $\\mathrm{GF}(2^8)$."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Trộn khóa & Băm",
                  "en": "Key Mixing & Hashing"
            },
            "desc": {
                  "vi": "AddRoundKey khóa chặt trạng thái với $K_r$; SHA-256 nén qua 64 vòng logic bit.",
                  "en": "AddRoundKey binds state with $K_r$; SHA-256 compresses via 64 bitwise rounds."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["public-key"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Public-Key Cryptography" : "M\u1eadt m\u00e3 kh\u00f3a c\u00f4ng khai", L === "en" ? "Key-pair generation, shared secret agreement, and signing" : "Sinh c\u1eb7p kh\u00f3a, trao \u0111\u1ed5i b\u00ed m\u1eadt chung v\u00e0 k\u00fd s\u1ed1");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Key Generation" : "Sinh c\u1eb7p kh\u00f3a",
      sub: "S\u1ed1 nguy\u00ean t\u1ed1 / EC",
      formula: "sk \u2192 pk = sk\u00b7G"
    });
    K.block(svg, "key-pair", 102, 256, 140, 118, { label: "sk / pk" });
    K.mathPill(svg, 172, 428, 208, "p, q prime or Curve25519", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Key Exchange" : "Trao \u0111\u1ed5i kh\u00f3a",
      sub: "ECDHE / KEM",
      formula: "K = a\u00b7(b\u00b7G)"
    });
    K.block(svg, "graph-network", 410, 256, 140, 118, { label: "Key Exchange" });
    K.mathPill(svg, 480, 428, 208, "Shared secret K", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Verify & Sign" : "X\u00e1c th\u1ef1c & K\u00fd",
      sub: "ECDSA / Ed25519",
      formula: "Verify(pk, m, \u03c3)"
    });
    K.block(svg, "lock-crypto", 718, 256, 140, 118, { label: "Signature" });
    K.mathPill(svg, 788, 428, 208, "Non-repudiation", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "ECDHE Forward Secrecy: P = a\u00b7(b\u00b7G) = b\u00b7(a\u00b7G)", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Cặp khóa",
                  "en": "Key Pair"
            },
            "desc": {
                  "vi": "Khóa công khai chia sẻ tự do; khóa bí mật không bao giờ rời thiết bị.",
                  "en": "Public key is shared freely; secret key never leaves the device."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Bí mật chung",
                  "en": "Shared Secret"
            },
            "desc": {
                  "vi": "Hai bên tự tính cùng một điểm $abG$ mà kẻ nghe lén không suy ra được.",
                  "en": "Both sides derive $abG$ while eavesdroppers cannot recover it."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Chữ ký số",
                  "en": "Digital Signature"
            },
            "desc": {
                  "vi": "Chứng minh người sở hữu $sk$ thực sự ký lên thông điệp $m$.",
                  "en": "Proves the holder of $sk$ genuinely signed message $m$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["protocols"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "TLS, PKI & Protocols" : "TLS, PKI & \u1ee8ng d\u1ee5ng", L === "en" ? "TLS 1.3 handshake and X.509 certificate chain verification" : "B\u1eaft tay TLS 1.3 v\u00e0 x\u00e1c th\u1ef1c chu\u1ed7i ch\u1ee9ng ch\u1ec9 s\u1ed1 X.509");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Verify Cert" : "Ki\u1ec3m tra ch\u1ee9ng ch\u1ec9",
      sub: "Chu\u1ed7i CA X.509",
      formula: "Root \u2192 Inter \u2192 Leaf"
    });
    K.block(svg, "api-gateway", 102, 256, 140, 118, { label: "CA Chain" });
    K.mathPill(svg, 172, 428, 208, "PKI trust anchor", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Key Schedule" : "D\u1eabn xu\u1ea5t kh\u00f3a",
      sub: "HKDF-Extract/Expand",
      formula: "HKDF(ECDHE, H)"
    });
    K.block(svg, "key-pair", 410, 256, 140, 118, { label: "HKDF" });
    K.mathPill(svg, 480, 428, 208, "Per-session keys", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "AEAD Stream" : "Truy\u1ec1n AEAD",
      sub: "Confidential + Tag",
      formula: "(c, tag) = AEAD(m)"
    });
    K.block(svg, "message-queue", 718, 256, 140, 118, { label: "TLS Record" });
    K.mathPill(svg, 788, 428, 208, "AES-GCM / Poly1305", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "HTTPS = HTTP over TLS 1.3 (ECDHE + AES-GCM)", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Xác thực máy chủ",
                  "en": "Server Auth"
            },
            "desc": {
                  "vi": "Trình duyệt kiểm tra chữ ký của CA trên chứng chỉ tên miền.",
                  "en": "Browser verifies the CA signature on the domain certificate."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Sinh khóa phiên",
                  "en": "Session Keys"
            },
            "desc": {
                  "vi": "Dẫn xuất khóa phiên tạm thời cho từng kết nối riêng biệt.",
                  "en": "Derives ephemeral session keys unique to each connection."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Kênh AEAD",
                  "en": "AEAD Channel"
            },
            "desc": {
                  "vi": "Mã hóa đồng thời kèm thẻ xác thực chống sửa đổi gói tin.",
                  "en": "Encrypts and authenticates every record against tampering."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "crypto-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 M\u1eadt m\u00e3 h\u1ecdc", en: "Cryptography Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 M\u1eadt m\u00e3 h\u1ecdc \u2014 Interactive Explorer", en: "Cryptography Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
