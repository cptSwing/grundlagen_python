# 6.1 Anwendung: Der URL-Checker - Das Programm urteilt
#
# Neu aus Notebook 4: if / elif / else, Vergleichsketten
#
# Was das Programm danach kann: Aus einer Anzeige wird eine Entscheidung: Das Programm bewertet den Statuscode selbst.
#
# Aufgabe:
# Erweitere das Programm um die Abfrage eines Statuscodes (noch von Hand eingetippt –
# echt wird er an Tag 9). Das Programm soll ihn in Klartext übersetzen und die Zeile "Status   noch nicht geprueft" damit ersetzen.
#
# So soll es aussehen:
#
# Status        503 - Fehler beim Server
#
# Vorgaben:
# - 2xx → OK, 3xx → Weiterleitung, 4xx → Fehler beim Aufrufer, 5xx → Fehler beim Server
# - Alles außerhalb von 100–599 → unbekannter Code
# - Nutze die Kettenschreibweise 200 <= status < 300 – die gibt es in C und Java nicht
# - Die Bewertung landet in einer Variablen bewertung und wird erst am Ende ausgegeben

BREITE = 52
AUSGABE_TRENNLINIE = "-" * BREITE
AUSGABE_TRENNLINIE_DOPPELT = "=" * BREITE

# Eingabe

prueflauf_name = input("Bitte Name des Prüflaufs eingeben: ")
prueflauf_url = input("Bitte zu prüfende URL eingeben: ").strip()
prueflauf_timeout = float(input("Bitte Timeout (in Sekunden) eingeben: "))
prueflauf_status_code = int(input("Bitte Status Code eingeben: "))


# Verarbeitung

bewertung = "Unbekannter Code"

if (200 <= prueflauf_status_code < 300):
    bewertung = "OK"
elif (300 <= prueflauf_status_code < 400):
    bewertung = "Weiterleitung"
elif (400 <= prueflauf_status_code < 500):
    bewertung = "Fehler beim Aufrufen"
elif (500 <= prueflauf_status_code < 600):
    bewertung = "Fehler beim Server"


# Ausgabe

print()
print(AUSGABE_TRENNLINIE_DOPPELT)
print(f"{'URL-CHECKER':^{BREITE}}")
print(AUSGABE_TRENNLINIE_DOPPELT)

print()
print(f"{'Feld':<14} Wert")
print(AUSGABE_TRENNLINIE)
print(f"{'Prüflauf':<14} {prueflauf_name}")
print(f"{'URL':<14} {prueflauf_url}")
print(f"{'Timeout':<14} {prueflauf_timeout:.1f} s")
print(f"{'Status':<14} {bewertung}")
print(AUSGABE_TRENNLINIE)
print()
