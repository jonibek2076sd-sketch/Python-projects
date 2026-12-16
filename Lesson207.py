i = 1
summa = 0

while i <= 10:
    number = int(input("Ададаро ворид кунед: "))

    if number < 0:
        continue

    summa += number 
    i += 1

    print("Чамъ:", summa)



