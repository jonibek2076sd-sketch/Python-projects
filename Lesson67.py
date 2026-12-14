full_name = input("Ному насаби худро ворид кунед: ")

if full_name.replace(" ", "").isalpha():
    words = full_name.split()

    print("Номи шумо дуруст аст:")
    for word in words:
        print(word)
else:
    print("Хато! Танҳо ҳарфҳоро ворид кунед.")




