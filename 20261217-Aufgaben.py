### Siehe "06_Theorie_Strings.ipynb"

### 1. Indexierung – einzelne Zeichen ansprechen
# Ein String (Zeichenkette, Typ str) ist eine Folge von Zeichen. Jedes Zeichen eines Strings hat eine Position (Index). 
# Die Zählung beginnt bei 0. Mit eckigen Klammern [] greift man auf ein einzelnes Zeichen zu.

# 1. Gegeben die MAC-Adresse mac = "AA:BB:CC:DD:EE:FF". Gib das erste und das letzte Zeichen aus.
ex_1_1_mac = "AA:BB:CC:DD:EE:FF"
print(f'ex_1_1 -> {ex_1_1_mac[0]}{ex_1_1_mac[-1]}')

# 2. Gegeben hostname = "router01". Gib mit len() die Anzahl der Zeichen aus und greife auf das letzte Zeichen über einen negativen Index zu.
ex_1_2_hostname = "router01"
print("ex_1_2 -> variablenlänge:", len(ex_1_2_hostname), "letztes Zeichen: ", ex_1_2_hostname[-1])

# 3. Gegeben laufwerk = "C:". Gib den Laufwerksbuchstaben (erstes Zeichen) einzeln aus.
ex_1_3_laufwerk = "C:"
print("ex_1_3 -> erster buchstabe: ",ex_1_3_laufwerk[0])


### 2. Slicing – Teilbereiche herausschneiden
# Mit Slicing schneidet man einen Teil aus einem String heraus. Die Syntax ist:
# string[start:stop:step] (stop - wert ist EXklusiv)

# 1. Gegeben ip = "192.168.178.42". Schneide mit Slicing die ersten drei Zeichen ("192") heraus.
ex_2_1_ip = "192.168.178.42"
print("ex_2_1 -> ", ex_2_1_ip[0:3])

# 2. Gegeben dateiname = "backup_2024.tar.gz". Gib mit Slicing die letzten beiden Zeichen aus ("gz"), um die Endung grob zu prüfen.
ex_2_2_dateiname = "backup_2024.tar.gz"
print("ex_2_2 -> ", ex_2_2_dateiname[-2:])

# 3. Gegeben seriennummer = "SN-0099-XY". Kehre den String mit Slicing komplett um.
ex_2_3_seriennummer = "SN-0099-XY"
print("ex_2_3 -> ", ex_2_3_seriennummer[::-1])


### 3. Immutability – Strings sind unveränderlich

# 1. Gegeben kennung = "pc01". Erzeuge daraus durch Verkettung einen neuen String "PC01" (ersten beiden Buchstaben groß), ohne den Originalstring direkt zu verändern.
ex_3_1_kennung = "pc01"
print("ex_3_1 -> ",  "PC" + ex_3_1_kennung[2::])

# 2. Erkläre in einem Kommentar, warum hostname[0] = "X" nicht funktioniert, und zeige die korrekte Alternative über Slicing.
# ERKLÄRUNG >>> Weil die string variable hostname nicht veränderbar ist (immutable)
ex_3_2_hostname = "Bla.de"
ex_3_2_hostname_neu = "X" + ex_3_2_hostname[1::]
ex_3_2_hostname = ex_3_2_hostname_neu
print("ex_3_2 -> ", ex_3_2_hostname)

# 3. Gegeben pfad = "/var/log/syslog". Erzeuge einen neuen String, bei dem /var durch /srv ersetzt ist – nur mit Slicing und Verkettung (noch ohne replace()).
ex_3_3_pfad = "/var/log/syslog"
print("ex_3_3 -> ", "/srv" + ex_3_3_pfad[4::])


### 4. Wichtige String-Methoden
# Eine Methode ist eine Funktion, die fest zu einem bestimmten Objekt (hier: zu einem String) gehört. 

# 1. Eine Benutzereingabe lautet eingabe = "  Administrator  ". Säubere sie mit strip() und wandle sie mit lower() in Kleinbuchstaben um.
ex_4_1_eingabe = "  Administrator  "
print("ex_4_1 -> ", ex_4_1_eingabe.strip().lower())

