print("Zahl 1 eingeben und mit Enter bestätigen: ")
zahl_1 = input()

print("Operator eingeben (+, -, *, /) und mit Enter bestätigen: ")
operator = input()

print("Zahl 2 eingeben und mit Enter bestätigen: ")
zahl_2 = input()


print("Eingabe: ", zahl_1, operator, zahl_2)
print("Ergebnis: ", eval(str(zahl_1) +   str(operator) +  str(zahl_2)))