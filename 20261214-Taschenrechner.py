# Taschenrechner mit Menü und Eingabevalidierung
#
# Heute erweitern wir den Taschenrechner um ein vollständiges Menü. Der Nutzer gibt die erste Zahl ein, dann den Operator direkt (+, -, *, /),
# dann die zweite Zahl. Ungültige Eingaben (unbekannter Operator, Division durch Null) werden sauber abgefangen.

# consts:
BREITE = 40
AUSGABE_TRENNLINIE = "=" * BREITE
VALID_OPERATORS = ["+", "-", "*", "/"]

#
# Ausgabe:
#

print()
print(AUSGABE_TRENNLINIE)
print(f"{'Taschenrechner':^{BREITE}}")
print(AUSGABE_TRENNLINIE)
print(f"{'Gültige Operatoren sind + - * /':^{BREITE}}")
print()

#
# Eingabe:
#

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
    rechenweg = f"{eingabe_zahl_1:g} {eingabe_operator} {eingabe_zahl_2:g}"
    ergebnis = f"{ergebnis:.4f}"
    # len() + 1 für das dezimal symbol:
    print(f"{rechenweg}: {ergebnis:>{BREITE - (len(ergebnis) + 1)}}")

print(AUSGABE_TRENNLINIE)
print()
