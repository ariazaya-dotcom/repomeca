class Repuesto:

    def __init__(self, id_repuesto, nombre, descripcion,
                 referencia, precio, stock, stock_minimo, estado):

        self.id_repuesto = id_repuesto
        self.nombre = nombre
        self.descripcion = descripcion
        self.referencia = referencia
        self.precio = precio
        self.stock = stock
        self.stock_minimo = stock_minimo
        self.estado = estado

    def to_dict(self):
        return {
            "id_repuesto": self.id_repuesto,
            "nombre": self.nombre,
            "descripcion": self.descripcion,
            "referencia": self.referencia,
            "precio": float(self.precio) if self.precio is not None else None,
            "stock": self.stock,
            "stock_minimo": self.stock_minimo,
            "estado": self.estado
        }