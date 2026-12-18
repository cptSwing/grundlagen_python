# Übungen 2.1 Einfaches if

# 1. Schreibe ein if, das "Volljährig!" ausgibt, wenn die Variable alter mindestens 18 ist.

uebung_2_1_1_alter = 18

if (uebung_2_1_1_alter >= 18):
    print("Volljährig!")


# 2. Schreibe ein if, das "Passwort zu kurz" ausgibt, wenn ein passwort weniger als 8 Zeichen hat (len()).

uebung_2_1_2_passwort = "toofew"

if (len(uebung_2_1_2_passwort) < 8):
    print("Passwort zu kurz")


# 3. Schreibe ein if, das "Gratis Versand!" ausgibt, wenn ein warenkorb_wert über 50 liegt.

uebung_2_1_3_warenkorb_wert = 52.5

if (uebung_2_1_3_warenkorb_wert > 50):
    print("Gratis Versand!")

# Übungen 2.2. if/else

# 1. Gib "gerade" oder "ungerade" aus, je nachdem ob zahl durch 2 teilbar ist (zahl % 2 == 0).

uebung_2_2_1_zahl = 12

if (uebung_2_2_1_zahl % 2 == 0):
    print("gerade")
else:
    print("ungerade")

# 2. Gib "Du darfst fahren" oder "Kein Führerschein" aus, abhängig von der Variable hat_fuehrerschein (bool).

uebung_2_2_2_hat_fuehrerschein = True

if (uebung_2_2_2_hat_fuehrerschein):
    print("Du darfst fahren")
else:
    print("Kein Führerschein")

# 3. Gib "positiv" oder "negativ oder null" für eine Variable kontostand aus.

uebung_2_2_3_kontostand = 12.6

if (uebung_2_2_3_kontostand):
    print("positiv")
else:
    print("negativ oder null")


# Übungen 2.3 if / elif / elif

# 1. Gib für eine bestimmte (Bedingung) uhrzeit - "Guten Morgen", "Guten Tag" oder "Guten Abend" aus. 24H - vorusgesetzt, nur Ganzzahl angaben.

uebung_2_3_3_uhrzeit = 13

if (uebung_2_3_3_uhrzeit < 11):
    print("Guten Morgen")
elif (uebung_2_3_3_uhrzeit < 18):
    print("Guten Tag")
else:
    print("Guten Abend")

# 2. Ordne eine temperatur ein: "kalt" (< Wert), "mild" (< Wert) oder "heiss".

uebung_2_3_3_temperatur = 15

if (uebung_2_3_3_temperatur < 10):
    print("kalt")
elif (uebung_2_3_3_temperatur < 20):
    print("mild")
else:
    print("heiss")

# 3. Wandle eine ampelfarbe ("rot"/"gelb"/"gruen") in eine Aktion um, sonst "unbekannt".

uebung_2_3_3_ampelfarbe = "gruen"

if (uebung_2_3_3_ampelfarbe == "rot"):
    print("Stehen bleiben!")
elif (uebung_2_3_3_ampelfarbe == "gelb"):
    print("Augen zu und richtig Gas geben!")
elif (uebung_2_3_3_ampelfarbe == "gruen"):
    print("Fahren!")
else:
    print("Unbekannt")


# 2.4 Verschachtelte Bedingungen

# 1. Prüfe verschachtelt: Wenn eingeloggt (ja oder nein) ist und Rolle ist Admin, gib "Adminbereich" aus, sonst "Kein Zugriff".

uebung_2_4_1_eingeloggt = True
uebung_2_4_1_rolle = "Admin"
uebung_2_4_1_no_access = "Kein Zugriff"

if (uebung_2_4_1_eingeloggt):
    if (uebung_2_4_1_rolle == "Admin"):
        print("Adminbereich")
    else:
        print(uebung_2_4_1_no_access)
else:
    print(uebung_2_4_1_no_access)


# 2. Prüfe: Wenn eine zahl positiv ist, prüfe innen, ob sie gerade oder ungerade ist.

uebung_2_4_2_zahl = 13

if (uebung_2_4_2_zahl > 0):
    if (uebung_2_4_2_zahl % 2 == 0):
        print("gerade")
    else:
        print("ungerade")
elif (uebung_2_4_2_zahl < 0):
    print("negative Zahl, kann nicht prüfen")
else:
    print("0 - neutrale Zahl, kann nicht prüfen")

# 3. Prüfe: Wenn wochentag kein Wochenende ist, prüfe innen, ob es schon nach 17 Uhr ist → "Feierabend" oder "Arbeitszeit".

uebung_2_4_3_wochentag = "Montag"
uebung_2_4_3_uhrzeit = 11

if (uebung_2_4_3_wochentag != "Samstag" and uebung_2_4_3_wochentag != "Sonntag"):
    if (uebung_2_4_3_uhrzeit > 17):
        print("Feierabend")
    else:
        print("Arbeitszeit")


# 2.5 pass – der Platzhalter

# 1. Schreibe ein if/else, bei dem der if-Zweig (Bedingung x > 100) nur ein pass enthält und der else-Zweig "klein" ausgibt.

uebung_2_5_1_x = 50

