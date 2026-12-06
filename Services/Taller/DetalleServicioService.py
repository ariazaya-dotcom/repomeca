
from flask import current_app
from Services.dbUtils import serialize_rows


class DetalleServicioService:

    @staticmethod
    def show_by_orden(id_orden):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
            SELECT ds.*, s.nombre AS servicio,
                   m.nombres AS mecanico_nombres,
                   m.apellidos AS mecanico_apellidos
            FROM detalle_servicios ds
            INNER JOIN servicios s
                ON ds.id_servicio = s.id_servicio
            INNER JOIN mecanicos m
                ON ds.id_mecanico = m.id_mecanico
            WHERE ds.id_orden = %s
            ORDER BY ds.id_detalle_servicio
        """, (id_orden,))
            data = cursor.fetchall()
            return serialize_rows(data)
        finally:
            cursor.close()

    @staticmethod
    def add(data):
        campos = [
            'id_orden',
            'id_servicio',
            'id_mecanico',
            'cantidad'
        ]

        faltantes = [
            campo for campo in campos
            if data.get(campo) is None or data.get(campo) == ''
        ]

        if faltantes:
            return {
                "error": "Faltan campos obligatorios",
                "campos": faltantes
            }, 400

        for campo in ["id_orden","id_servicio","id_mecanico"]:
            if type(data[campo]) is not int or data[campo] <= 0:
                return {
                    "error": f"El campo {campo} debe ser un entero mayor que cero"
                }, 400

        cantidad = data['cantidad']

        if type(cantidad) is not int or cantidad <= 0:
            return {
                "error": "La cantidad debe ser un número entero mayor que cero"
            }, 400

        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                SELECT estado
                FROM ordenes_trabajo
                WHERE id_orden = %s
                FOR UPDATE
            """, (data['id_orden'],))

            orden = cursor.fetchone()

            if not orden:
                current_app.mysql.connection.rollback()
                return {"error": "Orden no encontrada"}, 404

            if orden['estado'] in ('Finalizada', 'Cancelada'):
                current_app.mysql.connection.rollback()
                return {
                    "error": "No se pueden agregar servicios a una orden finalizada o cancelada"
                }, 409

            cursor.execute("""
                SELECT precio, estado
                FROM servicios
                WHERE id_servicio = %s
            """, (data['id_servicio'],))

            servicio = cursor.fetchone()

            if not servicio or servicio['estado'] != 'Activo':
                current_app.mysql.connection.rollback()
                return {
                    "error": "El servicio no existe o está inactivo"
                }, 404

            cursor.execute("""
                SELECT estado
                FROM mecanicos
                WHERE id_mecanico = %s
            """, (data['id_mecanico'],))

            mecanico = cursor.fetchone()

            if not mecanico or mecanico['estado'] != 'Activo':
                current_app.mysql.connection.rollback()
                return {
                    "error": "El mecánico no existe o está inactivo"
                }, 404

            precio = float(servicio['precio'])
            subtotal = precio * cantidad

            cursor.execute("""
                INSERT INTO detalle_servicios
                (id_orden, id_servicio, id_mecanico,
                 cantidad, precio_unitario, subtotal, observaciones)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                data['id_orden'],
                data['id_servicio'],
                data['id_mecanico'],
                cantidad,
                precio,
                subtotal,
                data.get('observaciones')
            ))

            cursor.execute("""
                UPDATE ordenes_trabajo
                SET costo_total = (
                    SELECT COALESCE(SUM(subtotal), 0)
                    FROM detalle_servicios
                    WHERE id_orden = %s
                ) + (
                    SELECT COALESCE(SUM(subtotal), 0)
                    FROM detalle_repuestos
                    WHERE id_orden = %s
                )
                WHERE id_orden = %s
            """, (
                data['id_orden'],
                data['id_orden'],
                data['id_orden']
            ))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Servicio agregado correctamente",
                "subtotal": subtotal
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible agregar el servicio"
            }, 409

        finally:
            cursor.close()
