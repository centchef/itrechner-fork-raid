def raid_nutzkapazitaet_gb(level: int, anzahl_platten: int, plattengroesse_gb: int) -> int:

  if type(level) is not int:
    return -1
  if type(anzahl_platten) is not int:
    return -1
  if type(plattengroesse_gb) is not int:
    return -1
  if level is not 0 or 1 or 5 or 6 or 10:
    return -1
  if anzahl_platten < 1:
    return -1
  if plattengroesse_gb < 1:
    return -1

  if level is 0:
    if anzahl_platten < 2:
      return -1
    else:
      return anzahl_platten * plattengroesse_gb

  if level is 1:
    if anzahl_platten < 2:
      return -1
    else:
      return plattengroesse_gb

  if level is 5:
    if anzahl_platten < 3:
      return -1
    else:
      return (anzahl_platten - 1) * plattengroesse_gb

  if level is 6:
    if anzahl_platten < 4:
      return -1
    else:
      return (anzahl_platten - 2) * plattengroesse_gb

  if level is 10:
    if anzahl_platten < 4 or anzahl_platten is not n % 2:
      return -1
    else:
      return anzahl_platten // 2 * plattengroesse_gb
