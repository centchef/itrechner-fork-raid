import math

def bildgroesse_byte(breite_px, hoehe_px, farbtiefe_bit):
    erlaubte_farbtiefen =[1, 8, 16, 24, 32]

    if farbtiefe_bit not in erlaubte_farbtiefen:
        return -1

    if breite_px < 1 or hoehe_px < 1:
        return -1

    speicherbedarf_bit = breite_px * hoehe_px * farbtiefe_bit

    speicherbedarf_byte = math.ceil(speicherbedarf_bit / 8)

    return speicherbedarf_byte
    
breite_px = int(input("Breite in Pixel: "))
hoehe_px = int(input("Höhe in Pixel: "))
farbtiefe_bit = int(input("Farbtiefe in Bit: "))
    
    
ausgeben(bildgroesse_byte(breite, hoehe, farbtiefe), "Byte")