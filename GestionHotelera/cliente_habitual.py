from cliente import Cliente


class ClienteHabitual(Cliente):

    def __init__(self, nombre, direccion, telefono, descuento):
        super().__init__(nombre, direccion, telefono)
        self.descuento = descuento

    def calcularDescuento(self):
        return self.descuento