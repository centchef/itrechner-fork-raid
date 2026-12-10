import math

def uebertragungsdauer_s(groesse_mb, bandbreite_mbit_s, overhead_prozent):
    if groesse_mb < 0 or bandbreite_mbit_s < 1 or overhead_prozent < 0 or overhead_prozent >= 100:
        return -1
    else:
        uebertragungsdauer_s = math.ceil(groesse_mb * 8 * 100 / (bandbreite_mbit_s * (100 - overhead_prozent)))
        return uebertragungsdauer_s