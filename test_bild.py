from bild import bildgroesse_byte

def test_farbtiefe_1_bit():
    assert bildgroesse_byte(1920, 1080, 1) == 259200

def test_farbtiefe_8_bit():
    assert bildgroesse_byte(1920, 1080, 8) == 2073600

def test_farbtiefe_16_bit():
    assert bildgroesse_byte(1920, 1080, 16) == 4147200

def test_farbtiefe_24_bit():
    assert bildgroesse_byte(1920, 1080, 24) == 6220800

def test_farbtiefe_32_bit():
    assert bildgroesse_byte(1920, 1080, 32) == 8294400

def test_kleinstes_bild():
    assert bildgroesse_byte(1, 1, 1) == 1

def test_aufrunden():
    assert bildgroesse_byte(3, 3, 1) == 2

def test_ungueltige_bit_eingaben():
    assert bildgroesse_byte(1920, 1080, 25) == -1
    assert bildgroesse_byte(1920, 1080, 0) == -1

def test_ungueltige_hoehen_eingabe():
    assert bildgroesse_byte(1920, 0, 24) == -1

def test_ungueltige_breiten_eingabe():
    assert bildgroesse_byte(0, 1080, 24) == -1


def test_eingabe_negative_werte():
    assert bildgroesse_byte(-1920, 1080, 24) == -1
    assert bildgroesse_byte(1920, -1080, 24) == -1
    assert bildgroesse_byte(1920, 1080, -24) == -1


    