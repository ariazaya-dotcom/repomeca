class Mecanico:

    def __init__(self, id_mecanico, nombres, apellidos,
                 documento, telefono, especialidad, estado):

        self.id_mecanico = id_mecanico
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento = documento
        self.telefono = telefono
        self.especialidad = especialidad
        self.estado = estado

    def to_dict(self):
        return {
            "id_mecanico": self.id_mecanico,
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "documento": self.documento,
            "telefono": self.telefono,
            "especialidad": self.especialidad,
            "estado": self.estado
        }
    