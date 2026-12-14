price = float(input("Нархи махсулот: "))
quantity = int(input("Микдори махсулот ")) 

total = price * quantity

if total  > 500: 
    if total > 1000:
        discount = total * 0.20
        print("Тахфиф 20%") 

    else:
        discount = total * 0.10
        print("Тахфиф 10%")






