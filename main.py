print("Grado de eficiencia de un operador")
print("Desarrollador por Alejandra Saavedra")

try:
    defectuoso = int(input("Ingrese el número de tornillos defectuosos: "))

    producidos = int(input("Ingrese el número de tornillos producidos: "))

    if defectuoso >= 200 and producidos < 10000:
        print("Nivel de eficiencia: 5")
    elif defectuoso < 200 and producidos < 10000:
        print("Nivel de eficiencia: 6")
    elif defectuoso >= 200 and producidos > 10000:
        print("Nivel de eficiencia: 7")
    else:
        print("Nivel de eficiencia: 8")
except:
    print("Error: Ingrese un valor número >= 0")