if (uebung_2_5_1_x > 100):
    pass    # 2DO muss noch ergänzt werden
else:
    print("klein")


# 2. Schreibe eine leere Funktion spaeter_machen() mit nur pass im Körper.

def uebung_2_5_2_spaeter_machen():
    pass


# 3. Schreibe eine if/elif/else-Kette für eine Note, bei der nur der "Sehr gut"-Fall mit pass markiert ist (noch nicht implementiert).

uebung_2_5_3_note = "Gut"

if (uebung_2_5_3_note == "Sehr Gut"):
    pass
elif (uebung_2_5_3_note == "Gut" or uebung_2_5_3_note == "Befriedigend"):
    print("Good effort")
else:
    print("Try again")


# 3. Truthy und Falsy

# 1. Teste mit bool(), ob Ziffer Null als Text truthy oder falsy ist.

uebung_3_1_ziffer = "Null"

print(bool(uebung_3_1_ziffer))  # True

# 2. Teste mit bool() die Werte 0.00001 und -0.0.

print(bool(0.00001))  # True
print(bool(-0.0))  # False

# 3. Schreibe ein if/if not, das "leer" ausgibt, wenn ein String name falsy ist.

uebung_3_3_name = ""

if (not uebung_3_3_name):
    print("leer")


# 6. Ternärer Operator (Bedingte Zuweisung)

# 1. Pizza-Entscheider: Eine Variable hunger ist True oder False. Setze essen per ternärem Operator auf "Pizza" (bei Hunger) oder "noch warten".

uebung_6_1_hunger = True

uebung_6_1_essen = "Pizza" if uebung_6_1_hunger else "noch warten"
print(uebung_6_1_essen)

# 2. Wetter-Outfit: Gegeben eine Temperatur grad. Setze outfit per ternärem Operator auf "Jacke", wenn es unter 15 Grad ist, sonst "T-Shirt".

uebung_6_2_grad = 3

uebung_6_2_outfit = "Jacke" if uebung_6_2_grad < 15 else "T-Shirt"
print(f"Heute anziehen: {uebung_6_2_outfit}")

# 3. Highscore-Überschreiben (ohne Liste): Du hast `highscore = 100` und `neuer_score = 130`. Überschreibe `highscore` per ternärem Operator mit dem größeren der beiden Werte (ohne `max()`).

uebung_6_3_highscore = 100
uebung_6_3_neuer_score = 130

uebung_6_3_highscore = uebung_6_3_neuer_score if uebung_6_3_neuer_score > uebung_6_3_highscore else uebung_6_3_highscore
print(uebung_6_3_highscore)


# 9. Übungen

# Übung 1: Ampelsteuerung
# Schreibe eine `if / elif / else `-Kette, die für die Farben `"rot"`, `"gelb"` und `"gruen"` die passende Fahranweisung ausgibt.
# Ungültige Farben sollen einen Hinweis ausgeben.

uebung_9_1_ampelfarbe = "gelb"

if uebung_9_1_ampelfarbe == "rot":
    print("Anhalten")
elif uebung_9_1_ampelfarbe == "gelb":
    print("Vorsicht")
elif uebung_9_1_ampelfarbe == "gruen":
    print("Fahren")
else:
    print("Hinweis: Falsche Ampelfarbe")


# Übung 2: Schaltjahr prüfen
# Ein Jahr ist ein Schaltjahr, wenn gilt:
# - Es ist durch 4 teilbar und nicht durch 100 teilbar, _es sei denn_ es ist durch 100 UND 400 teilbar.
# Schreibe eine Bedingung, die für `jahr = 2024`, `jahr = 1900` und `jahr = 2000` das korrekte Ergebnis liefert.


def uebung_9_2_is_leap_year(year):
    return True if (year %
                    4 == 0 and (year % 100 != 0 or year % 400 == 0)) else False


print(uebung_9_2_is_leap_year(2024), uebung_9_2_is_leap_year(
    1900), uebung_9_2_is_leap_year(2000))


# Übung 3: Passwort-Validator
# Schreibe einen Passwort-Validator, der ein Passwort auf folgende Regeln prüft:
# - Mindestens 8 Zeichen lang
# - Enthält mindestens eine Ziffer ( any(c.isdigit() for c in pw) )
# - Enthält mindestens einen Großbuchstaben ( any(c.isupper() for c in pw) )
# - Enthält kein Leerzeichen
# Gib für jede verletzte Regel eine eigene Fehlermeldung aus. Wenn alle Regeln erfüllt sind: "Passwort akzeptiert".


def uebung_9_3_validator(passwort):
    ergebnis = None

    if len(passwort) < 8:
        ergebnis = "Fehler: Das Passwort ist zu kurz"
    elif not any(char.isdigit() for char in passwort):
        ergebnis = "Fehler: Das Passwort enthält nicht eine Ziffer"
    elif not any(char.isupper() for char in passwort):
        ergebnis = "Fehler: Das Passwort benötigt mindestens einen Grossbuchstaben"
    elif passwort.count(" ") > 0:
        ergebnis = "Fehler: Das Passwort enthält Leerzeichen"
    else:
        ergebnis = "Passwort akzeptiert"

    return ergebnis


print(uebung_9_3_validator("mYs8ddpss "))
