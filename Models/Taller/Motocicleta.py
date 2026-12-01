class Motocicleta:

    def __init__(self, id_motocicleta, placa, marca, modelo,
                 cilindraje, color, anio, id_cliente):

        self.id_motocicleta = id_motocicleta
        self.placa = placa
        self.marca = marca
        self.modelo = modelo
        self.cilindraje = cilindraje
        self.color = color
        self.anio = anio
        self.id_cliente = id_cliente

    def to_dict(self):
        return {
            "id_motocicleta": self.id_motocicleta,
            "placa": self.placa,
            "marca": self.marca,
            "modelo": self.modelo,
            "cilindraje": self.cilindraje,
            "color": self.color,
            "anio": self.anio,
            "id_cliente": self.id_cliente
        }