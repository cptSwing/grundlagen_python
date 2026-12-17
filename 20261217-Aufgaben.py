### Siehe "06_Theorie_Strings.ipynb"

### 1. Indexierung – einzelne Zeichen ansprechen
# Ein String (Zeichenkette, Typ str) ist eine Folge von Zeichen. Jedes Zeichen eines Strings hat eine Position (Index). 
# Die Zählung beginnt bei 0. Mit eckigen Klammern [] greift man auf ein einzelnes Zeichen zu.

# 1. Gegeben die MAC-Adresse mac = "AA:BB:CC:DD:EE:FF". Gib das erste und das letzte Zeichen aus.
ex_6_1_1_mac = "AA:BB:CC:DD:EE:FF"
print(f'ex_6_1_1 -> {ex_6_1_1_mac[0]}{ex_6_1_1_mac[-1]}')

# 2. Gegeben hostname = "router01". Gib mit len() die Anzahl der Zeichen aus und greife auf das letzte Zeichen über einen negativen Index zu.
ex_6_1_2_hostname = "router01"
print("ex_6_1_2 -> variablenlänge:", len(ex_6_1_2_hostname), "letztes Zeichen: ", ex_6_1_2_hostname[-1])

# 3. Gegeben laufwerk = "C:". Gib den Laufwerksbuchstaben (erstes Zeichen) einzeln aus.
ex_6_1_3_laufwerk = "C:"
print("ex_6_1_3 -> erster buchstabe: ",ex_6_1_3_laufwerk[0])


### 2. Slicing – Teilbereiche herausschneiden
# Mit Slicing schneidet man einen Teil aus einem String heraus. Die Syntax ist:
# string[start:stop:step] (stop - wert ist EXklusiv)

# 1. Gegeben ip = "192.168.178.42". Schneide mit Slicing die ersten drei Zeichen ("192") heraus.
ex_6_2_1_ip = "192.168.178.42"
print("ex_6_2_1 -> ", ex_6_2_1_ip[0:3])

# 2. Gegeben dateiname = "backup_2024.tar.gz". Gib mit Slicing die letzten beiden Zeichen aus ("gz"), um die Endung grob zu prüfen.
ex_6_2_2_dateiname = "backup_2024.tar.gz"
print("ex_6_2_2 -> ", ex_6_2_2_dateiname[-2:])

# 3. Gegeben seriennummer = "SN-0099-XY". Kehre den String mit Slicing komplett um.
ex_6_2_3_seriennummer = "SN-0099-XY"
print("ex_6_2_3 -> ", ex_6_2_3_seriennummer[::-1])


### 3. Immutability – Strings sind unveränderlich

# 1. Gegeben kennung = "pc01". Erzeuge daraus durch Verkettung einen neuen String "PC01" (ersten beiden Buchstaben groß), ohne den Originalstring direkt zu verändern.
ex_6_3_1_kennung = "pc01"
print("ex_6_3_1 -> ",  "PC" + ex_6_3_1_kennung[2::])

# 2. Erkläre in einem Kommentar, warum hostname[0] = "X" nicht funktioniert, und zeige die korrekte Alternative über Slicing.
# ERKLÄRUNG >>> Weil die string variable hostname nicht veränderbar ist (immutable)
ex_6_3_2_hostname = "Bla.de"
ex_6_3_2_hostname_neu = "X" + ex_6_3_2_hostname[1::]
ex_6_3_2_hostname = ex_6_3_2_hostname_neu
print("ex_6_3_2 -> ", ex_6_3_2_hostname)

# 3. Gegeben pfad = "/var/log/syslog". Erzeuge einen neuen String, bei dem /var durch /srv ersetzt ist – nur mit Slicing und Verkettung (noch ohne replace()).
ex_6_3_3_pfad = "/var/log/syslog"
print("ex_6_3_3 -> ", "/srv" + ex_6_3_3_pfad[4::])


### 4. Wichtige String-Methoden
# Eine Methode ist eine Funktion, die fest zu einem bestimmten Objekt (hier: zu einem String) gehört. 

# 1. Eine Benutzereingabe lautet eingabe = "  Administrator  ". Säubere sie mit strip() und wandle sie mit lower() in Kleinbuchstaben um.
ex_6_4_1_eingabe = "  Administrator  "
print("ex_6_4_1 -> ", ex_6_4_1_eingabe.strip().lower())

