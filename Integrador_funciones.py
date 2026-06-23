import csv

def cargar_paises_desde_csv(nombre_archivo):
    paises = []

    try:
        with open(nombre_archivo, "r", encoding="utf-8") as archivo:
            lector = csv.DictReader(archivo)

            for fila in lector:
                try:
                    pais = {
                        "nombre": fila["nombre"].strip(),
                        "poblacion": int(fila["poblacion"]),
                        "superficie": int(fila["superficie"]),
                        "continente": fila["continente"].strip()
                    }
                    paises.append(pais)

                except (ValueError, KeyError):
                    print("Error en una fila del archivo CSV. Registro omitido.")

    except FileNotFoundError:
        print("No se encontró el archivo CSV.")
    except Exception as error:
        print("Error al leer el archivo:", error)

    return paises


def mostrar_paises(lista):
    if len(lista) == 0:
        print("No hay países para mostrar.")
        return

    print("\n--- LISTA DE PAÍSES ---")
    for pais in lista:
        print(
            f"Nombre: {pais['nombre']} | "
            f"Población: {pais['poblacion']} | "
            f"Superficie: {pais['superficie']} km² | "
            f"Continente: {pais['continente']}"
        )


def validar_texto(mensaje):
    while True:
        dato = input(mensaje).strip()
        if dato != "":
            return dato
        print("El campo no puede estar vacío.")


def validar_entero(mensaje):
    while True:
        try:
            numero = int(input(mensaje))
            if numero > 0:
                return numero
            print("Debe ingresar un número mayor a cero.")
        except ValueError:
            print("Debe ingresar un número válido.")


def buscar_indice_pais(paises, nombre):
    for i in range(len(paises)):
        if paises[i]["nombre"].lower() == nombre.lower():
            return i
    return -1


def agregar_pais(paises):
    print("\n--- AGREGAR PAÍS ---")
    nombre = validar_texto("Nombre: ")

    if buscar_indice_pais(paises, nombre) != -1:
        print("Ese país ya existe.")
        return

    poblacion = validar_entero("Población: ")
    superficie = validar_entero("Superficie (km²): ")
    continente = validar_texto("Continente: ")

    pais = {
        "nombre": nombre,
        "poblacion": poblacion,
        "superficie": superficie,
        "continente": continente
    }
    paises.append(pais)
    print("País agregado correctamente.")


def actualizar_pais(paises):
    print("\n--- ACTUALIZAR PAÍS ---")
    nombre = validar_texto("Ingrese el nombre del país: ")
    indice = buscar_indice_pais(paises, nombre)

    if indice == -1:
        print("País no encontrado.")
        return

    nueva_poblacion = validar_entero("Nueva población: ")
    nueva_superficie = validar_entero("Nueva superficie: ")

    paises[indice]["poblacion"] = nueva_poblacion
    paises[indice]["superficie"] = nueva_superficie
    print("Datos actualizados correctamente.")


def buscar_pais(paises):
    print("\n--- BUSCAR PAÍS ---")
    texto = validar_texto("Ingrese nombre o parte del nombre: ").lower()
    encontrados = []

    for pais in paises:
        if texto in pais["nombre"].lower():
            encontrados.append(pais)

    if len(encontrados) == 0:
        print("No se encontraron resultados.")
    else:
        mostrar_paises(encontrados)


def filtrar_por_continente(paises):
    continente = validar_texto("Ingrese continente: ").lower()
    resultado = []

    for pais in paises:
        if pais["continente"].lower() == continente:
            resultado.append(pais)

    if len(resultado) == 0:
        print("No se encontraron países.")
    else:
        mostrar_paises(resultado)


def filtrar_por_poblacion(paises):
    minimo = validar_entero("Población mínima: ")
    maximo = validar_entero("Población máxima: ")
    resultado = []

    for pais in paises:
        if minimo <= pais["poblacion"] <= maximo:
            resultado.append(pais)

    if len(resultado) == 0:
        print("No se encontraron países.")
    else:
        mostrar_paises(resultado)


