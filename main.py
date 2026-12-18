# ==========================================================
# CineMax - Sistema de Reservas (versión para principiantes)
# ==========================================================

# ---------- DATOS ----------
FILAS = ["A", "B", "C", "D", "E"]   # 5 filas
NUM_COLUMNAS = 6                    # 6 columnas
TOTAL_ASIENTOS = len(FILAS) * NUM_COLUMNAS   # 30

cartelera = {
    "Lunes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "2:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "4:30 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 3, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "5:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 5, "horario": "8:00 pm", "formato": "CXC"},
    ],
    "Martes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "5:00 pm", "formato": "4DX"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 1, "horario": "7:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 5, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "El Final", "sala": 4, "horario": "9:00 pm", "formato": "Normal"},
    ],
    "Miércoles": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "2:30 pm", "formato": "CXC"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "7:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 2, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "8:30 pm", "formato": "4DX"},
    ],
    "Jueves": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 2, "horario": "6:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 3, "horario": "3:30 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 4, "horario": "8:00 pm", "formato": "Normal"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "2:00 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 5, "horario": "5:30 pm", "formato": "CXC"},
    ],
    "Viernes": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 5, "horario": "4:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 4, "horario": "7:00 pm", "formato": "3D"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 1, "horario": "5:30 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 3, "horario": "9:00 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 2, "horario": "2:30 pm", "formato": "4DX"},
    ],
    "Sábado": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 1, "horario": "3:00 pm", "formato": "Normal"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 2, "horario": "6:00 pm", "formato": "4DX"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 5, "horario": "8:30 pm", "formato": "3D"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 4, "horario": "4:30 pm", "formato": "Normal"},
        {"pelicula": "El Final", "sala": 3, "horario": "7:30 pm", "formato": "CXC"},
    ],
    "Domingo": [
        {"pelicula": "Resident Evil: Noche Cero", "sala": 3, "horario": "2:30 pm", "formato": "3D"},
        {"pelicula": "Avengers: Endgame (reestreno)", "sala": 5, "horario": "5:00 pm", "formato": "Normal"},
        {"pelicula": "Los Juegos del Hambre: Sinsajo Pt. 2", "sala": 2, "horario": "7:00 pm", "formato": "CXC"},
        {"pelicula": "Rápido y Furioso (reestreno)", "sala": 1, "horario": "8:30 pm", "formato": "4DX"},
        {"pelicula": "El Final", "sala": 4, "horario": "4:00 pm", "formato": "Normal"},
    ],
}

# Dias validos
dias_validos = {
    "lunes": "Lunes",
    "martes": "Martes",
    "miercoles": "Miércoles",
    "miércoles": "Miércoles",
    "jueves": "Jueves",
    "viernes": "Viernes",
    "sabado": "Sábado",
    "sábado": "Sábado",
    "domingo": "Domingo",
}

# Cada función (día + sala) 
# "." = libre, "X" = ocupado
asientos = {}
for dia in cartelera:
    for funcion in cartelera[dia]:
        clave = dia + "-" + str(funcion["sala"])      # ejemplo: "Lunes-1"
        matriz = []
        for i in range(len(FILAS)):
            matriz.append(["."] * NUM_COLUMNAS)
        asientos[clave] = matriz

# tabla de reservas
reservas = {}   


def pedir_dia():
    """Pide un día y lo devuelve bien escrito. Devuelve None si el usuario presiona Enter."""
    while True:
        texto = input("Ingrese el día (Lunes a Domingo) o Enter para volver: ").strip().lower()
        if texto == "":
            return None
        if texto in dias_validos:
            return dias_validos[texto]
        print("Día inválido. Intente de nuevo.")


def mostrar_cartelera(dia):
    print("\n--- Cartelera del", dia, "---")
    for f in cartelera[dia]:
        print("Sala", f["sala"], "|", f["horario"], "|", f["formato"], "|", f["pelicula"])


def buscar_funcion(dia, sala, horario):
    """Busca la función. Devuelve el diccionario o None si no existe."""
    horario = horario.replace(" ", "").lower()      # "2:00 PM" -> "2:00pm"
    for f in cartelera[dia]:
        horario_f = f["horario"].replace(" ", "").lower()
        if f["sala"] == sala and horario_f == horario:
            return f
    return None


def pedir_funcion():
    """Pide día, sala y horario. Devuelve (dia, funcion) o None si cancela."""
    dia = pedir_dia()
    if dia is None:
        return None
    mostrar_cartelera(dia)
    print()

    while True:
        texto_sala = input("Sala (1-5) o Enter para volver: ").strip()
        if texto_sala == "":
            return None
        if not texto_sala.isdigit():
            print("Escriba un número del 1 al 5.")
            continue
        sala = int(texto_sala)

        horario = input("Horario (ejemplo 6:00 pm): ").strip()
        funcion = buscar_funcion(dia, sala, horario)
        if funcion is None:
            print("No hay una función en esa sala a ese horario. Intente de nuevo.")
        else:
            return dia, funcion


