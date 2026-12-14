money = float(input("Маблаги харид: "))
vip = input("Vip Хастед? (yes/no):  ")

if money > 500 or vip == "yes":
    discount =  money * 0.20
    print("Тахфиф 20% ")

else:
     discount =  money * 0.50
     print("Тахфиф 6% ")



        
