from scangroesse_byte import scangroesse_byte


def test_1500_pixel_total():
    assert scangroesse_byte(127, 127, 300, 24) == 6750000

def test_a4_300_dpi_24_bit():
    assert scangroesse_byte(210, 297, 300, 24) == 26092080

def test_vorlage_bit_nicht_durch_8_teilbar():
    assert scangroesse_byte(210,297, 300, 12) == -1

def test_aufloesung_0_dpi():
    assert scangroesse_byte(210, 297, 0, 24) == -1

def test_breite_0_hoehe_0():
    assert scangroesse_byte(0, 0, 300, 24) == -1