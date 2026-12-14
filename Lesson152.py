balance = float(input("Баланс! "))
amount = float(input("Маблаги гирифтани пул! "))
card = input("Холати карт: (active/bloced)")

if amount <= 0:
    print("Маблаг нодуруст! ")

elif card == "active" and balance >= amount:
   print("Гирифтани пул ичозат дода шуд")
   balance = balance - amount
   print("Баланс бокимонда: ", balance)

else:
    print("Амалиёт рад карда шуд! ")   





