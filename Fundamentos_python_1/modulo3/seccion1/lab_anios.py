year = int(input("Introduce un año: "))

if year < 1582:
    print("No dentro del período del calendario gregoriano")
else:
    if year % 4 != 0:
        print("Año comun")
    elif year % 100 != 0:
        print("Año bisiesto")
    elif year % 400 != 0:
        print("Año comun")
    else:
        print("Año bisiesto")