# 2. Gegeben die IP ip = "192.168.178.42". Zerlege sie mit split(".") und gib das erste und das letzte Oktett aus.
ex_6_4_2_ip = "192.168.178.42"
ex_6_4_2_ip_octets = ex_6_2_1_ip.split(".")
print(f"ex_6_4_2 -> {ex_6_4_2_ip_octets[0]} ... {ex_6_4_2_ip_octets[-1]}")

# 3. Prüfe für den Dateinamen datei = "fehlerprotokoll.log", ob es sich um eine Log-Datei handelt (Endung .log), und gib das Ergebnis aus.
ex_6_4_3_datei = "fehlerprotokoll.log"
print(f"ex_6_4_3 -> dateiname endet mit .log: ", ex_6_4_3_datei.endswith(".log"))

# 4. Aus einer Konfigurationszeile zeile = "PermitRootLogin=no" sollen Schlüssel und Wert getrennt werden. Zerlege an "=" und gib beide aus.
ex_6_4_4_zeile = "PermitRootLogin=no"
ex_6_4_4_zeile_zerlegt = ex_6_4_4_zeile.split("=")
print(f"ex_6_4_4 -> key: {ex_6_4_4_zeile_zerlegt[0]}, value: {ex_6_4_4_zeile_zerlegt[1]}")

# 5. Eine E-Mail-Adresse mail = "Max.Mustermann@FIRMA.DE" soll normalisiert werden: komplett klein, und in Benutzername (vor dem @) und Domain (nach dem @) getrennt.
ex_6_4_5_mail = "Max.Mustermann@FIRMA.DE"
ex_6_4_5_user, ex_6_4_5_domain = ex_6_4_5_mail.lower().split("@")
print(f"ex_6_4_5 -> user {ex_6_4_5_user}, domain {ex_6_4_5_domain}")

# 6. Gegeben drei Oktette als Strings: a, b, c = "10", "0", "15". Füge sie mit join() zu einer (unvollständigen) IP "10.0.15" zusammen.
ex_6_4_6_a, ex_6_4_6_b, ex_6_4_6_c = "10", "0", "15"
print("ex_6_4_6 ->", ".".join([ex_6_4_6_a, ex_6_4_6_b, ex_6_4_6_c]))


### 5. ASCII, Unicode & Zeichencodierung
#
# Computer speichern Zeichen intern als Zahlen. Welche Zahl zu welchem Zeichen gehört, legt eine Zeichencodierung fest.
## 1. ASCII (American Standard Code for Information Interchange) ist die älteste, grundlegende Tabelle. Sie ordnet den Zahlen 0–127 Zeichen zu
# ord() Zeichen -> Zahl, chr() Zahl -> Zeichen
## 2 Unicode & UTF-8

# 1. Gib mit ord() den ASCII-Wert der Buchstaben "S", "M" und "B" aus (die Buchstaben von "SMB").
ex_6_5_1_buchstaben = ["S", "M", "B"]
print("ex_6_5_1 -> ", [ord(buchstabe) for buchstabe in ex_6_5_1_buchstaben])

# 2. Wandle mit chr() die Zahlen 80, 67 und 49 in Zeichen um – welches Kürzel ergibt sich?
ex_6_5_2_zahlen = [80, 67, 49]
print("ex_6_5_2 -> ", [chr(zahl) for zahl in ex_6_5_2_zahlen])

# 3. Prüfe mit ord(), ob das Zeichen "ß" innerhalb des ASCII-Bereichs liegt (also Codepunkt ≤ 127). Gib den Codepunkt und das Ergebnis der Prüfung aus.
ex_6_5_3_codepunkt = ord("ß")
print(f'ex_6_5_3 -> "ß" (Codepunkt {ex_6_5_3_codepunkt}) innerhalb des ASCII Bereichs (kleiner 128)? {ex_6_5_3_codepunkt <= 127}')


### 7. Übungen
# Übung 1: Hostname normalisieren
# Eine Eingabe lautet eingabe = "  WEB-Server-01.LOCAL  ". Säubere den Rand mit strip(), wandle alles in Kleinbuchstaben um (lower()) und gib das Ergebnis aus.
ex_6_7_1_eingabe = "  WEB-Server-01.LOCAL  "
print("ex_6_7_1 -> ", ex_6_7_1_eingabe.strip().lower())