def mostrar_asientos(dia, funcion):
    clave = dia + "-" + str(funcion["sala"])
    matriz = asientos[clave]

    print("\n" + funcion["pelicula"], "| Formato:", funcion["formato"])
    print(dia, funcion["horario"], "| Sala", funcion["sala"])
    print("\n      PANTALLA")

    # Columnas
    linea = "   "
    for c in range(1, NUM_COLUMNAS + 1):
        linea = linea + " " + str(c)
    print(linea)

    # Filas
    for i in range(len(FILAS)):
        linea = " " + FILAS[i] + " "
        for asiento in matriz[i]:
            linea = linea + " " + asiento
        print(linea)
    print("\n. = Libre   X = Ocupado")


def pedir_asiento():
    """Pide un asiento como C3. Devuelve (fila, columna) o None si el usuario presiona Enter."""
    while True:
        texto = input("Asiento (ejemplo C3) o Enter para volver: ").strip().upper()
        if texto == "":
            return None
        if len(texto) >= 2 and texto[1:].isdigit():
            letra = texto[0]
            numero = int(texto[1:])
            if letra in FILAS and 1 <= numero <= NUM_COLUMNAS:
                fila = FILAS.index(letra)
                columna = numero - 1
                return fila, columna
        print("Asiento inválido. Use filas A-E y columnas 1-6 (ejemplo: B4).")


# ---------- OPCIONES DEL MENÚ ----------
def ver_cartelera():
    dia = pedir_dia()
    if dia is not None:
        mostrar_cartelera(dia)


def ver_asientos():
    resultado = pedir_funcion()
    if resultado is not None:
        dia, funcion = resultado
        mostrar_asientos(dia, funcion)


def reservar():
    resultado = pedir_funcion()
    if resultado is None:
        return
    dia, funcion = resultado
    mostrar_asientos(dia, funcion)

    asiento = pedir_asiento()
    if asiento is None:
        return
    fila, columna = asiento
    nombre_asiento = FILAS[fila] + str(columna + 1)
    clave = dia + "-" + str(funcion["sala"])

    if asientos[clave][fila][columna] == "X":
        print("Ese asiento ya está ocupado.")
        return

    nombre = input("Nombre de quien reserva: ").strip()
    if nombre == "":
        nombre = "Anónimo"

    asientos[clave][fila][columna] = "X"
    reservas[clave + "-" + nombre_asiento] = nombre

    print("\n¡Reserva confirmada!")
    print("Nombre:", nombre)
    print("Película:", funcion["pelicula"], "(" + funcion["formato"] + ")")
    print(dia, funcion["horario"], "| Sala", funcion["sala"], "| Asiento", nombre_asiento)


def cancelar():
    resultado = pedir_funcion()
    if resultado is None:
        return
    dia, funcion = resultado
    mostrar_asientos(dia, funcion)

    asiento = pedir_asiento()
    if asiento is None:
        return
    fila, columna = asiento
    nombre_asiento = FILAS[fila] + str(columna + 1)
    clave = dia + "-" + str(funcion["sala"])

    if asientos[clave][fila][columna] != "X":
        print("Ese asiento no está reservado, no hay nada que cancelar.")
        return

    asientos[clave][fila][columna] = "."
    reservas.pop(clave + "-" + nombre_asiento, None)
    print("Reserva del asiento", nombre_asiento, "cancelada correctamente.")


def ver_disponibilidad():
    dia = pedir_dia()
    if dia is None:
        return

    print("\n--- Disponibilidad del", dia, "---")
    for f in cartelera[dia]:
        clave = dia + "-" + str(f["sala"])
        ocupados = 0
        for fila in asientos[clave]:
            for asiento in fila:
                if asiento == "X":
                    ocupados = ocupados + 1
        libres = TOTAL_ASIENTOS - ocupados
        porcentaje = ocupados / TOTAL_ASIENTOS * 100

        print("Sala", f["sala"], "|", f["horario"], "|", f["formato"], "|", f["pelicula"])
        print("   Libres:", libres, "| Ocupados:", ocupados, "| Ocupación:", round(porcentaje, 1), "%")


# ---------- PROGRAMA PRINCIPAL ----------
def mostrar_menu():
    print("\n===== CineMax - Sistema de Reservas =====")
    print("1. Ver cartelera de un día")
    print("2. Mostrar asientos de una función")
    print("3. Reservar asiento")
    print("4. Cancelar reserva")
    print("5. Ver disponibilidad")
    print("6. Salir")


def main():
    while True:
        mostrar_menu()
        opcion = input("Seleccione una opción: ").strip()

        if opcion == "1":
            ver_cartelera()
        elif opcion == "2":
            ver_asientos()
        elif opcion == "3":
            reservar()
        elif opcion == "4":
            cancelar()
        elif opcion == "5":
            ver_disponibilidad()
        elif opcion == "6":
            print("¡Gracias por usar CineMax! Hasta pronto.")
            break
        else:
            print("Opción inválida. Elija un número del 1 al 6.")


main()