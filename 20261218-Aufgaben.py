# S. 07_Theorie_Fehlerbehandlung.ipynb

## 9. Übungen

# 1: Port-Eingabe validieren
# Eine Port-Eingabe liegt als Text vor: "8O80"` (mit einem Buchstaben O statt Null)`.
# Versuche, sie mit `int()` umzuwandeln, und fange den `ValueError` ab. Gib bei Erfolg den Port aus, sonst `"Ungueltige Port-Eingabe"`.
ex_7_9_1_port = "8O80"
try:
    ex_7_9_1_port_number = int(ex_7_9_1_port)
except Exception as exc:
    print(f"ex_7_9_1 -> Ungueltige Port-Eingabe: {type(exc).__name__}", exc)
else:
    print(f"ex_7_9_1 -> Port ist {ex_7_9_1_port}")


# 2: Messwerte-Durchschnitt
# Gegeben sind drei Messwerte als Strings: `w1, w2, w3 = "12.5", "13.0", "fehler"`.
# Versuche, alle drei in `float` umzuwandeln und den Durchschnitt zu berechnen.
# Fange einen `ValueError` ab (ein Wert ist ungültig) und gib eine passende Meldung aus.
ex_7_9_2_w1, ex_7_9_2_w2, ex_7_9_2_w3 = "12.5", "13.0", "fehler"
try:
    ex_7_9_2_floats = [
        float(ex_7_9_2_w1),
        float(ex_7_9_2_w2),
        float(ex_7_9_2_w3),
    ]
    ex_7_9_2_durchschnitt = sum(ex_7_9_2_floats) / len(ex_7_9_2_floats)
except ValueError as ve:
    print(f"ex_7_9_2 -> Ein Wert ist ungültig: {type(ve).__name__}", ve)
else:
    print("ex_7_9_2 -> Durchschnittswert:", ex_7_9_2_durchschnitt)


# 3: Konfigurationswert lesen
# Aus der Zeile `"MaxConnections=einhundert"` soll der Wert nach dem `=` als Zahl gelesen werden.
# Zerlege an (Welche Stelle wäre dafür sinnvoll?), versuche den Wert mit `int()` umzuwandeln und fange den `ValueError` ab mit `"Wert ist keine Zahl"`.
ex_7_9_3_zeile = "MaxConnections=einhundert"
ex_7_9_3_key, ex_7_9_3_value = ex_7_9_3_zeile.split("=")

try:
    ex_7_9_3_value = int(ex_7_9_3_value)
except ValueError as ve:
    print(f"ex_7_9_3 -> Wert ist keine Zahl: {type(ve).__name__}", ve)


# 4: Robuste Division mit mehreren Fehlertypen
# Schreibe eine Auswertung, die zwei Eingaben `zaehler_str` und `nenner_str` in Zahlen umwandelt und dividiert.
# Fange **getrennt** ab: `ValueError` (keine Zahl) und `ZeroDivisionError` (Nenner ist 0). Teste mit `zaehler_str = "100"`, `nenner_str = "0"`.
ex_7_9_4_zaehler_str, ex_7_9_4_nenner_str = "100", "0"
try:
    ex_7_9_4_zaehler, ex_7_9_4_nenner = float(ex_7_9_4_zaehler_str), float(ex_7_9_4_nenner_str)
    ex_7_9_4_quotient = ex_7_9_4_zaehler / ex_7_9_4_nenner
except ValueError as ve:
    print(f"ex_7_9_4 -> keine Zahl: ({type(ve).__name__} - {str(ve)})")
except ZeroDivisionError as zde:
    print(f"ex_7_9_4 -> Nenner ist 0 ({type(zde).__name__} - {str(zde)})")
else:
    print("ex_7_9_4 -> Quotient:", ex_7_9_4_quotient)


# 5: IP-Oktett-Validierung mit raise
# Schreibe eine Prüfung für ein einzelnes IP-Oktett:
# Wandle den String `oktett_str = "300"` in `int` um und löse mit `raise ValueError` einen Fehler aus,
# wenn der Wert nicht zwischen 0 und 255 liegt. Fange den Fehler ab und gib eine passende Meldung aus. Teste auch gedanklich mit `"200"`.
ex_7_9_5_oktett_str = "300"

try:
    ex_7_9_5_oktett = int(ex_7_9_5_oktett_str)

    if not (0 < ex_7_9_5_oktett < 255):
        raise ValueError("Wert liegt nicht zw. 0 und 255")
except ValueError as ve:
    print(f"ex_7_9_5 -> {type(ve).__name__} - {str(ve.args[0])}")
else:
    print(f"ex_7_9_5 -> Valides Oktett: {ex_7_9_5_oktett}")