# Übung 2: IP-Adresse zerlegen und prüfen
# Gegeben ip = "192.168.178.42". Zerlege die IP mit split(".") in ihre vier Oktette. 
# Gib jedes Oktett einzeln mit seiner Position aus (Oktett 1 bis 4) und prüfe für das letzte Oktett, ob es im Bereich 1–254 liegt.
ex_6_7_2_ip = "192.168.178.42"
ex_6_7_2_ip_oktett_1, ex_6_7_2_ip_oktett_2, ex_6_7_2_ip_oktett_3, ex_6_7_2_ip_oktett_4 = ex_6_7_2_ip.split(".")
print(f'ex_6_7_1 -> Erstes Oktett: {ex_6_7_2_ip_oktett_1}, Zweites Oktett: {ex_6_7_2_ip_oktett_2}, Drittes Oktett: {ex_6_7_2_ip_oktett_3}, Viertes Oktett: {ex_6_7_2_ip_oktett_4}')
print(f'ex_6_7_1 -> Das letzte Oktett liegt{" " if 0 < int(ex_6_7_2_ip_oktett_4) < 255 else " NICHT "}im Bereich 1-254')

# Übung 3: Log-Zeile auswerten
# Gegeben die Log-Zeile log = "2024-06-25 12:30:05 ERROR Datenbank nicht erreichbar". 
# Prüfe mit startswith(), ob die Zeile vom Jahr 2024 ist. Prüfe mit in oder find(), ob es sich um einen ERROR handelt. 
# Zerlege die Zeile mit split() und gib Datum und Uhrzeit (die ersten beiden Teile) aus.
ex_6_7_3_log = "2024-06-25 12:30:05 ERROR Datenbank nicht erreichbar"
ex_6_7_3_datum, ex_6_7_3_uhrzeit, *rest = ex_6_7_3_log.split()
print(f'ex_6_7_3 -> Die Log-Zeile ist{" " if ex_6_7_3_log.startswith("2024") else " nicht "}aus dem Jahr 2024, und es handelt sich{" " if "ERROR" in ex_6_7_3_log else " nicht "}um einen Error. Sie stammt vom {ex_6_7_3_datum}, um {ex_6_7_3_uhrzeit}')

# Übung 4: Konfigurationszeile robust parsen
# Aus einer SSH-Konfigurationszeile soll Schlüssel und Wert getrennt werden. 
# Beachte, dass um das = Leerzeichen stehen können, z. B. zeile = "  Port = 2222  ". 
# Säubere zuerst den Rand, zerlege an "=" und entferne dann auch bei Schlüssel und Wert mögliche Leerzeichen. Gib Schluessel und Wert sauber aus.
ex_6_7_4_ssh_zeile = "  Port = 2222  "
ex_6_7_4_ssh_zeile_split = ex_6_7_4_ssh_zeile.split("=")
ex_6_7_4_ssh_key, ex_6_7_4_ssh_value = ex_6_7_4_ssh_zeile_split[0].strip(), ex_6_7_4_ssh_zeile_split[1].strip()
print(f'ex_6_7_4 -> key: {ex_6_7_4_ssh_key}, value: {ex_6_7_4_ssh_value}')

# Übung 5: MAC-Adresse umformatieren
# Eine MAC-Adresse liegt mit Doppelpunkten vor: mac = "AA:BB:CC:DD:EE:FF". Wandle sie in das Bindestrich-Format AA-BB-CC-DD-EE-FF um – 
# einmal mit replace() (einfach) und einmal über split(":") + join("-") (zum Üben beider Wege).
ex_6_7_5_mac = "AA:BB:CC:DD:EE:FF"
ex_6_7_5_mac_replace = ex_6_7_5_mac.replace(":", "-")
ex_6_7_5_mac_split_join = "-".join(ex_6_7_5_mac.split(":"))
print(f"ex_6_7_5 -> replace: {ex_6_7_5_mac_replace}, split & join: {ex_6_7_5_mac_split_join}")


### 7 – Fehlerbehandlung (try/except) - s. 07_Theorie_Fehlerbehandlung.ipynb
# Eine Exception (Ausnahme) ist ein Ereignis, das den normalen Programmablauf unterbricht, weil etwas Unerwartetes passiert ist.
# Ohne Behandlung führt jede Exception zum Absturz des Programms.

