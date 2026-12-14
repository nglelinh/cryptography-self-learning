import statistics

from lab01_stego_lsb import bits_of, bytes_of, cover_image, embed_lsb, extract_lsb, psnr
from lab01_watermark import add_noise, detect, embed, highpass, quantize


def test_watermark_detected_with_right_key_only():
    x = cover_image()
    y = embed(x, key=2026, alpha=3)
    assert detect(y, 2026) > 4
    zs = [detect(y, k) for k in range(1000, 1100)]
    assert abs(statistics.mean(zs)) < 0.4 and 0.7 < statistics.pstdev(zs) < 1.3


def test_highpass_detector_and_robustness():
    x = cover_image()
    y = embed(x, key=2026, alpha=2)
    assert 41 < psnr(x, y) < 43
    assert detect(y, 2026) < 4                     # bộ phát hiện thường: nền ảnh lấn át
    assert detect(highpass(y), 2026) > 25          # lọc bỏ nền: thấy rõ
    assert detect(highpass(add_noise(y, 10)), 2026) > 8
    assert detect(highpass(quantize(y, 8)), 2026) > 15
    assert abs(detect(highpass(x), 2026)) < 3


def test_lsb_message_is_fragile():
    x = cover_image()
    msg = b"Gap nhau o cong sau luc 7 gio."
    s = embed_lsb(x, bits_of(msg))
    assert bytes_of(extract_lsb(add_noise(s, 1, 3), 8 * len(msg))) != msg
