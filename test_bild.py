from bild import bildgroesse_byte

def test_farbtiefen():
    assert bildgroesse_byte(1920, 1080, 1) == 259200
    assert bildgroesse_byte(1920, 1080, 8) == 2073600
    assert bildgroesse_byte(1920, 1080, 16) == 4147200
    assert bildgroesse_byte(1920, 1080, 24) == 6220800
    assert bildgroesse_byte(1920, 1080, 32) == 8294400

def test_kleinste_bild():
    assert bildgroesse_byte(1, 1, 1) == 1

def test_aufrunden():
    assert bildgroesse_byte(3, 3, 1) == 2

def test_ungueltige_eingaben():
    assert bildgroesse_byte(1920, 1080, 25) == -1
    assert bildgroesse_byte(1920, 0, 24) == -1
    assert bildgroesse_byte(0, 1080, 24) == -1
    assert bildgroesse_byte(1920, 1080, 0) == -1

def test_falsche_eingaben():
    assert bildgroesse_byte(-1920, 1080, 24) == -1
    assert bildgroesse_byte(1920, 1080, -24) == -1
    assert bildgroesse_byte(a, b, c) == -1
    