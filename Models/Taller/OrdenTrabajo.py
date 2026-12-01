class OrdenTrabajo:

    def __init__(self, id_orden, id_motocicleta, fecha_ingreso,
                 fecha_entrega, descripcion_problema, diagnostico,
                 estado, costo_total):

        self.id_orden = id_orden
        self.id_motocicleta = id_motocicleta
        self.fecha_ingreso = fecha_ingreso
        self.fecha_entrega = fecha_entrega
        self.descripcion_problema = descripcion_problema
        self.diagnostico = diagnostico
        self.estado = estado
        self.costo_total = costo_total

    def to_dict(self):
        return {
            "id_orden": self.id_orden,
            "id_motocicleta": self.id_motocicleta,
            "fecha_ingreso": self.fecha_ingreso,
            "fecha_entrega": self.fecha_entrega,
            "descripcion_problema": self.descripcion_problema,
            "diagnostico": self.diagnostico,
            "estado": self.estado,
            "costo_total": float(self.costo_total) if self.costo_total is not None else 0
        }