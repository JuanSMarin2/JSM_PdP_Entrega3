from datetime import timedelta


class Reserva:

    def __init__(self, fechaEntrada, numeroDias, cliente, habitacion):
        self.fechaEntrada = fechaEntrada
        self.numeroDias = numeroDias
        self.cliente = cliente
        self.habitacion = habitacion

    def calcularFechaSalida(self):
        return self.fechaEntrada + timedelta(days=self.numeroDias)