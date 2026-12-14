balance = int(input("Бакия хисоб: "))
amount =  int(input("Маблаги гирифтани пулро ворид кунед: "))

if amount <= balance:
    if amount % 10 == 0:
        print("Амалиёт муваффак шуд! ")
        print("Пули гирифта шуда: ", amount)
        print("Бакияи нав:", balance - amount)

    else:
        print("Маблаг бояд ба 10 таксим шавад ")

else:
    print("Дар мабалаг кофи нест ")





