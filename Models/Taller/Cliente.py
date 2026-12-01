class Cliente:

    def __init__(self, id_cliente, nombres, apellidos, documento,
                 telefono, correo, direccion, fecha_registro):

        self.id_cliente = id_cliente
        self.nombres = nombres
        self.apellidos = apellidos
        self.documento = documento
        self.telefono = telefono
        self.correo = correo
        self.direccion = direccion
        self.fecha_registro = fecha_registro

    def to_dict(self):
        return {
            "id_cliente": self.id_cliente,
            "nombres": self.nombres,
            "apellidos": self.apellidos,
            "documento": self.documento,
            "telefono": self.telefono,
            "correo": self.correo,
            "direccion": self.direccion,
            "fecha_registro": self.fecha_registro
        }