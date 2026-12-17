# Übungen zu Operatoren

# **Übung 1: Ganzzahldivision und Modulo**
# Du hast 50 Bonbons, die gleichmäßig an 7 Kinder verteilt werden sollen. Berechne, wie viele Bonbons jedes Kind bekommt und wie viele übrig bleiben.

eins_count_bonbons = 50
eins_count_kinder = 7

eins_result = eins_count_bonbons // eins_count_kinder
eins_rest = eins_count_bonbons % eins_count_kinder

print("pro kind: ", eins_result,"rest ", eins_rest)

# **Übung 2: Shortcut-Operatoren**
# Ein Spieler startet mit `punktestand = 0`. 
# Er bekommt nacheinander 15 Punkte, dann nochmal 27 Punkte, verliert dann 10 Punkte und sein Punktestand wird zum Schluss verdoppelt. 
# Nutze ausschließlich Shortcut-Operatoren.

zwei_punktestand = 0
zwei_punktestand += 15
zwei_punktestand += 27
zwei_punktestand -= 10
zwei_punktestand *= 2

print(zwei_punktestand)

# **Übung 3: Operatorrangfolge**
# Berechne den Ausdruck `10 - 2 * 3 ** 2 + 4` zunächst von Hand (mit Begründung der Reihenfolge), dann mit Python. 
# Setze anschließend Klammern so, dass das Ergebnis stattdessen `76` ergibt.

# 10 - 2 * 3 ** 2 + 4 = 10 - 2 * 9 + 4 = 10 - 18 + 4 = -4

drei_rangfolge = 10 - 2 * 3 ** 2 + 4
drei_rangfolge_klammern = (10 - 2) * 3 ** 2 + 4

print(drei_rangfolge, drei_rangfolge_klammern)

# **Übung 4: Bitwise-Operatoren**
# Verknüpfe die Binärzahlen `0b1110` und `0b0101` einmal mit `&`, einmal mit `|` und einmal mit `^`. 
# Gib jeweils das Ergebnis sowohl binär als auch dezimal aus.

vier_AND = 0b1110 & 0b0101
vier_OR = 0b1110 | 0b0101
vier_XOR = 0b1110 ^ 0b0101

# print("vier_AND: ", bin(vier_AND), int(vier_AND, 10))

print("vier_AND: ",vier_AND,"vier_AND binär: ", bin(vier_AND))
print("vier_OR: ", vier_OR,"vier_OR: ", bin(vier_OR))
print("vier_XOR: ", vier_XOR, "vier_XOR binär: ", bin(vier_XOR))


# **Übung 5: Float-Genauigkeit**
# Prüfe, ob `0.2 + 0.1` in Python exakt `0.3` ergibt. 
# Finde anschließend eine Möglichkeit, den Vergleich trotzdem sinnvoll auf "gleich" zu prüfen.

fuenf_addition = 0.2 + 0.1
fuenf_addition_rounded = round(fuenf_addition, 1)
fuenf_vergleich = 0.3 == fuenf_addition
fuenf_vergleich_rounded = 0.3 == fuenf_addition_rounded

print("fuenf_addition: ", fuenf_addition, "fuenf_vergleich: ", fuenf_vergleich)
print("mit round(fuenf_addition): ", "fuenf_vergleich_rounded: ", fuenf_vergleich_rounded)



# **Übung 6: Type Casting**
# Die Variable `eingabe = "25"` enthält eine Zahl als Text (so, wie es später bei `input()` der Fall sein wird). 
# Wandle sie in eine echte Zahl um und addiere 10 dazu. 
# Wandle das Ergebnis anschließend wieder in einen String um und gib einen vollständigen Satz aus.

sechs_eingabe_str = "25"
sechs_eingabe_int = int(sechs_eingabe_str) + 10
print("eingabe + 10 als string: ", str(sechs_eingabe_int))

# 7. Übungen

# Mini-Übung 1: Wertetausch in der Praxis
# Lege zwei Variablen `kontostand_a` und `kontostand_b` mit beliebigen Werten an
# und tausche ihre Werte mit der Wertetausch-Technik aus Abschnitt 1.2.

sieben_eins_a_kontostand_a = 12
sieben_eins_a_kontostand_b = 200

sieben_eins_a_kontostand_a, sieben_eins_a_kontostand_b = sieben_eins_a_kontostand_b, sieben_eins_a_kontostand_a

print("sieben_eins_a_kontostand_a: ", sieben_eins_a_kontostand_a, "sieben_eins_a_kontostand_b: ", sieben_eins_a_kontostand_b)

sieben_eins_b_kontostand_a = 12
sieben_eins_b_kontostand_b = 200

