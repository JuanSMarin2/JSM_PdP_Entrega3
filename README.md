# Sistema de Gestión Hotelera

Proyecto desarrollado en Python para la gestión básica de un hotel, como parte de la actividad de Paradigmas de Programación.

## Funcionalidades

El programa permite:

- Consultar las habitaciones disponibles según su tipo.
- Consultar el precio de las habitaciones.
- Consultar el descuento para clientes habituales.
- Reservar una habitación especificando su número.
- Cambiar el precio de las habitaciones según su tipo.

## Estructura del proyecto

- `main.py` — Programa principal y menú de opciones.
- `hotel.py` — Clase Hotel.
- `habitacion.py` — Clase abstracta Habitacion.
- `habitacion_sencilla.py` — Habitación sencilla.
- `habitacion_doble.py` — Habitación doble.
- `suite.py` — Suite.
- `cliente.py` — Clase Cliente.
- `cliente_habitual.py` — Cliente habitual.
- `cliente_esporadico.py` — Cliente esporádico.
- `reserva.py` — Clase Reserva.

## Ejecución

Para ejecutar el programa:

```bash
python main.py
