from habitacion import Habitacion


class HabitacionSencilla(Habitacion):

    def __init__(self, numero, precio, foto, exterior):
        super().__init__(numero, precio, foto)
        self.exterior = exterior