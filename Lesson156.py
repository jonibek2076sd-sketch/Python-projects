age = int(input("Синну сол: "))
salary = float(input("Маоши мохона: "))
credit = input("Тарихи карзи (good/bad): ")
job = input("Чойи кор доред? (yes/no): ")

if age >= 21 and age <= 60 and salary >= 3000 and credit == "good" and job == "yes":
    print("Карз тасдик шуд! ")

elif salary >= 5000 and credit == "good":
    print("Санчиши иловаги! ")

else:
    print("Карз рад карда шуд! ")     

    




