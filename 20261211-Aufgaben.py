# Übung 1: Steckbrief mit f-String
# Lege Variablen für name, beruf, alter und lieblingssprache an (eigene Werte wählen).
# Gib dann einen formatierten Steckbrief mit f-Strings aus – mindestens 4 Zeilen, eine davon mit einer Berechnung 
# (z. B. Geburtsjahr aus aktuellem Jahr und Alter).

name, beruf, alter, sprache = "jens", "umschüler", 12, "mandarin"
jahr = 2026

print(f"""
    Name:    {name:>20}
    Beruf:   {beruf:>20}
    Alter:   {alter:=20}
    Sprache: {sprache:>20}
    Geboren: {jahr-alter:=20}
""")

print()


# Übung 2: Formatierte Rechentabelle
# Erstelle eine formatierte Tabelle, die für die Zahlen 1 bis 8 folgende Spalten zeigt:
# n, n², n³, √n (Wurzel auf 4 Stellen gerundet). Alle Spalten sollen sauber ausgerichtet sein.

zahlen = list(range(1,9))

print(f"{'n':<4} {'n²':<10} {'n³':<10} {'√n':<10}")
print(f"{'':-<33}")

for n in zahlen:
    n2 = n **2
    n3 = n **3
    n_sqrt = n ** 0.5

    print(f"{n:<4} {n2:<10} {n3:<10} {n_sqrt:<10.4f}")

print()

# Übung 3: Eingabe-Parser und Ausgabe-Formatter
# Schreibe ein kurzes Programm, das:
# 1. Einen Ausdruck als String entgegennimmt, z. B. "15.5 * 4"
# 2. Den Ausdruck in Zahl1, Operator und Zahl2 zerlegt (split())
# 3. Die Berechnung durchführt (alle vier Grundrechenarten, Division durch 0 abfangen)
# 4. Das Ergebnis in drei verschiedenen Formaten ausgibt: normal, auf 2 Stellen gerundet, wissenschaftliche Notation
# --- Hinweis: split() ohne Argument trennt an Leerzeichen.

print("Rechenausdruck eingeben (bspw. '15.5 * 4')")
user_input = input()
split_input = user_input.split()
zahl1, operator, zahl2 = split_input
zahl1, zahl2 = float(zahl1), float(zahl2)

res = 0
should_continue = True

if(operator == "+"):
    res = zahl1 + zahl2
elif(operator == "-"):
    res = zahl1 - zahl2
elif(operator == "*"):
    res = zahl1 * zahl2
elif(operator == "/"):
    if(zahl2 == 0):
        should_continue = False
        print("Es kann nicht durch 0 dividiert werden!")
    else:
        res = zahl1 / zahl2
else:
    print("Operator nicht erkannt")

if(should_continue):
    print(f"""
        Normal:     {res:>20}
        Gerundet:   {res:>20.2f}
        Wissensch.: {res:>20e}
    """)

# print()


# Übung 4: Kassenbon-Generator
# Schreibe einen Kassenbon-Generator: Gegeben ist eine Liste von Produkten mit Name und Preis. Gib einen formatierten Kassenbon aus mit:
# - Kopfzeile (zentriert, Breite 40)
# - Pro Produkt: Name (linksbündig) und Preis (rechtsbündig, 2 Nachkommastellen, mit €)
# - Trennlinie
# - Summe, Mehrwertsteuer (19%), Nettobetrag

produkte = [
    ("Produkt 1", 23.2),
    ("Produkt 2", 11),
    ("Produkt 3", 193.1),
    ("Produkt 4", 0.05),
]


print(f"{'':_^42}")
print(f'|{"Kassenbon":^40}|')
print(f"|{'':=^40}|")
print(f"|{'':^40}|")



summe_netto = 0

for produkt_name, produkt_preis_netto in produkte:
    print(f"|{produkt_name:<20} {produkt_preis_netto:=14} Euro|")
    print(f"|{'':-^40}|")
    summe_netto += produkt_preis_netto

mwst = summe_netto * 0.19
summe = summe_netto + mwst

print(f'|   Netto {summe_netto:>26.2f} Euro|')
print(f'|   MwSt (19%) {mwst:>21.2f} Euro|')
print(f'|   Summe {summe:>26.2f} Euro|')
print(f"|{'':_^40}|")

