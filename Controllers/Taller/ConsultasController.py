from Services.Taller.ConsultasService import ConsultasService


class ConsultasController:

    @staticmethod
    def historial_motocicleta(id_motocicleta):
        return ConsultasService.historial_motocicleta(id_motocicleta)

    @staticmethod
    def historial_cliente(id_cliente):
        return ConsultasService.historial_cliente(id_cliente)

    @staticmethod
    def ordenes_pendientes():
        return ConsultasService.ordenes_pendientes()

    @staticmethod
    def servicios_periodo(fecha_inicio, fecha_fin):
        return ConsultasService.servicios_periodo(fecha_inicio, fecha_fin)

    @staticmethod
    def repuestos_orden(id_orden):
        return ConsultasService.repuestos_orden(id_orden)

    @staticmethod
    def mecanicos_orden(id_orden):
        return ConsultasService.mecanicos_orden(id_orden)

    @staticmethod
    def costo_orden(id_orden):
        return ConsultasService.costo_orden(id_orden)

    @staticmethod
    def motocicletas_pendientes():
        return ConsultasService.motocicletas_pendientes()