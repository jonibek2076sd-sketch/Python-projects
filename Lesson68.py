password = input("Паролро ворид кунед: ")

if password.isalpha():
    print("Парол танҳо аз ҳарфҳо иборат аст.")

elif password.isdigit():
    print("Парол танҳо аз рақамҳо иборат аст.")

elif password.isalnum():
    print("Парол аз ҳарфҳо ва рақамҳо иборат аст.")

else:
    print("Парол дорои аломатҳои махсус ё фосила мебошад.")






