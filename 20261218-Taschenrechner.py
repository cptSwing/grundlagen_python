# Endlich lösen wir das Problem, das uns seit Notebook 3 begleitet: Gibt der Nutzer Buchstaben statt einer Zahl ein,
# soll der Rechner **nicht** abstürzen, sondern freundlich nachfragen.
# Wir umschließen die Umwandlung mit `try/except` und fangen `ValueError` ab.

BREITE = 60
BREITE_INNEN = BREITE - 2
LEERZEILE = f'|{"":^{BREITE_INNEN}}|'
PADDING_WERT = 2
PADDING_EINSEITIG = " " * PADDING_WERT
BREITE_INNEN_PADDED = BREITE_INNEN - (2 * PADDING_WERT)
OPERATOREN = ["+", "-", "*", "/"]

print(f'{chr(717)}{"_" * BREITE_INNEN}{chr(717)}')
print(LEERZEILE)
print(f'|{"===== TASCHENRECHNER =====":^{BREITE_INNEN}}|')
print(LEERZEILE)
print(f"|{chr(8254) * BREITE_INNEN}|")

while True:

    eingabe = input(
        f'|{"Was soll gerechnet werden? (Beenden mit \"q\")":^{BREITE_INNEN}}|  -->  '
    ).strip()
    if eingabe == "q" or eingabe == "Q":
        print(LEERZEILE)
        print(f'|{"Wird beendet..":^{BREITE_INNEN}}|')
        print(f'|{"_" * BREITE_INNEN}|')
        print()
        break

    eingabe_verarbeitet = eingabe.split()

    try:
        if len(eingabe_verarbeitet) != 3:
            raise Exception('Format ist "1 + 2"')

        zahl1, operator, zahl2 = (
            float(eingabe_verarbeitet[0]),
            eingabe_verarbeitet[1],
            float(eingabe_verarbeitet[2]),
        )

        if operator not in OPERATOREN:
            raise Exception("Kein gültiger Operator ( + - * / )")

        ergebnis = None
        match operator:
            case "+":
                ergebnis = zahl1 + zahl2
            case "-":
                ergebnis = zahl1 - zahl2
            case "*":
                ergebnis = zahl1 * zahl2
            case "/":
                ergebnis = zahl1 / zahl2

    except Exception as exc:
        print(LEERZEILE)
        # print(f'|{f"FEHLER: {type(exc).__name__} - {exc.args[0]}":^{BREITE_INNEN}}|')
        print(f'|{f"FEHLER: {str(exc.args[0]).capitalize()}":^{BREITE_INNEN}}|')
        print(f'|{"Bitte neue Eingabe":^{BREITE_INNEN}}|')
        print(LEERZEILE)
        continue

    else:
        print(LEERZEILE)

        eingabe_formatiert = f"{eingabe} ergibt: "
        print(
            f"|{PADDING_EINSEITIG}{eingabe_formatiert}{ergebnis:>{BREITE_INNEN_PADDED - len(eingabe_formatiert)}.4f}{PADDING_EINSEITIG}|"
        )
        print(
            f"|{PADDING_EINSEITIG}{chr(8254) * BREITE_INNEN_PADDED:^}{PADDING_EINSEITIG}|"
        )

        print(LEERZEILE)