# 2. Gegeben die IP ip = "192.168.178.42". Zerlege sie mit split(".") und gib das erste und das letzte Oktett aus.
ex_4_2_ip = "192.168.178.42"
ex_4_2_ip_octets = ex_2_1_ip.split(".")
print(f"ex_4_2 -> {ex_4_2_ip_octets[0]} ... {ex_4_2_ip_octets[-1]}")

# 3. Prüfe für den Dateinamen datei = "fehlerprotokoll.log", ob es sich um eine Log-Datei handelt (Endung .log), und gib das Ergebnis aus.
ex_4_3_datei = "fehlerprotokoll.log"
print(f"ex_4_3 -> dateiname endet mit .log: ", ex_4_3_datei.endswith(".log"))

# 4. Aus einer Konfigurationszeile zeile = "PermitRootLogin=no" sollen Schlüssel und Wert getrennt werden. Zerlege an "=" und gib beide aus.
ex_4_4_zeile = "PermitRootLogin=no"
ex_4_4_zeile_zerlegt = ex_4_4_zeile.split("=")
print(f"ex_4_4 -> key: {ex_4_4_zeile_zerlegt[0]}, value: {ex_4_4_zeile_zerlegt[1]}")

# 5. Eine E-Mail-Adresse mail = "Max.Mustermann@FIRMA.DE" soll normalisiert werden: komplett klein, und in Benutzername (vor dem @) und Domain (nach dem @) getrennt.
ex_4_5_mail = "Max.Mustermann@FIRMA.DE"
ex_4_5_user, ex_4_5_domain = ex_4_5_mail.lower().split("@")
print(f"ex_4_5 -> user {ex_4_5_user}, domain {ex_4_5_domain}")

# 6. Gegeben drei Oktette als Strings: a, b, c = "10", "0", "15". Füge sie mit join() zu einer (unvollständigen) IP "10.0.15" zusammen.
ex_4_6_a, ex_4_6_b, ex_4_6_c = "10", "0", "15"
print("ex_4_6 ->", ".".join([ex_4_6_a, ex_4_6_b, ex_4_6_c]))


### 5. ASCII, Unicode & Zeichencodierung
#
# Computer speichern Zeichen intern als Zahlen. Welche Zahl zu welchem Zeichen gehört, legt eine Zeichencodierung fest.
## 1. **ASCII** (American Standard Code for Information Interchange) ist die älteste, grundlegende Tabelle. Sie ordnet den Zahlen **0–127** Zeichen zu
# ord() Zeichen -> Zahl, chr() Zahl -> Zeichen
## 2 Unicode & UTF-8

# 1. Gib mit `ord()` den ASCII-Wert der Buchstaben `"S"`, `"M"` und `"B"` aus (die Buchstaben von "SMB").
ex_5_1_buchstaben = ["S", "M", "B"]
print("ex_5_1 -> ", [ord(buchstabe) for buchstabe in ex_5_1_buchstaben])

# 2. Wandle mit `chr()` die Zahlen 80, 67 und 49 in Zeichen um – welches Kürzel ergibt sich?
ex_5_2_zahlen = [80, 67, 49]
print("ex_5_2 -> ", [chr(zahl) for zahl in ex_5_2_zahlen])

# 3. Prüfe mit `ord()`, ob das Zeichen `"ß"` innerhalb des ASCII-Bereichs liegt (also Codepunkt ≤ 127). Gib den Codepunkt und das Ergebnis der Prüfung aus.
ex_5_3_codepunkt = ord("ß")
print(f'ex_5_3 -> "ß" (Codepunkt {ex_5_3_codepunkt}) innerhalb des ASCII Bereichs (kleiner 128)? {ex_5_3_codepunkt <= 127}')


### 7. Übungen
# Übung 1: Hostname normalisieren
# Eine Eingabe lautet `eingabe = "  WEB-Server-01.LOCAL  "`. Säubere den Rand mit `strip()`, wandle alles in Kleinbuchstaben um (`lower()`) und gib das Ergebnis aus.
ex_7_1_eingabe = "  WEB-Server-01.LOCAL  "
print("ex_7_1 -> ", ex_7_1_eingabe.strip().lower())

