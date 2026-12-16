secret_number = 8

while True:
    number = int(input("Ракамро тахмин кунед: "))

    if number < secret_number:
        print("Раками калонтарро ворид кунед")

    elif number >  secret_number:
        print("Раками хурдтарро ворид кунед") 

    else:
        print("Офарин! Шумо голиб омадед! ")
        break