## 2. `try` / `except` – die Grundform
# Mit try und except umschließt man Code, der schiefgehen könnte
# Python versucht (try) den Block auszuführen. Tritt ein Fehler auf, springt es sofort in den except-Block – das Programm stürzt nicht ab.

# 1. Umschließe die Zeile `ergebnis = 10 / 0` mit `try`/`except`, sodass statt eines Absturzes `"Division nicht moeglich"` ausgegeben wird.
try:
    ex_7_2_1_ergebnis = 10 / 0
except:
    print("ex_7_2_1 -> Division nicht möglich")

# 2. Ein Sensorwert kommt als Text: `messwert = "kaputt"`. Versuche, ihn mit `float()` umzuwandeln, und fange einen möglichen Fehler ab mit der Meldung `"Ungueltiger Messwert"`.
ex_7_2_2_messwert = "kaputt"
try:
    ex_7_2_2_messwert_f = float(ex_7_2_2_messwert)
except:
    print("ex_7_2_2 -> Ungültiger Messwert")

# 3. Versuche, das dritte Element (`teile[2]`) aus `teile = "a:b".split(":")` zu lesen (es gibt nur zwei) und fange den Fehler mit `"Feld fehlt"` ab.
try:
    ex_7_2_3_a, ex_7_2_3_b, ex_7_2_3_c = "a:b".split(":")
except:
    print("ex_7_2_3 -> Feld fehlt")


## 3. Konkrete Fehlertypen abfangen
# **Gezielt** bestimmte Fehlertypen ab, indem man den Typ hinter `except` angibt. Ggf. mehrer except-Blöcke, und zus. als fehler Objekt
# Z.B. (ValueError, ZeroDivisionError, TypeError, IndexError, KeyError, FileNotFoundError)

# 1. Lies `port = int("http")` in einem try-Block und fange gezielt einen `ValueError` mit der Meldung `"Port muss eine Zahl sein"` ab.
try:
    ex_7_3_1_port = int("http")
except ValueError:
    print("ex_7_3_1 -> Port muss eine Zahl sein")

# 2. Berechne den Durchschnitt `summe / anzahl` mit `summe = 50`, `anzahl = 0`. Fange gezielt den `ZeroDivisionError` ab und gib `"Keine Daten vorhanden"` aus.
ex_7_3_2_summe = 50
ex_7_3_2_anzahl = 0
try:
    ex_7_3_2_ergebnis = ex_7_3_2_summe / ex_7_3_2_anzahl
except ZeroDivisionError:
    print("ex_7_3_2 -> Keine Division durch 0")

# 3. Schreibe einen try-Block, der sowohl `ValueError` als auch `ZeroDivisionError` getrennt abfängt:
# Wandle `"10"` in eine Zahl um und teile `100` durch sie (hier klappt es), aber baue beide except-Blöcke ein.
try:
    ex_7_3_3_num = int("10")
    ex_7_3_3_ergebnis = ex_7_3_3_num / 100
    print("ex_7_3_3 ->", ex_7_3_3_ergebnis)
except ValueError:
    print("ex_7_3_3 -> ValueError!")
except ZeroDivisionError:
    print("ex_7_3_3 -> ZeroDivisionError!")


## 4. `else` und `finally`
# Der `try`-Block kann um zwei weitere Teile ergänzt werden: "else" (wenn _kein_ Fehler auftrat) & "finally" (_immer, egal_ ob ein Fehler auftrat oder nicht, bspw Cleanup)

# 1. Wandle `"3.14"` mit `float()` um. Nutze `else`, um bei Erfolg `"Wert ok"` auszugeben, und `finally`, um `"Pruefung beendet"` auszugeben.
try:
    ex_7_4_1_num = float("3.14")
except:
    print("ex_7_4_1 -> Exception!")
else:
    print('ex_7_4_1 -> "3.14" als float:', ex_7_4_1_num)
finally:
    print("ex_7_4_1 -> Prüfung beendet")

# 2. Versuche `int("abc")` umzuwandeln. Beobachte, dass der `else`-Block diesmal **nicht** läuft, der `finally`-Block aber doch.
try:
    ex_7_4_2_integer = int("abc")
