class Habitacion:

    def __init__(self, numero, precio, foto):
        self.numero = numero
        self.precio = precio
        self.foto = foto

    def mostrarFoto(self):
        print("Foto:", self.foto)

    def consultarPrecio(self):
        return self.precio