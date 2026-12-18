# Taschenrechner mit Wiederhol-Schleife
#
# Endlich wird das Menü aus Notebook 4 wiederholbar: Wir packen den ganzen Rechner in eine `while True`-Schleife.
# Nach jeder Berechnung fragt das Programm erneut – bis der Nutzer als Operator `q` (für "quit") eingibt und die Schleife mit `break` verlassen wird.

# consts:
BREITE = 40
AUSGABE_TRENNLINIE = "_" * BREITE
AUSGABE_TRENNLINIE_DOPPELT = "=" * BREITE
AUSGABE_TRENNLINIE_STERNE = "*" * BREITE

VALID_OPERATORS = ["+", "-", "*", "/"]

#
# Ausgabe:
#

print()
print(AUSGABE_TRENNLINIE_STERNE)
print(f"*{'Taschenrechner':^{BREITE - 2}}{'*':>1}")
print(AUSGABE_TRENNLINIE_STERNE)
print()
print(f"{'Gültige Operatoren sind + - * /':^{BREITE}}")

#
# Eingabe:
#

while True:
    print(AUSGABE_TRENNLINIE, "\n")
    eingabe_zahl_1 = float(input("Erste Zahl: "))
    eingabe_operator = input("Operator: ").strip()
    eingabe_zahl_2 = float(input("Zweite Zahl: "))

    #
    # Verarbeitung:
    #

    ergebnis = None
    fehler = "Kein Ergebnis berechenbar" if (not eingabe_operator in VALID_OPERATORS or (
        eingabe_operator == "/" and eingabe_zahl_2 == 0)) else None

    match eingabe_operator:
        case "+":
            ergebnis = not fehler and eingabe_zahl_1 + eingabe_zahl_2
        case "-":
            ergebnis = not fehler and eingabe_zahl_1 - eingabe_zahl_2
        case "*":
            ergebnis = not fehler and eingabe_zahl_1 * eingabe_zahl_2
        case "/":
            ergebnis = not fehler and eingabe_zahl_1 / eingabe_zahl_2

    #
    # Ausgabe:
    #

    print()

    if (fehler):
        print(f"{fehler:^{BREITE}}")
    else:
        rechenweg = f"{eingabe_zahl_1:g} {eingabe_operator} {eingabe_zahl_2:g}: "
        ergebnis = f"{ergebnis:.4f}"

        print(f"{rechenweg}{ergebnis:>{BREITE - len(rechenweg)}}")

    print(AUSGABE_TRENNLINIE_DOPPELT, "\n")

    eingabe_abbruch = input("Rechner beenden? [j/N]: ")
    print()

    if eingabe_abbruch == "j" or eingabe_abbruch == "J":
        print(AUSGABE_TRENNLINIE_STERNE)
        print(f"*{'Auf Wiedersehen':^{BREITE - 2}}{'*':>1}")
        print(AUSGABE_TRENNLINIE_STERNE)
        print()
        break
