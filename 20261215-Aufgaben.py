#  6.4 `for-else`
#
# Wie bei `while` gibt es auch bei `for` einen `else`-Block: Er läuft, wenn die Schleife **normal** durchläuft (ohne `break`). Typischer Anwendungsfall: prüfen, ob ein gesuchtes Element gefunden wurde.

# 1. Schreibe eine `for`-Schleife über die Zahlen 1 bis 20, die beim ersten Vielfachen von 7 mit `break` stoppt und dieses ausgibt.
print()

for num in range(1, 21):
    if (num > 7 and num % 7 == 0):
        print("ex 6.4.1: ", num)
        break


# 2. Gib mit `continue` alle Zahlen von 1 bis 15 aus, **außer** denen, die durch 3 teilbar sind.
print()

for num in range(1, 16):
    if num % 3 == 0:
        continue
    print("ex 6.4.2: ", num)


# 3. Suche mit `for-else` in den Zahlen 2 bis 10, ob die Zahl 11 dabei ist – falls nicht, gib `"11 ist nicht im Bereich"` aus.
print()

for num in range(2, 11):
    if num == 11:
        print("ex 6.4.3 - zahl 11 gefunden")
        break
else:
    print("ex 6.4.3 - 11 ist nicht im Bereich")


# 7. Endlosschleifen vermeiden
# Eine **Endlosschleife** läuft ewig, weil ihre Abbruchbedingung nie erfüllt wird. Das passiert meist, wenn man vergisst, die Zählvariable zu verändern

# 1. Der folgende Gedanke führt zur Endlosschleife:
#
# i = 1;
# while i <= 3:
#   print(i)
#
# Erkläre in einem Kommentar, was fehlt, und schreibe die korrigierte Version.

print()

# i bleibt immer 1, und zählt nicht hoch - somit bleibt die while kondition immer wahr
i = 1
while i <= 3:
    print("ex 7.1.: ", i)
    i += 1

# 2. Schreibe eine `while True`-Schleife, die eine Variable `geld` (Start 100) jeden Durchlauf halbiert und abbricht, sobald `geld` kleiner als 1 ist.

ex_7_2_geld = 100
while True:
    ex_7_2_geld /= 2

    if ex_7_2_geld < 1:
        break

# 3. Schreibe eine `while True`-Schleife, die eine Zählvariable hochzählt und nur die Vielfachen von 5 ausgibt, bei 25 aber abbricht.
print()

ex_7_3_zahl = 1
while True:
    if ex_7_3_zahl >= 25:
        break

    if ex_7_3_zahl % 5 == 0 and ex_7_3_zahl > 5:
        print("ex 7.3.: ", ex_7_3_zahl)

    ex_7_3_zahl += 1


# 8. Verschachtelte Schleifen
#
# Schleifen können ineinander geschachtelt werden. Für **jeden** Durchlauf der äußeren Schleife läuft die innere Schleife **komplett** durch. Typischer Anwendungsfall: Tabellen, Muster, Kombinationen.

# 1. Gib mit zwei verschachtelten Schleifen alle Kombinationen von `a` (1–2) und `b` (1–3) als Paare aus, z. B. `(1, 1)`.
print()

for a in range(1, 3):
    for b in range(1, 4):
        print(f"ex 8.1.: {a, b}")


# 2. Gib das vollständige kleine Einmaleins von 1 bis 5 als Tabelle aus.
print()

for a in range(1, 6):
    for b in range(1, 11):
        print(f"ex 8.2.: {a} x {b} = {a * b:>10}")


# 3. Geben Sie mit zwei verschachtelten Schleifen ein Dreieck aus Sternen aus: die erste Zeile hat einen Stern, die zehnte Zeile zehn. Erzeugen Sie danach dasselbe Dreieck rechtsbündig, also mit führenden Leerzeichen.
print()

EX_8_3_SEITENLAENGE = 10

for zeile in range(1, EX_8_3_SEITENLAENGE + 1):
    stern_str = ""
    for zahl in range(1, zeile + 1):
        stern_str += "* "

    print(f"{stern_str:^{EX_8_3_SEITENLAENGE * 2}}")


for zeile in range(1, EX_8_3_SEITENLAENGE + 1):
    stern_str = ""
    for zahl in range(1, zeile + 1):
        stern_str += "*"

    print(f"{stern_str:>{EX_8_3_SEITENLAENGE}}")
