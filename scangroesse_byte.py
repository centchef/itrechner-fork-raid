import math

def scangroesse_byte(breite_mm, hoehe_mm, dpi, farbtiefe_bit):

    if farbtiefe_bit != 1 and farbtiefe_bit % 8 != 0:
        return -1
    
    if dpi < 1 or breite_mm < 1 or hoehe_mm < 1:
        return -1

    pixel_breite = breite_mm * 10 * dpi // 254
    pixel_hoehe = hoehe_mm * 10 * dpi // 254
    byte = math.ceil((pixel_breite * pixel_hoehe * farbtiefe_bit) / 8)

    return byte