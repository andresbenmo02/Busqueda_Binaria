lista_numeros = [2, 3, 5, 8, 31, 42, 73, 96, 103, 199, 301]

def resultado (posicion, numero):
    if posicion != -1:
        print(f"El numero {numero} esta disponible en la posicion {posicion}")
    else:
        print(f"El numero {numero} no esta disponible")

def busqueda_binaria(numero, lista):
    izquierda = 0
    derecha = len(lista) - 1

    while izquierda <= derecha:
        medio = (izquierda + derecha) // 2

        if lista[medio] == numero:
            return medio
        elif numero < lista[medio]:
            derecha = medio - 1
        else:
            izquierda = medio + 1

    return -1 

def main():
    opcion = ""

    while opcion != "salir":
        opcion = input("Deseas buscar un numero? (si / salir): ").strip().lower()

        if opcion == "si":
            try:
                numero = int(input("Ingresa el numero a buscar: "))
                posicion = busqueda_binaria(numero, lista_numeros)
                resultado(posicion, numero)
            except:
                print("Ingresa un numero valido")

        elif opcion != "salir":
            print("Opcion no valida")

main()
    