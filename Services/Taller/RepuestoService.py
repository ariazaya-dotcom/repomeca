
from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class RepuestoService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT *
            FROM repuestos
            ORDER BY id_repuesto DESC
        """)
        data = cursor.fetchall()
        cursor.close()
        return serialize_rows(data)

    @staticmethod
    def get_by_id(id_repuesto):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT *
            FROM repuestos
            WHERE id_repuesto = %s
        """, (id_repuesto,))
        data = cursor.fetchone()
        cursor.close()
        return serialize_row(data)

    @staticmethod
    def add(data):
        campos = ['nombre', 'precio', 'stock']
        faltantes = [
            campo for campo in campos
            if data.get(campo) is None or data.get(campo) == ''
        ]

        if faltantes:
            return {
                "error": "Faltan campos obligatorios",
                "campos": faltantes
            }, 400

        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                INSERT INTO repuestos
                (nombre, descripcion, referencia, precio, stock,
                 stock_minimo, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                data['nombre'],
                data.get('descripcion'),
                data.get('referencia'),
                data['precio'],
                data['stock'],
                data.get('stock_minimo', 5),
                data.get('estado', 'Activo')
            ))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Repuesto registrado correctamente",
                "id_repuesto": cursor.lastrowid
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar el repuesto. Verifique la referencia y los datos."
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def update(id_repuesto, data):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                UPDATE repuestos
                SET nombre = %s,
                    descripcion = %s,
                    referencia = %s,
                    precio = %s,
                    stock = %s,
                    stock_minimo = %s,
                    estado = %s
                WHERE id_repuesto = %s
            """, (
                data.get('nombre'),
                data.get('descripcion'),
                data.get('referencia'),
                data.get('precio'),
                data.get('stock'),
                data.get('stock_minimo', 5),
                data.get('estado', 'Activo'),
                id_repuesto
            ))

            if cursor.rowcount == 0:
                current_app.mysql.connection.rollback()
                return {
                    "error": "Repuesto no encontrado o sin cambios"
                }, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Repuesto actualizado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible actualizar el repuesto"
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def delete(id_repuesto):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                DELETE FROM repuestos
                WHERE id_repuesto = %s
            """, (id_repuesto,))

            if cursor.rowcount == 0:
                return {
                    "error": "Repuesto no encontrado"
                }, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Repuesto eliminado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No se puede eliminar el repuesto porque está asociado a una orden"
            }, 409

        finally:
            cursor.close()
