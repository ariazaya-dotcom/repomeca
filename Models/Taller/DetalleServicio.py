class DetalleServicio:

    def __init__(self, id_detalle_servicio, id_orden, id_servicio,
                 id_mecanico, cantidad, precio_unitario, subtotal,
                 observaciones):

        self.id_detalle_servicio = id_detalle_servicio
        self.id_orden = id_orden
        self.id_servicio = id_servicio
        self.id_mecanico = id_mecanico
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = subtotal
        self.observaciones = observaciones

    def to_dict(self):
        return {
            "id_detalle_servicio": self.id_detalle_servicio,
            "id_orden": self.id_orden,
            "id_servicio": self.id_servicio,
            "id_mecanico": self.id_mecanico,
            "cantidad": self.cantidad,
            "precio_unitario": float(self.precio_unitario),
            "subtotal": float(self.subtotal),
            "observaciones": self.observaciones
        }