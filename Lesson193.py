numbers = []
count = 0

while count < 10:
    number = int(input("Ракамро ворид кунед: "))
    count += 1 

    if number < 0:
        continue
    numbers.append(number)

print("Ракамхои мусбат: ")
print(numbers)



