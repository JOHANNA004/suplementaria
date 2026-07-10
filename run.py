# =========================================================
# Sistema de Inscripcion para Talleres Culturales
# Casa de la Juventud
# =========================================================

# Lista de talleres disponibles
talleres = ["Pintura", "Danza Moderna", "Teatro", "Guitarra"]

# Cupos disponibles por cada taller (misma posicion que la lista talleres)
cupos = [12, 15, 8, 10]

# Listas separadas para guardar los datos de cada inscripcion
# (usamos 3 listas relacionadas por posicion, en vez de una estructura
# mas avanzada, porque asi lo vimos en clase)
lista_nombres = []
lista_apellidos = []
lista_talleres_inscritos = []


# Funcion dada por el profesor
def obtener_nombre():
    # Pedimos el dato al usuario y quitamos espacios en blanco
    # al inicio y al final con strip(), para evitar que se guarde
    # un nombre vacio o con espacios de mas.
    nombre = input("Ingrese nombre: ").strip()
    if nombre:
        # Si el nombre no esta vacio, lo devolvemos
        return nombre
    else:
        # Si el usuario no escribio nada, mostramos un mensaje
        # y volvemos a llamar a la misma funcion para que la
        # persona intente escribir el nombre otra vez
        print("El nombre no puede estar vacio.")
        return obtener_nombre()


def obtener_apellido():
    # Es igual que la funcion de arriba pero para el apellido
    apellido = input("Ingrese apellido: ").strip()
    if apellido:
        return apellido
    else:
        print("El apellido no puede estar vacio.")
        return obtener_apellido()


def mostrar_talleres():
    # Recorremos la lista de talleres con un while y un contador
    # para mostrar el numero de cada uno junto con sus cupos
    print("")
    print("--- Talleres disponibles ---")
    i = 0
    while i < len(talleres):
        numero = i + 1
        print(str(numero) + ". " + talleres[i] + " - Cupos: " + str(cupos[i]))
        i = i + 1
    print("-----------------------------")


def seleccionar_taller():
    # Mostramos los talleres y pedimos que elijan uno valido
    mostrar_talleres()
    opcion_valida = False
    while opcion_valida == False:
        opcion = input("Seleccione el numero del taller: ")
        if opcion.isdigit():
            opcion = int(opcion)
            if opcion >= 1 and opcion <= len(talleres):
                opcion_valida = True
            else:
                print("Opcion invalida. Intente nuevamente.")
        else:
            print("Debe ingresar un numero.")
    # Restamos 1 porque las listas empiezan en la posicion 0
    return opcion - 1


def inscribir_participante():
    print("")
    print("=== Inscripcion a taller ===")
    nombre = obtener_nombre()
    apellido = obtener_apellido()

    indice_taller = seleccionar_taller()

    # Revisamos si todavia hay cupos en el taller elegido
    if cupos[indice_taller] > 0:
        # Bajamos un cupo porque se ocupo un lugar
        cupos[indice_taller] = cupos[indice_taller] - 1

        # Guardamos los datos en las 3 listas, en la misma posicion
        lista_nombres.append(nombre)
        lista_apellidos.append(apellido)
        lista_talleres_inscritos.append(talleres[indice_taller])

        print("")
        print("Inscripcion confirmada: " + nombre + " " + apellido +
              " en el taller de " + talleres[indice_taller])
    else:
        print("")
        print("Lo sentimos, no hay cupos disponibles en " +
              talleres[indice_taller])


def ver_inscripciones():
    print("")
    print("--- Inscripciones registradas ---")
    if len(lista_nombres) == 0:
        print("Aun no hay inscripciones registradas.")
    else:
        i = 0
        while i < len(lista_nombres):
            numero = i + 1
            print(str(numero) + ". " + lista_nombres[i] + " " +
                  lista_apellidos[i] + " - Taller: " +
                  lista_talleres_inscritos[i])
            i = i + 1
    print("----------------------------------")


def mostrar_menu():
    print("")
    print("===== MENU - CASA DE LA JUVENTUD =====")
    print("1. Inscribirse en un taller")
    print("2. Ver inscripciones")
    print("3. Salir del sistema")
    print("=======================================")


def main():
    # El programa se repite hasta que el usuario elija salir
    continuar = True
    while continuar == True:
        mostrar_menu()
        opcion = input("Seleccione una opcion: ")
        opcion = opcion.strip()

        if opcion == "1":
            inscribir_participante()
        elif opcion == "2":
            ver_inscripciones()
        elif opcion == "3":
            print("")
            print("Gracias por usar el sistema. Hasta pronto!")
            continuar = False
        else:
            print("Opcion no valida. Intente nuevamente.")


# Aqui empieza a correr el programa
main()