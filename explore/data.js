window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Mật mã đối xứng & Hàm băm",
    "en": "Symmetric Ciphers & Hash Functions"
  },
  "02": {
    "vi": "Mật mã khóa công khai",
    "en": "Public-Key Cryptography"
  },
  "03": {
    "vi": "Giao thức & Ứng dụng bảo mật",
    "en": "Protocols & Applied Security"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "symmetric-hash",
      "public-key",
      "protocols"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Mật mã học hiện đại",
      "en": "Modern Cryptography Concept Map"
    },
    "lead": {
      "vi": "Khám phá 3 trụ cột cốt lõi: mã hóa đối xứng & hàm băm, mật mã khóa công khai (RSA/ECC), và chữ ký số/giao thức TLS.",
      "en": "Explore the 3 pillars: symmetric ciphers & hashing, public-key crypto (RSA/ECC), and digital signatures/TLS protocols."
    },
    "what": {
      "vi": "Mật mã học bảo đảm tính bí mật, toàn vẹn, xác thực và chống chối bỏ thông qua các bài toán khó về đại số modular và hàm một chiều.",
      "en": "Cryptography guarantees confidentiality, integrity, authentication, and non-repudiation via hard algebraic problems and one-way functions."
    },
    "how": {
      "vi": "Kết hợp tốc độ của AES-GCM / ChaCha20 để mã hóa dữ liệu với trao đổi khóa an toàn ECDH/RSA và băm SHA-256: $$c = E_k(m),\\quad h = H(m)$$",
      "en": "Combines fast symmetric ciphers (AES-GCM / ChaCha20) with asymmetric key exchange (ECDH/RSA) and SHA-256 hashing: $$c = E_k(m),\\quad h = H(m)$$"
    },
    "why": {
      "vi": "Nền tảng sống còn của HTTPS, chữ ký phần mềm, ví tiền mã hóa và hệ thống phân tán hiện đại.",
      "en": "Essential backbone of HTTPS, code signing, wallets, and modern distributed systems."
    },
    "specs": [
      [
        {
          "vi": "Đối xứng",
          "en": "Symmetric"
        },
        "AES-128/256, ChaCha20-Poly1305"
      ],
      [
        {
          "vi": "Hàm băm",
          "en": "Hash"
        },
        "SHA-256, SHA-3, BLAKE3"
      ],
      [
        {
          "vi": "Khóa công khai",
          "en": "Asymmetric"
        },
        "RSA, Diffie-Hellman, ECC (Curve25519)"
      ]
    ],
    "fact": {
      "vi": "Bấm nút ↗ CS Visual Lab trên thanh công cụ để mở trực tiếp mô phỏng AES và SHA-256.",
      "en": "Click ↗ CS Visual Lab in the topbar to launch interactive AES and SHA-256 simulations."
    }
  },
  "symmetric-hash": {
    "id": "symmetric-hash",
    "level": 2,
    "parent": "overview",
    "scene": "symmetric-hash",
    "children": [],
    "rel": [
      "public-key",
      "protocols"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Mã hóa đối xứng & Hàm băm",
      "en": "Symmetric Ciphers & Hashing"
    },
    "lead": {
      "vi": "Mọi dữ liệu dung lượng lớn đều được mã hóa bằng thuật toán đối xứng nhờ tốc độ cao và hỗ trợ phần cứng AES-NI.",
      "en": "Bulk data encryption always uses symmetric ciphers for speed and hardware AES-NI acceleration."
    },
    "what": {
      "vi": "Mã hóa khối (AES) biến đổi từng khối 128 bit qua nhiều vòng hoán vị–thay thế; hàm băm (SHA-256) nén thông điệp tùy ý thành chữ ký 256 bit.",
      "en": "Block ciphers (AES) transform 128-bit blocks through substitution–permutation rounds; SHA-256 compresses arbitrary messages into 256-bit digests."
    },
    "how": {
      "vi": "Mỗi vòng AES áp dụng `SubBytes`, `ShiftRows`, `MixColumns`, `AddRoundKey`: $$S' = \\text{Mix}(\\text{Shift}(\\text{Sub}(S))) \\oplus K_r$$",
      "en": "Each AES round applies `SubBytes`, `ShiftRows`, `MixColumns`, `AddRoundKey`: $$S' = \\text{Mix}(\\text{Shift}(\\text{Sub}(S))) \\oplus K_r$$"
    },
    "why": {
      "vi": "Cung cấp tính bí mật (AES) và tính toàn vẹn (SHA-256) ở tốc độ gigabit/giây.",
      "en": "Delivers confidentiality (AES) and integrity (SHA-256) at gigabit-per-second throughput."
    },
    "specs": [
      [
        {
          "vi": "Kích thước khối AES",
          "en": "AES block size"
        },
        "128 bit (10/12/14 rounds)"
      ],
      [
        {
          "vi": "Đầu ra SHA-256",
          "en": "SHA-256 digest"
        },
        "256 bit (64 hex chars)"
      ]
    ],
    "fact": {
      "vi": "Hàm băm an toàn cần 3 tính chất: kháng tiền ảnh, kháng tiền ảnh thứ hai và kháng va chạm ($2^{128}$ cho SHA-256).",
      "en": "Secure hashes need preimage, second-preimage, and collision resistance ($2^{128}$ work for SHA-256)."
    }
  },
  "public-key": {
    "id": "public-key",
    "level": 2,
    "parent": "overview",
    "scene": "public-key",
    "children": [],
    "rel": [
      "symmetric-hash",
      "protocols"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Mật mã khóa công khai",
      "en": "Public-Key Cryptography"
    },
    "lead": {
      "vi": "Giải bài toán phân phối khóa qua kênh không an toàn bằng cặp khóa công khai $(pk)$ và khóa bí mật $(sk)$.",
      "en": "Solves key distribution over insecure channels using matched public $(pk)$ and secret $(sk)$ keys."
    },
    "what": {
      "vi": "RSA dựa vào bài toán phân tích $n = pq$; ECC (Elliptic Curve) dựa vào bài toán logarit rời rạc trên đường cong elliptic với kích thước khóa nhỏ hơn nhiều.",
      "en": "RSA relies on integer factoring $n = pq$; ECC relies on the elliptic-curve discrete log problem with much shorter keys."
    },
    "how": {
      "vi": "Mã hóa và giải mã RSA sử dụng lũy thừa modular: $$c \\equiv m^e \\pmod n,\\quad m \\equiv c^d \\pmod n$$",
      "en": "RSA encryption and decryption use modular exponentiation: $$c \\equiv m^e \\pmod n,\\quad m \\equiv c^d \\pmod n$$"
    },
    "why": {
      "vi": "Loại bỏ nhu cầu chia sẻ trước khóa bí mật giữa hai bên lạ trên Internet.",
      "en": "Eliminates the need for two strangers on the Internet to pre-share a secret key."
    },
    "specs": [
      [
        {
          "vi": "RSA chuẩn hiện đại",
          "en": "Modern RSA"
        },
        "2048–4096 bit"
      ],
      [
        {
          "vi": "ECC tương đương",
          "en": "Equivalent ECC"
        },
        "256 bit (Curve25519 / P-256)"
      ]
    ],
    "fact": {
      "vi": "Khóa ECC 256 bit có độ an toàn tương đương RSA 3072 bit nhưng nhanh hơn và tiết kiệm băng thông hơn nhiều.",
      "en": "A 256-bit ECC key offers security comparable to 3072-bit RSA at far lower latency and bandwidth."
    }
  },
  "protocols": {
    "id": "protocols",
    "level": 2,
    "parent": "overview",
    "scene": "protocols",
    "children": [],
    "rel": [
      "symmetric-hash",
      "public-key"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "TLS, PKI & Ứng dụng",
      "en": "TLS, PKI & Protocols"
    },
    "lead": {
      "vi": "TLS 1.3 kết hợp toàn bộ khối nguyên thủy (ECDHE, chữ ký, HKDF, AES-GCM) thành giao thức bảo vệ web.",
      "en": "TLS 1.3 integrates primitives (ECDHE, signatures, HKDF, AES-GCM) into the protocol protecting the web."
    },
    "what": {
      "vi": "PKI (Public Key Infrastructure) dùng chuỗi chứng chỉ X.509 để gắn khóa công khai với tên miền thật, chống tấn công người đứng giữa (MitM).",
      "en": "PKI uses X.509 certificate chains to bind public keys to real domains, preventing man-in-the-middle attacks."
    },
    "how": {
      "vi": "Sau 1 vòng bắt tay (1-RTT), hai bên dẫn xuất khóa phiên bằng `HKDF` và truyền gói mã hóa AEAD: $$K_\\text{traffic} = \\mathrm{HKDF}(\\text{shared}, \\text{transcript})$$",
      "en": "After a 1-RTT handshake, both peers derive session keys with `HKDF` and send AEAD packets: $$K_\\text{traffic} = \\mathrm{HKDF}(\\text{shared}, \\text{transcript})$$"
    },
    "why": {
      "vi": "Đảm bảo kết nối trình duyệt, API và microservice đều có bảo mật chuyển tiếp (Forward Secrecy).",
      "en": "Guarantees browser, API, and microservice connections have perfect forward secrecy."
    },
    "specs": [
      [
        {
          "vi": "Bắt tay TLS 1.3",
          "en": "TLS 1.3 handshake"
        },
        "1-RTT (0-RTT optional)"
      ],
      [
        {
          "vi": "Cipher suite chuẩn",
          "en": "Cipher suite"
        },
        "AES-256-GCM / ChaCha20-Poly1305"
      ]
    ],
    "fact": {
      "vi": "TLS 1.3 đã loại bỏ hoàn toàn trao đổi khóa RSA tĩnh và các hàm băm yếu (MD5, SHA-1).",
      "en": "TLS 1.3 completely dropped static RSA key transport and weak hashes (MD5, SHA-1)."
    }
  }
};
