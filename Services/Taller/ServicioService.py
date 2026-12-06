
from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class ServicioService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT *
            FROM servicios
            ORDER BY id_servicio DESC
        """)
        data = cursor.fetchall()
        cursor.close()

        return serialize_rows(data)

    @staticmethod
    def get_by_id(id_servicio):
        cursor = current_app.mysql.connection.cursor()
        cursor.execute("""
            SELECT *
            FROM servicios
            WHERE id_servicio = %s
        """, (id_servicio,))
        data = cursor.fetchone()
        cursor.close()

        return serialize_row(data)

    @staticmethod
    def add(data):
        campos = ['nombre', 'precio']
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
                INSERT INTO servicios
                (nombre, descripcion, precio, duracion_estimada, estado)
                VALUES (%s, %s, %s, %s, %s)
            """, (
                data['nombre'],
                data.get('descripcion'),
                data['precio'],
                data.get('duracion_estimada'),
                data.get('estado', 'Activo')
            ))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Servicio registrado correctamente",
                "id_servicio": cursor.lastrowid
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar el servicio. Verifique los datos."
            }, 400

        finally:
            cursor.close()

    @staticmethod
    def update(id_servicio, data):
        cursor = current_app.mysql.connection.cursor()

        campos_permitidos = [
            'nombre',
            'descripcion',
            'precio',
            'duracion_estimada',
            'estado'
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

        asignaciones = ', '.join(
            f"{campo} = %s" for campo in campos
        )
        valores = [data[campo] for campo in campos]
        valores.append(id_servicio)

        try:
            cursor.execute(f"""
                UPDATE servicios
                SET {asignaciones}
                WHERE id_servicio = %s
            """, tuple(valores))

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT id_servicio FROM servicios WHERE id_servicio = %s",
                    (id_servicio,)
                )
                servicio = cursor.fetchone()

                if servicio:
                    current_app.mysql.connection.commit()
                    return {
                        "mensaje": "El servicio existe, pero no había cambios para realizar"
                    }, 200

                current_app.mysql.connection.rollback()
                return {
                    "error": "Servicio no encontrado"
                }, 404

            current_app.mysql.connection.commit()
            return {
                "mensaje": "Servicio actualizado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible actualizar el servicio"
            }, 409

        finally:
            cursor.close()
    @staticmethod
    def delete(id_servicio):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute("""
                DELETE FROM servicios
                WHERE id_servicio = %s
            """, (id_servicio,))

            if cursor.rowcount == 0:
                return {"error": "Servicio no encontrado"}, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Servicio eliminado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No se puede eliminar el servicio porque está asociado a una orden"
            }, 409

        finally:
            cursor.close()
