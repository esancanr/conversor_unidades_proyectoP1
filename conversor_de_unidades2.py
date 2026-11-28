print("\n--- CONVERSOR DE UNIDADES ---")
print("1. Convertir entre Celsius, Fahrenheit y Kelvin")
print("2. Convertir entre metros, kilómetros, pies y millas")
print("3. Convertir entre kilogramos, libras y onzas")

opcion = input("Seleccione una opción: ")

if opcion == "1":
    print("\n--- CONVERSOR DE TEMPERATURA ---")
    print("1. Celsius a Fahrenheit")
    print("2. Celsius a Kelvin")
    print("3. Fahrenheit a Celsius")
    print("4. Fahrenheit a Kelvin")
    print("5. Kelvin a Fahrenheit")
    print("6. Kelvin a Celsius")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        celsius = float(input("Ingrese la temperatura en Celsius: "))
        fahrenheit = (celsius * 9/5) + 32
        print(f"{celsius} °C -> {fahrenheit:.4f} °F")


    elif opcion == "2":
        celsius = float(input("Ingrese la temperatura en Celsius: "))
        kelvin = celsius + 273.15
        print(f"{celsius} °C -> {kelvin:.4f} K")

    elif opcion == "3":
        Fahrenheit = float(input("Ingrese la temperatura en Fahrenheit: "))
        celsius = (Fahrenheit - 32) * 5/9
        print(f"{Fahrenheit} °F -> {celsius:.4f} °C")

    elif opcion == "4":
        Fahrenheit = float(input("Ingrese la temperatura en Fahrenheit: "))
        kelvin = (Fahrenheit - 32) * 5/9 + 273.15
        print(f"{Fahrenheit} °F -> {kelvin:.4f} K")

    elif opcion == "5":
        kelvin = float(input("Ingrese la temperatura en Kelvin: "))
        fahrenheit = (kelvin - 273.15) * 9/5 + 32
        print(f"{kelvin} K -> {fahrenheit:.4f} °F")

    elif opcion == "6":
        kelvin = float(input("Ingrese la temperatura en Kelvin: "))
        celsius = kelvin - 273.15
        print(f"{kelvin} K -> {celsius:.4f} °C")

    else:
        print("Opción no válida. Intente nuevamente.")

elif opcion == "2":
    print("\n--- CONVERSOR DE LONGITUD ---")
    print("1. Metros a Kilómetros")
    print("2. Metros a Pies")
    print("3. Metros a Millas")
    print("4. Kilómetros a Metros")
    print("5. Kilómetros a Pies")
    print("6. Kilómetros a Millas")
    print("7. Pies a Metros")
    print("8. Pies a Kilómetros")
    print("9. Pies a Millas")
    print("10. Millas a Metros")
    print("11. Millas a Kilómetros")
    print("12. Millas a Pies")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        metros = float(input("Ingrese la longitud en metros: "))
        kilometros = metros / 1000
        print(f" {metros} m -> {kilometros:.4f} km")

    elif opcion == "2":
        metros = float(input("Ingrese la longitud en metros: "))
        pies = metros * 3.28084
        print(f"{metros} m -> {pies:.4f} ft")

    elif opcion == "3":
        metros = float(input("Ingrese la longitud en metros: "))
        millas = metros * 0.000621371
        print(f"{metros} m -> {millas:.4f} mi")

    elif opcion == "4":
        Kilometros = float(input("Ingrese la longitud en kilómetros: "))
        metros = Kilometros * 1000
        print(f"{Kilometros} km -> {metros:.4f} m")

    elif opcion == "5":
        Kilometros = float(input("Ingrese la longitud en kilómetros: "))
        pies = Kilometros * 3280.84
        print(f"{Kilometros} km -> {pies:.4f} ft")

    elif opcion == "6":
        Kilometros = float(input("Ingrese la longitud en kilómetros: "))
        millas = Kilometros * 0.621371
        print(f"{Kilometros} km -> {millas:.4f} mi")

    elif opcion == "7":
        pies = float(input("Ingrese la longitud en pies: "))
        metros = pies / 3.28084
        print(f"{pies} ft -> {metros:.4f} m")

    elif opcion == "8":
        pies = float(input("Ingrese la longitud en pies: "))
        kilometros = pies / 3280.84
        print(f"{pies} ft -> {kilometros:.4f} km")

    elif opcion == "9":
        pies = float(input("Ingrese la longitud en pies: "))
        millas = pies * 0.000189394
        print(f"{pies} ft -> {millas:.4f} mi")

    elif opcion == "10":
        millas = float(input("Ingrese la longitud en millas: "))
        metros = millas / 0.000621371
        print(f"{millas} mi -> {metros:.4f} m")

    elif opcion == "11":
        millas = float(input("Ingrese la longitud en millas: "))
        kilometros = millas / 0.621371
        print(f"{millas} mi -> {kilometros:.4f} km")

    elif opcion == "12":
        millas = float(input("Ingrese la longitud en millas: "))
        pies = millas / 0.000189394
        print(f"{millas} mi -> {pies:.4f} ft")

    else:
        print("Opción no válida. Intente nuevamente.")

elif opcion == "3":
    print("\n--- CONVERSOR DE MASA ---")
    print("1. Kilogramos a Libras")
    print("2. Kilogramos a Onzas")
    print("3. Libras a Kilogramos")
    print("4. Libras a Onzas")
    print("5. Onzas a Kilogramos")
    print("6. Onzas a Libras")

    opcion = input("Seleccione una opción: ")

    if opcion == "1":
        kilogramos = float(input("Ingrese la masa en kilogramos: "))
        libras = kilogramos * 2.20462
        print(f"{kilogramos} kg -> {libras:.4f} lb")

    elif opcion == "2":
        kilogramos = float(input("Ingrese la masa en kilogramos: "))
        onzas = kilogramos * 35.274
        print(f"{kilogramos} kg -> {onzas:.4f} oz")

    elif opcion == "3":
        libras = float(input("Ingrese la masa en libras: "))
        kilogramos = libras / 2.20462
        print(f"{libras} lb -> {kilogramos:.4f} kg")

    elif opcion == "4":
        libras = float(input("Ingrese la masa en libras: "))
        onzas = libras * 16
        print(f"{libras} lb -> {onzas:.4f} oz")

    elif opcion == "5":
        onzas = float(input("Ingrese la masa en onzas: "))
        kilogramos = onzas / 35.274
        print(f"{onzas} oz -> {kilogramos:.4f} kg")

    elif opcion == "6":
        onzas = float(input("Ingrese la masa en onzas: "))
        libras = onzas / 16
        print(f"{onzas} oz -> {libras:.4f} lb")

    else:
        print("Opción no válida. Intente nuevamente.")

else:
    print("Opción no válida. Intente nuevamente.")
