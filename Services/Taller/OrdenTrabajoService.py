

from datetime import datetime
from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class OrdenTrabajoService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()

        try:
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
                       m.placa, m.marca, m.modelo,
                       c.nombres, c.apellidos
                FROM ordenes_trabajo o
                INNER JOIN motocicletas m
                    ON o.id_motocicleta = m.id_motocicleta
                INNER JOIN clientes c
                    ON m.id_cliente = c.id_cliente
                ORDER BY o.id_orden DESC
            """)

            data = cursor.fetchall()
            return serialize_rows(data)

        finally:
            cursor.close()

    @staticmethod
    def get_by_id(id_orden):
        cursor = current_app.mysql.connection.cursor()

        try:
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
                       m.placa, m.marca, m.modelo,
                       c.nombres, c.apellidos
                FROM ordenes_trabajo o
                INNER JOIN motocicletas m
                    ON o.id_motocicleta = m.id_motocicleta
                INNER JOIN clientes c
                    ON m.id_cliente = c.id_cliente
                WHERE o.id_orden = %s
            """, (id_orden,))

            data = cursor.fetchone()
            return serialize_row(data)

        finally:
            cursor.close()

    @staticmethod
    def add(data):
        campos = ['id_motocicleta', 'descripcion_problema']

        faltantes = [
            campo for campo in campos
            if data.get(campo) is None or data.get(campo) == ''
        ]

        if faltantes:
            return {
                "error": "Faltan campos obligatorios",
                "campos": faltantes
            }, 400

        if type(data['id_motocicleta']) is not int or data['id_motocicleta'] <= 0:
            return {"error": "El identificador de la motocicleta debe ser un entero mayor que cero"}, 400

        if not isinstance(data['descripcion_problema'], str) or not data['descripcion_problema'].strip():
            return {"error": "La descripción del problema es obligatoria"}, 400

        data['descripcion_problema'] = data['descripcion_problema'].strip()

        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO ordenes_trabajo
                (id_motocicleta, descripcion_problema, diagnostico,
                 estado, costo_total)
                VALUES (%s, %s, %s, 'Pendiente', 0)
            """, (
                data['id_motocicleta'],
                data['descripcion_problema'],
                data.get('diagnostico')
            ))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Orden de trabajo registrada correctamente",
                "id_orden": cursor.lastrowid
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()

            return {
                "error": "No fue posible registrar la orden. Verifique que la motocicleta exista."
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def update(id_orden, data):
        cursor = current_app.mysql.connection.cursor()

        campos_permitidos = [
            'diagnostico',
            'estado',
            'fecha_entrega'
        ]

        campos = [
            campo for campo in campos_permitidos
            if campo in data
        ]

        if not campos:
            cursor.close()
            return {
                "error": "Debe enviar al menos un campo para actualizar"
            }, 400

        if 'fecha_entrega' in data and data['fecha_entrega'] is not None:
            try:
                if not isinstance(data['fecha_entrega'], str):
                    raise ValueError
                datetime.fromisoformat(data['fecha_entrega'])
            except ValueError:
                cursor.close()
                return {"error": "La fecha de entrega debe tener formato AAAA-MM-DD o ISO 8601"}, 400

        try:
            cursor.execute("""
                SELECT estado
                FROM ordenes_trabajo
                WHERE id_orden = %s
                FOR UPDATE
            """, (id_orden,))

            orden = cursor.fetchone()

            if not orden:
                current_app.mysql.connection.rollback()
                return {"error": "Orden no encontrada"}, 404

            estado_actual = orden['estado']

            if estado_actual in ('Finalizada', 'Cancelada'):
                current_app.mysql.connection.rollback()
                return {
                    "error": "No se puede modificar una orden finalizada o cancelada"
                }, 409

            nuevo_estado = data.get('estado', estado_actual)
            estados_validos = ('Pendiente', 'En proceso', 'Finalizada', 'Cancelada')
            if nuevo_estado not in estados_validos:
                current_app.mysql.connection.rollback()
                return {
                    "error": "El estado debe ser Pendiente, En proceso, Finalizada o Cancelada"
                }, 400

            if nuevo_estado == 'Finalizada':
                cursor.execute("""
                    SELECT COUNT(*) AS cantidad
                    FROM detalle_servicios
                    WHERE id_orden = %s
                """, (id_orden,))

                resultado = cursor.fetchone()

                if resultado['cantidad'] == 0:
                    current_app.mysql.connection.rollback()
                    return {
                        "error": "No se puede finalizar una orden sin servicios registrados"
                    }, 409

            if nuevo_estado == 'Cancelada':
                cursor.execute("""
                    UPDATE repuestos r
                    INNER JOIN detalle_repuestos dr
                        ON r.id_repuesto = dr.id_repuesto
                    SET r.stock = r.stock + dr.cantidad
                    WHERE dr.id_orden = %s
                """, (id_orden,))

            asignaciones = ', '.join(
                f"{campo} = %s" for campo in campos
            )

            valores = [data[campo] for campo in campos]
            valores.append(id_orden)

            cursor.execute(f"""
                UPDATE ordenes_trabajo
                SET {asignaciones}
                WHERE id_orden = %s
            """, tuple(valores))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Orden de trabajo actualizada correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()

            return {
                "error": "No fue posible actualizar la orden"
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def delete(id_orden):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                DELETE FROM ordenes_trabajo
                WHERE id_orden = %s
            """, (id_orden,))

            if cursor.rowcount == 0:
                current_app.mysql.connection.rollback()
                return {"error": "Orden no encontrada"}, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Orden de trabajo eliminada correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()

            return {
                "error": "No se puede eliminar la orden porque tiene detalles asociados"
            }, 409

        finally:
            cursor.close()
