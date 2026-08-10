from habitacion import Habitacion


class Suite(Habitacion):

    def __init__(self, numero, precio, foto, bañera, sauna, mirador):
        super().__init__(numero, precio, foto)
        self.bañera = bañera
        self.sauna = sauna
        self.mirador = mirador