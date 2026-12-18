# Frage drei Dinge ab: einen Namen für den Prüflauf, die URL und den Timeout in
# Sekunden (der sagt später, wie lange wir auf eine Antwort warten). Gib die
# Eingaben anschließend als Protokoll aus.

# So soll es aussehen:
# ====================================================
#                     URL-CHECKER
# ====================================================
# Feld          Wert
# ----------------------------------------------------
# Prüflauf      Testlauf Freitag
# URL           Welcome to Python.org
# Timeout       3.5 s
# Status        noch nicht geprüft
# ----------------------------------------------------

# Vorgaben
# - Die Breite steht in einer Konstanten `BREITE = 52` und wird nirgends von Hand abgetippt
# - Die Spalte `Feld` ist 14 Zeichen breit, linksbündig
# - Der Timeout wird mit **einer** Nachkommastelle ausgegeben – also eine Kommazahl, keine Zeichenkette
# - Die Zeile `Status  noch nicht geprüft` bleibt vorerst fest stehen. Ab Notebook 9 steht dort ein echter Wert.
#
# Breite der Ausgabe als Konstante
# --- Eingabe (E) ---
# Name des Prüflaufs einlesen
# URL einlesen
# Timeout einlesen und in eine Kommazahl umwandeln
# --- Ausgabe (A) ---
# Kopfzeile: Trennlinie, zentrierter Titel, Trennlinie
# Tabellenkopf und Trennlinie
# die drei Werte, jeweils Feldname links und Wert rechts
# Statuszeile (fester Text) und Abschlusslinie

BREITE = 52

# Eingabe

print("Bitte Name des Prüflaufs eingeben:")
prueflauf_name = input()

print("Bitte zu prüfende URL eingeben:")
prueflauf_url = input()

print("Bitte Timeout (in Sekunden) eingeben:")
prueflauf_timeout = float(input())

# Verarbeitung

#

# Ausgabe

print()
print("=" * BREITE)
print(f"{'URL-CHECKER':^{BREITE}}")
print("=" * BREITE)

print(f"{'Feld':<14} Wert")
print("-" * BREITE)
print(f"{'Prüflauf':<14} {prueflauf_name}")
print(f"{'URL':<14} {prueflauf_url}")
print(f"{'Timeout':<14} {prueflauf_timeout:.1f} s")
print(f"{'Status':<14} noch nicht geprüft")

print("-" * BREITE)
