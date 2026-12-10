from scan import scangroesse_byte


def test_1500_pixel_total():
    assert scangroesse_byte(127, 127, 300, 24) == 6750000

def test_a4_300_dpi_24_bit():
    assert scangroesse_byte(210, 297, 300, 24) == 26092080

def test_vorlage_bit_nicht_durch_8_teilbar():
    assert scangroesse_byte(1, 1, 254, 1) == 13

def test_abrunden():
    assert scangroesse_byte(10, 10, 300, 8) == 13924

def test_nicht_erlaubte_farbtiefe():
    assert scangroesse_byte(210,297, 300, 12) == -1

def test_aufloesung_0_dpi():
    assert scangroesse_byte(210, 297, 0, 24) == -1

def test_breite_0():
    assert scangroesse_byte(0, 297, 300, 24) == -1

def test_hoehe_0():
    assert scangroesse_byte(210, 0, 300, 24) == -1