# Bisher hat der Rechner Operator und Zahlen getrennt eingelesen. Jetzt nutzen wir die String-Methoden: 
# Der Nutzer gibt die ganze Rechnung in einer Zeile ein, z. B. 5 + 3 (mit Leerzeichen). Wir zerlegen den String mit split() in seine drei Teile.
# Hinweis: Die Eingabe muss mit Leerzeichen erfolgen (5 + 3, nicht 5+3), damit split() sauber trennt. Eingabe per input().

BREITE = 60
BREITE_INNEN = BREITE - 2
LEERZEILE = f'|{"":^{BREITE_INNEN}}|'
PADDING_WERT = 1
PADDING_EINSEITIG = " " * PADDING_WERT
BREITE_INNEN_PADDED = BREITE_INNEN - (2 * PADDING_WERT)
OPERATOREN = ["+", "-", "*", "/"]

print(f'{chr(717)}{"_" * BREITE_INNEN}{chr(717)}')
print(LEERZEILE)
print(f'|{"===== TASCHENRECHNER =====":^{BREITE_INNEN}}|')
print(LEERZEILE)
print(f'|{chr(8254) * BREITE_INNEN}|')

while True:
    ergebnis, fehlermeldung = None, None

    eingabe = input(f'|{"Was soll gerechnet werden? (Beenden mit \"q\")":^{BREITE_INNEN}}|  --> ').strip()
    if eingabe == "q" or eingabe == "Q": 
        print(LEERZEILE)
        print(f'|{"Wird beendet..":^{BREITE_INNEN}}|')
        print(f'|{"_" * BREITE_INNEN}|')
        print()
        break

    eingabe_verarbeitet = eingabe.split()
    
    if len(eingabe_verarbeitet) != 3:
        fehlermeldung = 'FEHLER: Format ist "1 + 2"'
    else:
        zahl1, operator, zahl2 = float(eingabe_verarbeitet[0]), eingabe_verarbeitet[1], float(eingabe_verarbeitet[2])
        if operator not in OPERATOREN:
            fehlermeldung = "FEHLER: Kein gültiger Operator ( + - * / )"
        else:
            match operator:
                case "+":
                    ergebnis = zahl1 + zahl2
                case "-":
                    ergebnis = zahl1 - zahl2
                case "*":
                    ergebnis = zahl1 * zahl2
                case "/":
                    if zahl2 == 0:
                        fehlermeldung = "FEHLER: Division durch 0 nicht möglich"
                    else:
                        ergebnis = zahl1 / zahl2
                case _: # This should technically never happen?
                    pass
    
    print(LEERZEILE)

    if fehlermeldung:
        print(f'|{fehlermeldung:^{BREITE_INNEN}}|')
    elif ergebnis == None:
        print(f'|{"FEHLER: Kein Ergebnis":^{BREITE_INNEN}}|')
    else:
        eingabe_formatiert = f'{eingabe} ergibt: '
        print(f'|{PADDING_EINSEITIG}{eingabe_formatiert}{ergebnis:>{BREITE_INNEN_PADDED - len(eingabe_formatiert)}.4f}{PADDING_EINSEITIG}|')
        print(f'|{PADDING_EINSEITIG}{chr(8254) * BREITE_INNEN_PADDED:^}{PADDING_EINSEITIG}|')

    print(LEERZEILE)

