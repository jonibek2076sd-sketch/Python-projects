money = float(input("Маблаги харид: "))
masofa = int(input("Масофаро ворид кунед: "))
Vip = input("Статусро ворид кунед: ")

if money >= 300 and Vip == "yes":
    print("Расонидан ройгон аст: ") 

elif money >= 500 and Vip == "yes":
    print(masofa * 5) 

elif masofa > 20:
    print("Расонидан даснорас аст! ")   

else:
    print("Расонидан 20 сомони аст! ")      



