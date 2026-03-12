while True:
    try:
        num = int(input("dame un numero :"))
        inverso = 1/ num
        break
    except ValueError:
        print("porfavor introduce un numero entero")
    except ZeroDivisionError:
        print("el cero no es opçion")

print(f"el inverso de {num} es {inverso}")