except Exception as exception:
    print("ex_7_4_2 -> Exception caught!", exception)
else:
    print('ex_7_4_2 -> "abc" als integer:', ex_7_4_2_integer)
finally:
    print("ex_7_4_2 -> Prüfung beendet")

# 3. Simuliere das Öffnen einer Konfiguration: Gib im `try` `"Konfig gelesen"` aus und im `finally` `"Datei geschlossen"` (Aufräumen passiert immer).
try:
    print("ex_7_4_3 -> Konfig gelesen")
except Exception as exception:
    print("ex_7_4_3 -> Datei konnte nicht gelesen werden", exception)
finally:
    print("ex_7_4_3 -> Datei geschlossen")


## 5. Die Exception-Hierarchie
# Ganz oben steht `BaseException`, darunter `Exception` – und von `Exception` leiten sich fast alle konkreten Fehler ab.
# Fängt man einen **Oberbegriff** ab, erwischt man auch alle **darunterliegenden** Typen. `except Exception:` fängt also fast alles.

# 1. Fange mit einem einzigen `except Exception` sowohl die Umwandlung `int("xx")` als auch eine mögliche Division durch 0 ab und gib jeweils den Fehlertyp aus (`type(e).__name__`).
try:
    ex_7_5_1_integer = int("xx")
    ex_7_5_1_result = ex_7_5_1_integer / 0
except Exception as e:
    print("ex_7_5_1 -> Exception caught:", type(e).__name__)

# 2. `IndexError` und `KeyError` gehören beide zu `LookupError`. Fange den Zugriff `teile[5]` (aus `teile = "a:b".split(":")`) über den Oberbegriff `LookupError` ab.
ex_7_5_2_teile = "a:b".split(":")
try:
    print("ex_7_5_2 -> look up of ex_7_5_2_teile[5]:", ex_7_5_2_teile[5])
except LookupError as exception:
    print(f'ex_7_5_2 -> {type(exception).__name__} caught:', exception)

# 3. Erkläre in einem Kommentar, warum `except Exception` den `ValueError` aus `int("abc")` mit abfängt.
# KOMMENTAR: Weil ValueError abstammt von der Exception Klasse


## 6. `raise` – Fehler selbst auslösen
# Selbst einen Fehler auslösen, wenn eine Bedingung verletzt ist – dafür gibt es `raise`:

# 1. Löse mit `raise` einen `ValueError` aus, wenn eine Variable `temperatur` unter dem absoluten Nullpunkt (−273.15 °C) liegt. Teste mit `-300`.
ex_7_6_1_temperatur = -300
ex_7_6_1_nullpunkt = -273.15
try:
    if ex_7_6_1_temperatur < ex_7_6_1_nullpunkt:
        raise ValueError(f'Temperatur {ex_7_6_1_temperatur} liegt unter dem absoluten Nullpunkt ({ex_7_6_1_nullpunkt})')
except Exception as ex:
    print(f'ex_7_6_1 -> Exception {type(ex).__name__} caught!', ex)

# 2. Schreibe eine Prüfung, die mit `raise ValueError` reagiert, wenn ein Prozentwert nicht zwischen 0 und 100 liegt. Teste mit `150`.
ex_7_6_2_prozentwert = 150
try:
    if (not (0 < ex_7_6_2_prozentwert < 100)):
        raise ValueError(f'Prozentwert {ex_7_6_2_prozentwert} liegt nicht zwischen 0 und 100!')
except ValueError as ve:
    print(f'ex_7_6_2 -> Exception {type(ve).__name__} caught!', ve)

# 3. Löse einen `ZeroDivisionError` bewusst selbst aus, wenn eine Variable `anzahl` gleich 0 ist, bevor du teilst.
ex_7_6_3_dividend = 15
ex_7_6_3_divisor = 0

try:
    if ex_7_6_3_divisor == 0:
        raise ZeroDivisionError("Can not divide by zero")
    ex_7_6_3_quotient = ex_7_6_3_dividend / ex_7_6_3_divisor
    print("ex_7_6_3 -> ex_7_6_3_quotient:", ex_7_6_3_quotient)
except ZeroDivisionError as zde:
    print(f'ex_7_6_3 -> Exception {type(zde).__name__} caught!', zde)