sieben_eins_b_kontostand_temp = sieben_eins_b_kontostand_a
sieben_eins_b_kontostand_a = sieben_eins_b_kontostand_b
sieben_eins_b_kontostand_b = sieben_eins_b_kontostand_temp

print("sieben_eins_b_kontostand_a: ", sieben_eins_b_kontostand_a, "sieben_eins_b_kontostand_b: ", sieben_eins_b_kontostand_b)


# Mini-Übung 2: Konstante und Kreisfläche
# Definiere eine Konstante `PI` und berechne damit die Fläche eines Kreises mit Radius 5 (Formel: Fläche = PI · Radius²).

SIEBEN_ZWEI_PI = 3.14159265

sieben_zwei_a_radius = 5
sieben_zwei_a_flaeche = sieben_zwei_a_radius ** 2 * SIEBEN_ZWEI_PI

print("sieben_zwei_a_flaeche: ", sieben_zwei_a_flaeche)

# Mini-Übung 2b: Kreisfläche und Kreisumfang
# Berechne zusätzlich zur Fläche auch den Umfang des Kreises (Formel: Umfang = 2 · PI · Radius)
# und gib beide Werte gerundet auf zwei Nachkommastellen aus.

sieben_zwei_b_umfang = 2 * sieben_zwei_a_radius * SIEBEN_ZWEI_PI
print("sieben_zwei_a_flaeche: ", round(sieben_zwei_a_flaeche, 2), "sieben_zwei_b_umfang: ", round(sieben_zwei_b_umfang, 2))


# Mini-Übung 2c: Volumen und Oberfläche einer Kugel
# Erweitere die Aufgabe auf drei Dimensionen: Berechne Volumen und Oberfläche einer Kugel mit Radius 5.
# Formeln: Volumen = 4/3 · PI · Radius³, Oberfläche = 4 · PI · Radius²

sieben_zwei_c_volumen = 4/3 * SIEBEN_ZWEI_PI * sieben_zwei_a_radius **3
sieben_zwei_c_oberflaeche = 4 * SIEBEN_ZWEI_PI * sieben_zwei_a_radius **2

print("sieben_zwei_c_volumen: ", sieben_zwei_c_volumen, "sieben_zwei_c_oberflaeche: ",sieben_zwei_c_oberflaeche)


# Mini-Übung 3: Zahlensysteme umrechnen
# Wandle die Dezimalzahl 42 in Binär-, Oktal- und Hexadezimaldarstellung um und gib alle vier Darstellungen aus.

sieben_drei_a_dezimal = 42
sieben_drei_a_bin = bin(sieben_drei_a_dezimal)
sieben_drei_a_oktal = oct(sieben_drei_a_dezimal)
sieben_drei_a_hex = hex(sieben_drei_a_dezimal)

print(sieben_drei_a_dezimal, sieben_drei_a_bin, sieben_drei_a_oktal, sieben_drei_a_hex)


# Mini-Übung 3b: Bitanzahl vergleichen
# Wandle die Dezimalzahlen 15 und 255 jeweils in ihre Binärdarstellung um und vergleiche, 
# wie viele Stellen (Bits) jede der beiden Zahlen benötigt.

sieben_drei_b_zahl_1_bin = bin(15)
sieben_drei_b_zahl_2_bin = bin(255)

sieben_drei_b_zahl_1_bin_laenge = len(sieben_drei_b_zahl_1_bin) -2 # -2 um den 0b präfix zu löschen
sieben_drei_b_zahl_2_bin_laenge = len(sieben_drei_b_zahl_2_bin) -2

print("sieben_drei_b_zahl_1_bin_laenge: ", sieben_drei_b_zahl_1_bin_laenge, "sieben_drei_b_zahl_2_bin_laenge: ",sieben_drei_b_zahl_2_bin_laenge)

# Mini-Übung 3c: Vom Hexadezimal-String zur Binärzahl
# In der Praxis bekommst du Hexadezimalwerte oft als reinen Text (String) – zum Beispiel den roten Farbanteil `"FF"` eines RGB-Farbcodes. 
# Wandle den String `"FF"` zunächst in eine Dezimalzahl um und anschließend die Dezimalzahl weiter in ihre Binärdarstellung.


sieben_drei_c_hexwert = "FF"
sieben_drei_c_hex_als_int = int(sieben_drei_c_hexwert,16) # base 16!
sieben_drei_c_hex_als_int_als_str =  bin(sieben_drei_c_hex_als_int)
print("sieben_drei_c_hexwert: ", sieben_drei_c_hexwert, "sieben_drei_c_hex_als_int: ", sieben_drei_c_hex_als_int, "sieben_drei_c_hex_als_int_als_str: ", sieben_drei_c_hex_als_int_als_str)