from lab01_stego_lsb import (bits_of, bytes_of, cover_image, embed_lsb, extract_lsb, pair_chi_square,
                             psnr, random_bits)


def test_embed_extract_roundtrip():
    cover = cover_image()
    msg = b"Gap nhau o cong sau luc 7 gio."
    stego = embed_lsb(cover, bits_of(msg))
    assert bytes_of(extract_lsb(stego, 8 * len(msg))) == msg
    assert max(abs(a - b) for a, b in zip(cover, stego)) <= 1


def test_capacity_check():
    try:
        embed_lsb([0] * 10, [1] * 11)
    except ValueError:
        return
    raise AssertionError("phải báo lỗi khi tin quá dài")


def test_psnr_full_embedding_about_51_db():
    cover = cover_image()
    full = embed_lsb(cover, random_bits(len(cover), 1))
    assert 50.5 < psnr(cover, full) < 52.0  # khoảng một nửa số LSB đổi: MSE ~ 0,5


def test_chi_square_attack_separates_cover_and_stego():
    cover = cover_image()
    chi_c, dof = pair_chi_square(cover)
    chi_s, _ = pair_chi_square(embed_lsb(cover, random_bits(len(cover), 1)))
    assert chi_c / dof > 5        # ảnh bìa: các cặp (2k, 2k+1) lệch nhau nhiều
    assert chi_s / dof < 1.5      # giấu kín: các cặp gần bằng nhau
    half = embed_lsb(cover, random_bits(len(cover) // 2, 2))
    assert chi_s < pair_chi_square(half)[0] < chi_c
