from datetime import date, datetime

from hotel import Hotel
from habitacion_sencilla import HabitacionSencilla
from habitacion_doble import HabitacionDoble
from suite import Suite

from cliente_habitual import ClienteHabitual
from cliente_esporadico import ClienteEsporadico

from reserva import Reserva



habitaciones = [
    HabitacionSencilla(
        101,
        100000,
        "habitacion_sencilla_101.jpg",
        True
    ),

    HabitacionSencilla(
        102,
        90000,
        "habitacion_sencilla_102.jpg",
        False
    ),

    HabitacionDoble(
        201,
        150000,
        "habitacion_doble_201.jpg",
        True
    ),

    HabitacionDoble(
        202,
        140000,
        "habitacion_doble_202.jpg",
        False
    ),

    Suite(
        301,
        250000,
        "suite_301.jpg",
        True,
        True,
        True
    )
]


hotel = Hotel(
    "Hotel Ejemplo",
    4,
    habitaciones
)



reservas = []



descuentoHabitual = 0.10




def obtenerTipo(habitacion):

    if isinstance(habitacion, HabitacionSencilla):
        return "sencilla"

    if isinstance(habitacion, HabitacionDoble):
        return "doble"

    if isinstance(habitacion, Suite):
        return "suite"




def mostrarDisponibles(tipo):

    print("\nHabitaciones disponibles:")

    for habitacion in hotel.habitaciones:

        if obtenerTipo(habitacion) == tipo:

            disponible = True

            for reserva in reservas:

                if reserva.habitacion.numero == habitacion.numero:
                    disponible = False

            if disponible:

                print(
                    "Habitación",
                    habitacion.numero,
                    "- Precio: $",
                    habitacion.precio
                )




def consultarPrecio(tipo):

    print("\nPrecios:")

    for habitacion in hotel.habitaciones:

        if obtenerTipo(habitacion) == tipo:

            print(
                "Habitación",
                habitacion.numero,
                "- Precio: $",
                habitacion.consultarPrecio()
            )




def consultarDescuento():

    cliente = ClienteHabitual(
        "",
        "",
        "",
        descuentoHabitual
    )

    print(
        "\nDescuento para clientes habituales:",
        cliente.calcularDescuento() * 100,
        "%"
    )



def reservarHabitacion():

    numero = int(
        input("\nIngrese el número de habitación: ")
    )

    habitacionEncontrada = None

    for habitacion in hotel.habitaciones:

        if habitacion.numero == numero:
            habitacionEncontrada = habitacion

    if habitacionEncontrada is None:

        print("La habitación no existe.")
        return




    for reserva in reservas:

        if reserva.habitacion.numero == numero:

            print("La habitación no está disponible.")
            return




    nombre = input("Nombre del cliente: ")
    direccion = input("Dirección: ")
    telefono = input("Teléfono: ")


    print("\nTipo de cliente:")
    print("1. Habitual")
    print("2. Esporádico")

    tipoCliente = input("Seleccione una opción: ")


    if tipoCliente == "1":

        cliente = ClienteHabitual(
            nombre,
            direccion,
            telefono,
            descuentoHabitual
        )

    else:

        cliente = ClienteEsporadico(
            nombre,
            direccion,
            telefono
        )




    fechaTexto = input(
    "Fecha de entrada (AAAA-MM-DD): "
)

    fechaEntrada = date.fromisoformat(fechaTexto)

    numeroDias = int(
        input("Número de días: ")
    )


    reserva = Reserva(
        fechaEntrada,
        numeroDias,
        cliente,
        habitacionEncontrada
    )


    reservas.append(reserva)


    print("\nReserva realizada correctamente.")
    print(
        "Habitación:",
        habitacionEncontrada.numero
    )

    print(
        "Cliente:",
        cliente.nombre
    )

    print(
        "Fecha de entrada:",
        reserva.fechaEntrada
    )

    print(
        "Fecha de salida:",
        reserva.calcularFechaSalida()
    )



# CAMBIAR PRECIO


def cambiarPrecio(tipo):

    nuevoPrecio = float(
        input("Ingrese el nuevo precio: ")
    )

    for habitacion in hotel.habitaciones:

        if obtenerTipo(habitacion) == tipo:

            habitacion.precio = nuevoPrecio


    print("Precio actualizado correctamente.")



# MENÚ PRINCIPAL


while True:

    print("\n==============================")
    print("       GESTIÓN HOTELERA")
    print("==============================")

    print("1. Ver habitaciones disponibles")
    print("2. Consultar precio")
    print("3. Consultar descuento")
    print("4. Reservar habitación")
    print("5. Cambiar precio")
    print("6. Salir")

    print("==============================")


    opcion = input(
        "Seleccione una opción: "
    )


    # 1. Habitaciones disponibles

    if opcion == "1":

        tipo = input(
            "Tipo de habitación "
            "(sencilla/doble/suite): "
        ).lower()

        mostrarDisponibles(tipo)


    # 2. Precio

    elif opcion == "2":

        tipo = input(
            "Tipo de habitación "
            "(sencilla/doble/suite): "
        ).lower()

        consultarPrecio(tipo)


    # 3. Descuento

    elif opcion == "3":

        consultarDescuento()


    # 4. Reservar

    elif opcion == "4":

        reservarHabitacion()


    # 5. Cambiar precio

    elif opcion == "5":

        tipo = input(
            "Tipo de habitación "
            "(sencilla/doble/suite): "
        ).lower()

        cambiarPrecio(tipo)


    # 6. Salir

    elif opcion == "6":

        print("Programa finalizado.")
        break


    else:

        print("Opción no válida.")