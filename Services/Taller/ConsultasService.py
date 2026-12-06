from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class ConsultasService:

    @staticmethod
    def historial_motocicleta(id_motocicleta):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT o.id_orden, o.fecha_ingreso, o.fecha_entrega,
                   o.estado, o.descripcion_problema,
                   s.nombre AS servicio,
                   ds.cantidad, ds.subtotal,
                   m.nombres AS mecanico
            FROM ordenes_trabajo o
            LEFT JOIN detalle_servicios ds ON o.id_orden = ds.id_orden
            LEFT JOIN servicios s ON ds.id_servicio = s.id_servicio
            LEFT JOIN mecanicos m ON ds.id_mecanico = m.id_mecanico
            WHERE o.id_motocicleta = %s
            ORDER BY o.fecha_ingreso DESC
        """, (id_motocicleta,))
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)

    @staticmethod
    def historial_cliente(id_cliente):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT c.nombres, c.apellidos,
                   mo.placa, mo.marca, mo.modelo,
                   o.id_orden, o.fecha_ingreso, o.estado,
                   (
                       SELECT COALESCE(SUM(ds.subtotal), 0)
                       FROM detalle_servicios ds
                       WHERE ds.id_orden = o.id_orden
                   ) + (
                       SELECT COALESCE(SUM(dr.subtotal), 0)
                       FROM detalle_repuestos dr
                       WHERE dr.id_orden = o.id_orden
                   ) AS costo_total
            FROM clientes c
            INNER JOIN motocicletas mo ON c.id_cliente = mo.id_cliente
            INNER JOIN ordenes_trabajo o ON mo.id_motocicleta = o.id_motocicleta
            WHERE c.id_cliente = %s
            ORDER BY o.fecha_ingreso DESC
        """, (id_cliente,))
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)

    @staticmethod
    def ordenes_pendientes():
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT o.id_orden, o.id_motocicleta,
                   o.fecha_ingreso, o.fecha_entrega,
                   o.descripcion_problema, o.diagnostico, o.estado,
                   (
                       SELECT COALESCE(SUM(ds.subtotal), 0)
                       FROM detalle_servicios ds
                       WHERE ds.id_orden = o.id_orden
                   ) + (
                       SELECT COALESCE(SUM(dr.subtotal), 0)
                       FROM detalle_repuestos dr
                       WHERE dr.id_orden = o.id_orden
                   ) AS costo_total,
                   mo.placa, mo.marca, mo.modelo,
                   c.nombres, c.apellidos
            FROM ordenes_trabajo o
            INNER JOIN motocicletas mo ON o.id_motocicleta = mo.id_motocicleta
            INNER JOIN clientes c ON mo.id_cliente = c.id_cliente
            WHERE o.estado IN ('Pendiente', 'En proceso')
            ORDER BY o.fecha_ingreso DESC
        """)
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)

    @staticmethod
    def servicios_periodo(fecha_inicio, fecha_fin):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT s.nombre AS servicio,
                   COUNT(ds.id_detalle_servicio) AS cantidad_realizada,
                   SUM(ds.subtotal) AS total_recaudado
            FROM detalle_servicios ds
            INNER JOIN servicios s ON ds.id_servicio = s.id_servicio
            INNER JOIN ordenes_trabajo o ON ds.id_orden = o.id_orden
            WHERE DATE(o.fecha_ingreso) BETWEEN %s AND %s
              AND o.estado = 'Finalizada'
            GROUP BY s.id_servicio, s.nombre
            ORDER BY cantidad_realizada DESC
        """, (fecha_inicio, fecha_fin))
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)

    @staticmethod
    def repuestos_orden(id_orden):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT r.nombre, r.referencia,
                   dr.cantidad, dr.precio_unitario, dr.subtotal
            FROM detalle_repuestos dr
            INNER JOIN repuestos r ON dr.id_repuesto = r.id_repuesto
            WHERE dr.id_orden = %s
        """, (id_orden,))
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)

    @staticmethod
    def mecanicos_orden(id_orden):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT DISTINCT m.id_mecanico, m.nombres,
                   m.apellidos, m.especialidad
            FROM detalle_servicios ds
            INNER JOIN mecanicos m ON ds.id_mecanico = m.id_mecanico
            WHERE ds.id_orden = %s
        """, (id_orden,))
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)

    @staticmethod
    def costo_orden(id_orden):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT o.id_orden, o.estado,
                   (
                       SELECT COALESCE(SUM(ds.subtotal), 0)
                       FROM detalle_servicios ds
                       WHERE ds.id_orden = o.id_orden
                   ) + (
                       SELECT COALESCE(SUM(dr.subtotal), 0)
                       FROM detalle_repuestos dr
                       WHERE dr.id_orden = o.id_orden
                   ) AS costo_total
            FROM ordenes_trabajo o
            WHERE o.id_orden = %s
        """, (id_orden,))
        datos = cursor.fetchone()
        cursor.close()
        return serialize_row(datos)

    @staticmethod
    def motocicletas_pendientes():
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT mo.id_motocicleta, mo.placa,
                   mo.marca, mo.modelo,
                   c.nombres, c.apellidos,
                   o.id_orden, o.fecha_ingreso,
                   o.estado
            FROM motocicletas mo
            INNER JOIN clientes c ON mo.id_cliente = c.id_cliente
            INNER JOIN ordenes_trabajo o ON mo.id_motocicleta = o.id_motocicleta
            WHERE o.estado IN ('Pendiente', 'En proceso')
            ORDER BY o.fecha_ingreso ASC
        """)
        datos = cursor.fetchall()
        cursor.close()
        return serialize_rows(datos)