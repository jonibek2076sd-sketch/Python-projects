phone =  input("Раками телефонро ворид кунед: ")

if len(phone) == 9:

    if phone.startswith("9"):
        print("Раками телефон дуруст аст! ") 
        
    else:
        print("Ракам бо 9 сар намешвад! ")

else:
    print("Ракам бояд 9 дощта бошад! ")
    

