from lab01_enigma import A, Enigma, crib_positions, plugboard_settings


def test_enigma_known_vector():
    assert Enigma().encrypt("AAAAA") == "BDZGO"


def test_double_stepping():
    e = Enigma(positions="ADU")
    seen = []
    for _ in range(3):
        e._step()
        seen.append("".join(A[p] for p in e.pos))
    assert seen == ["ADV", "AEW", "BFX"]


def test_enigma_is_an_involution_and_has_no_fixed_letter():
    m = "WETTERBERICHTFUERDIEBUCHT"
    c = Enigma(positions="KCH", plugs="AB CD EF GH").encrypt(m)
    assert Enigma(positions="KCH", plugs="AB CD EF GH").encrypt(c) == m
    long_m = "A" * 2000
    c = Enigma(positions="QEV", plugs="AZ BY").encrypt(long_m)
    assert "A" not in c


def test_plugboard_count():
    assert plugboard_settings(10) == 150738274937250
    assert plugboard_settings(0) == 1


def test_crib_positions_rule_out_self_encryption():
    assert crib_positions("ABCD", "AB") == [1, 2]  # vị trí 0 bị loại vì A trùng A