# Übung 2: IP-Adresse zerlegen und prüfen
# Gegeben `ip = "192.168.178.42"`. Zerlege die IP mit `split(".")` in ihre vier Oktette. 
# Gib jedes Oktett einzeln mit seiner Position aus (Oktett 1 bis 4) und prüfe für das letzte Oktett, ob es im Bereich 1–254 liegt.
ex_7_2_ip = "192.168.178.42"
ex_7_2_ip_oktett_1, ex_7_2_ip_oktett_2, ex_7_2_ip_oktett_3, ex_7_2_ip_oktett_4 = ex_7_2_ip.split(".")
print(f'ex_7_1 -> Erstes Oktett: {ex_7_2_ip_oktett_1}, Zweites Oktett: {ex_7_2_ip_oktett_2}, Drittes Oktett: {ex_7_2_ip_oktett_3}, Viertes Oktett: {ex_7_2_ip_oktett_4}')
print(f'ex_7_1 -> Das letzte Oktett liegt{" " if 0 < int(ex_7_2_ip_oktett_4) < 255 else " NICHT "}im Bereich 1-254')

# Übung 3: Log-Zeile auswerten
# Gegeben die Log-Zeile `log = "2024-06-25 12:30:05 ERROR Datenbank nicht erreichbar"`. 
# Prüfe mit `startswith()`, ob die Zeile vom Jahr 2024 ist. Prüfe mit `in` oder `find()`, ob es sich um einen ERROR handelt. 
# Zerlege die Zeile mit `split()` und gib Datum und Uhrzeit (die ersten beiden Teile) aus.
ex_7_3_log = "2024-06-25 12:30:05 ERROR Datenbank nicht erreichbar"
ex_7_3_datum, ex_7_3_uhrzeit, *rest = ex_7_3_log.split()
print(f'ex_7_3 -> Die Log-Zeile {"ist" if ex_7_3_log.startswith("2024") else "ist nicht"} aus dem Jahr 2024, und es handelt sich{" " if "ERROR" in ex_7_3_log else " nicht "}um einen Error. Sie stammt vom {ex_7_3_datum}, um {ex_7_3_uhrzeit}')

# Übung 4: Konfigurationszeile robust parsen
# Aus einer SSH-Konfigurationszeile soll Schlüssel und Wert getrennt werden. 
# Beachte, dass um das `=` Leerzeichen stehen können, z. B. `zeile = "  Port = 2222  "`. 
# Säubere zuerst den Rand, zerlege an `"="` und entferne dann auch bei Schlüssel und Wert mögliche Leerzeichen. Gib `Schluessel` und `Wert` sauber aus.
ex_7_4_ssh_zeile = "  Port = 2222  "
ex_7_4_ssh_zeile_split = ex_7_4_ssh_zeile.split("=")
ex_7_4_ssh_key, ex_7_4_ssh_value = ex_7_4_ssh_zeile_split[0].strip(), ex_7_4_ssh_zeile_split[1].strip()
print(f'ex_7_4 -> key: {ex_7_4_ssh_key}, value: {ex_7_4_ssh_value}')

# Übung 5: MAC-Adresse umformatieren
# Eine MAC-Adresse liegt mit Doppelpunkten vor: `mac = "AA:BB:CC:DD:EE:FF"`. Wandle sie in das Bindestrich-Format `AA-BB-CC-DD-EE-FF` um – 
# einmal mit `replace()` (einfach) und einmal über `split(":")` + `join("-")` (zum Üben beider Wege).
ex_7_5_mac = "AA:BB:CC:DD:EE:FF"
ex_7_5_mac_replace = ex_7_5_mac.replace(":", "-")
ex_7_5_mac_split_join = "-".join(ex_7_5_mac.split(":"))
print(f"ex_7_5 -> replace: {ex_7_5_mac_replace}, split & join: {ex_7_5_mac_split_join}")
