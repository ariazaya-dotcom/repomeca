class DetalleRepuesto:

    def __init__(self, id_detalle_repuesto, id_orden, id_repuesto,
                 cantidad, precio_unitario, subtotal):

        self.id_detalle_repuesto = id_detalle_repuesto
        self.id_orden = id_orden
        self.id_repuesto = id_repuesto
        self.cantidad = cantidad
        self.precio_unitario = precio_unitario
        self.subtotal = subtotal

    def to_dict(self):
        return {
            "id_detalle_repuesto": self.id_detalle_repuesto,
            "id_orden": self.id_orden,
            "id_repuesto": self.id_repuesto,
            "cantidad": self.cantidad,
            "precio_unitario": float(self.precio_unitario),
            "subtotal": float(self.subtotal)
        }