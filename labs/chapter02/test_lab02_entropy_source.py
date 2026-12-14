from lab02_entropy_source import (adaptive_proportion_test, apt_cutoff, biased_bits, mcv_min_entropy,
                                  rct_cutoff, repetition_count_test, von_neumann)


def test_von_neumann_removes_bias():
    raw = biased_bits(100_000, 0.7, seed=1)
    out = von_neumann(raw)
    assert abs(sum(out) / len(out) - 0.5) < 0.01
    assert abs(len(out) / 50_000 - 0.42) < 0.01          # tỷ lệ giữ lại 2p(1-p) = 0,42 mỗi cặp
    assert mcv_min_entropy(raw) < 0.52 < 0.95 < mcv_min_entropy(out)


def test_health_test_cutoffs():
    assert rct_cutoff(1.0) == 21 and rct_cutoff(0.5) == 41
    assert apt_cutoff(1.0) == 589                        # giá trị bảng của SP 800-90B cho nguồn nhị phân, W = 1024


def test_health_tests_catch_failures():
    raw = biased_bits(100_000, 0.7, seed=1)
    assert repetition_count_test(raw, rct_cutoff(0.5))
    assert adaptive_proportion_test(raw, apt_cutoff(0.5))
    assert not repetition_count_test(raw[:5000] + [1] * 60 + raw[5000:20000], rct_cutoff(0.5))
    assert not adaptive_proportion_test(biased_bits(20_000, 0.95, seed=2), apt_cutoff(0.5))
