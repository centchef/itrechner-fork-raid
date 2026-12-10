from uebertragung import uebertragungsdauer_s

def test_uebertragung():
    assert uebertragungsdauer_s(100, 100, 0) == 8

def test_ganze_sekunden():
    assert uebertragungsdauer_s(80, 80, 20) == 10

def test_aufgerundet():
    assert uebertragungsdauer_s(80, 81, 1) == 8

def test_maximum_overhead():
    assert uebertragungsdauer_s(50, 10, 99) == 4000

def test_weniger_als_sekunde():
    assert uebertragungsdauer_s(4, 80, 5) == 1
    # 0.421

def test_leere_datei():
    assert uebertragungsdauer_s(0, 100, 5) == 0

def test_neg_dateigroesse():
    assert uebertragungsdauer_s(-100, 100, 10) == -1

def test_null_bandbreite():
    assert uebertragungsdauer_s(6, 0, 10) == -1

def test_neg_overhead():
    assert uebertragungsdauer_s(10, 100, -1) == -1

def test_ueberschreitung_overhead():
    assert uebertragungsdauer_s(6, 100, 100) == -1
