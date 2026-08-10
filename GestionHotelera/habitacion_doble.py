from habitacion import Habitacion


class HabitacionDoble(Habitacion):

    def __init__(self, numero, precio, foto, camaMatrimonio):
        super().__init__(numero, precio, foto)
        self.camaMatrimonio = camaMatrimonio