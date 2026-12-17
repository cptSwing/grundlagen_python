### Grenzstelle/Start (Abgerundetes Rechteck) und 1. Ein/Ausgabe (Parallelogramm)
while True:
    print("Zahl 1 (integer) eingeben und mit Enter bestätigen: ")
    input_zahl_1 = input()
    try:    # input validation
        float_zahl_1 = float(input_zahl_1)
        break
    except ValueError:
        print("Eingabe muss eine Zahl sein --> neuer Versuch") # loop geht nach print() in nächste iteration


while True:
    print("Operator eingeben (+, -, *, /) und mit Enter bestätigen: ")
    input_operator = input()
    # input validation
    if(not (input_operator == "+" or input_operator == "-" or input_operator == "*" or input_operator == "/") ):
        print("Eingabe ungültig (Operator muss + oder - oder * oder / sein) --> neuer Versuch") # loop geht nach print() in nächste iteration
    else:
        break


while True:
    print("Zahl 2 (integer) eingeben und mit Enter bestätigen: ")
    input_zahl_2 = input()
    try:    # input validation
        float_zahl_2 = float(input_zahl_2)
        break
    except ValueError:
        print("Eingabe muss eine Zahl sein --> neuer Versuch") # loop geht nach print() in nächste iteration


### Entscheidung (Raute)

if(input_operator == "/" and float_zahl_2 == 0):
    # Ausgabe links (Parallelogramm) und Grenzstelle/Ende links
    print("Division durch 0 ist nicht möglich, Taschenrechner beendet")
else:    
    # Operation / Verarbeitung (Rechteck)
    match input_operator:
        case "+":
            print(f"{input_zahl_1} + {input_zahl_2} = {str(float_zahl_1 + float_zahl_2).removesuffix(".0")}")
        case "-":
            print(f"{input_zahl_1} - {input_zahl_2} = {str(float_zahl_1 - float_zahl_2).removesuffix(".0")}")
        case "*":
            print(f"{input_zahl_1} * {input_zahl_2} = {str(float_zahl_1 * float_zahl_2).removesuffix(".0")}")
        case "/":
            print(f"{input_zahl_1} / {input_zahl_2} = {str(float_zahl_1 / float_zahl_2).removesuffix(".0")}")
        # case _: # _ is default fallthrough
            # print("Eingabe ungültig (Operator muss + oder - oder * oder / sein)")   


# Berechnungen direkt im f-String
a, b = 7, 3
print(f"{a} + {b} = {a + b}")
print(f"{a} ** {b} = {a ** b}")


a =7
b =6
print(a + b)
 

# Funktionsaufrufe im f-String
text = "hallo welt"
print(f"Gross: {text.upper()}")
print(f"Laenge: {len(text)} Zeichen")

# type() im f-String
wert = 3.14
print(f"Wert: {wert} | Typ: {type(wert)}")
