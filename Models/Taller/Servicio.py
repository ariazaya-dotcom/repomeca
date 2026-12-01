class Servicio:

    def __init__(self, id_servicio, nombre, descripcion,
                 precio, duracion_estimada, estado):

        self.id_servicio = id_servicio
        self.nombre = nombre
        self.descripcion = descripcion
        self.precio = precio
        self.duracion_estimada = duracion_estimada
        self.estado = estado

    def to_dict(self):
        return {
            "id_servicio": self.id_servicio,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "precio": float(self.precio) if self.precio is not None else None,
            "duracion_estimada": self.duracion_estimada,
            "estado": self.estado
        }