
from flask import current_app
from Services.dbUtils import serialize_rows


class DetalleRepuestoService:

    @staticmethod
    def show_by_orden(id_orden):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
            SELECT dr.*, r.nombre AS repuesto,
                   r.referencia
            FROM detalle_repuestos dr
            INNER JOIN repuestos r
                ON dr.id_repuesto = r.id_repuesto
            WHERE dr.id_orden = %s
            ORDER BY dr.id_detalle_repuesto
        """, (id_orden,))
            data = cursor.fetchall()
            return serialize_rows(data)
        finally:
            cursor.close()

    @staticmethod
    def add(data):
        campos = [
            'id_orden',
            'id_repuesto',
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

        for campo in ["id_orden","id_repuesto"]:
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
                    "error": "No se pueden agregar repuestos a una orden finalizada o cancelada"
                }, 409

            cursor.execute("""
                SELECT precio, stock, estado
                FROM repuestos
                WHERE id_repuesto = %s
                FOR UPDATE
            """, (data['id_repuesto'],))

            repuesto = cursor.fetchone()

            if not repuesto or repuesto['estado'] != 'Activo':
                current_app.mysql.connection.rollback()
                return {
                    "error": "El repuesto no existe o está inactivo"
                }, 404

            if repuesto['stock'] < cantidad:
                current_app.mysql.connection.rollback()
                return {
                    "error": "Stock insuficiente",
                    "stock_disponible": repuesto['stock']
                }, 409

            precio = float(repuesto['precio'])
            subtotal = precio * cantidad

            cursor.execute("""
                INSERT INTO detalle_repuestos
                (id_orden, id_repuesto, cantidad,
                 precio_unitario, subtotal)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                data['id_orden'],
                data['id_repuesto'],
                cantidad,
                precio,
                subtotal
            ))

            cursor.execute("""
                UPDATE repuestos
                SET stock = stock - %s
                WHERE id_repuesto = %s
            """, (
                cantidad,
                data['id_repuesto']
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
                "mensaje": "Repuesto agregado correctamente",
                "subtotal": subtotal,
                "stock_restante": repuesto['stock'] - cantidad
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar el repuesto"
            }, 409

        finally:
            cursor.close()