def filtrar_por_superficie(paises):
    minimo = validar_entero("Superficie mínima: ")
    maximo = validar_entero("Superficie máxima: ")
    resultado = []

    for pais in paises:
        if minimo <= pais["superficie"] <= maximo:
            resultado.append(pais)

    if len(resultado) == 0:
        print("No se encontraron países.")
    else:
        mostrar_paises(resultado)


def menu_filtros(paises):
    while True:
        print("\n--- FILTROS ---")
        print("1. Filtrar por continente")
        print("2. Filtrar por población")
        print("3. Filtrar por superficie")
        print("0. Volver")

        opcion = input("Opción: ")

        if opcion == "1":
            filtrar_por_continente(paises)
        elif opcion == "2":
            filtrar_por_poblacion(paises)
        elif opcion == "3":
            filtrar_por_superficie(paises)
        elif opcion == "0":
            break
        else:
            print("Opción inválida.")


def ordenar_paises(paises):
    print("\n--- ORDENAR PAÍSES ---")
    print("1. Nombre")
    print("2. Población")
    print("3. Superficie")

    opcion = input("Seleccione criterio: ")
    print("1. Ascendente")
    print("2. Descendente")

    orden = input("Seleccione orden: ")
    reverso = orden == "2"

    if opcion == "1":
        lista_ordenada = sorted(paises, key=lambda pais: pais["nombre"].lower(), reverse=reverso)
    elif opcion == "2":
        lista_ordenada = sorted(paises, key=lambda pais: pais["poblacion"], reverse=reverso)
    elif opcion == "3":
        lista_ordenada = sorted(paises, key=lambda pais: pais["superficie"], reverse=reverso)
    else:
        print("Opción inválida.")
        return

    mostrar_paises(lista_ordenada)


def mostrar_estadisticas(paises):
    if len(paises) == 0:
        print("No hay datos cargados.")
        return

    mayor_poblacion = max(paises, key=lambda pais: pais["poblacion"])
    menor_poblacion = min(paises, key=lambda pais: pais["poblacion"])

    suma_poblacion = 0
    suma_superficie = 0
    continentes = {}

    for pais in paises:
        suma_poblacion += pais["poblacion"]
        suma_superficie += pais["superficie"]
        continente = pais["continente"]

        if continente in continentes:
            continentes[continente] += 1
        else:
            continentes[continente] = 1

    promedio_poblacion = suma_poblacion / len(paises)
    promedio_superficie = suma_superficie / len(paises)

    print("\n--- ESTADÍSTICAS ---")
    print(f"País con mayor población: {mayor_poblacion['nombre']} ({mayor_poblacion['poblacion']})")
    print(f"País con menor población: {menor_poblacion['nombre']} ({menor_poblacion['poblacion']})")
    print(f"Promedio de población: {promedio_poblacion:.2f}")
    print(f"Promedio de superficie: {promedio_superficie:.2f}")
    print("\nCantidad de países por continente:")
    for continente, cantidad in continentes.items():
        print(f"{continente}: {cantidad}")


def menu():
    nombre_archivo_base = "Datos_Paises.csv"
    paises = cargar_paises_desde_csv(nombre_archivo_base)

    while True:
        print("\n===== GESTIÓN DE PAÍSES =====")
        print("1. Mostrar países")
        print("2. Agregar país")
        print("3. Actualizar país")
        print("4. Buscar país")
        print("5. Filtrar países")
        print("6. Ordenar países")
        print("7. Mostrar estadísticas")
        print("0. Salir")

        opcion = input("Seleccione una opción: ")

        if opcion == "1":
            mostrar_paises(paises)
        elif opcion == "2":
            agregar_pais(paises)
        elif opcion == "3":
            actualizar_pais(paises)
        elif opcion == "4":
            buscar_pais(paises)
        elif opcion == "5":
            menu_filtros(paises)
        elif opcion == "6":
            ordenar_paises(paises)
        elif opcion == "7":
            mostrar_estadisticas(paises)
        elif opcion == "0":
            print("Programa finalizado.")
            break
        else:
            print("Opción inválida.")

