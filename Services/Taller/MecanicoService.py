
from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class MecanicoService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()

        sql = """
            SELECT *
            FROM mecanicos
            ORDER BY id_mecanico DESC
        """

        cursor.execute(sql)
        data = cursor.fetchall()
        cursor.close()

        return serialize_rows(data)

    @staticmethod
    def get_by_id(id_mecanico):
        cursor = current_app.mysql.connection.cursor()

        sql = """
            SELECT *
            FROM mecanicos
            WHERE id_mecanico = %s
        """

        cursor.execute(sql, (id_mecanico,))
        data = cursor.fetchone()
        cursor.close()

        return serialize_row(data)

    @staticmethod
    def add(data):
        campos_obligatorios = [
            'nombres',
            'apellidos',
            'documento'
        ]

        faltantes = [
            campo for campo in campos_obligatorios
            if not data.get(campo)
        ]

        if faltantes:
            return {
                "error": "Faltan campos obligatorios",
                "campos": faltantes
            }, 400

        cursor = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO mecanicos
            (nombres, apellidos, documento, telefono, especialidad, estado)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        try:
            cursor.execute(sql, (
                data['nombres'],
                data['apellidos'],
                data['documento'],
                data.get('telefono'),
                data.get('especialidad'),
                data.get('estado', 'Activo')
            ))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Mecánico registrado correctamente",
                "id_mecanico": cursor.lastrowid
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar el mecánico. Verifique que el documento no exista."
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def update(id_mecanico, data):
        cursor = current_app.mysql.connection.cursor()

        campos_permitidos = [
            'nombres',
            'apellidos',
            'documento',
            'telefono',
            'especialidad',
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
        valores.append(id_mecanico)

        try:
            cursor.execute(f"""
                UPDATE mecanicos
                SET {asignaciones}
                WHERE id_mecanico = %s
            """, tuple(valores))

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT id_mecanico FROM mecanicos WHERE id_mecanico = %s",
                    (id_mecanico,)
                )
                mecanico = cursor.fetchone()

                if mecanico:
                    current_app.mysql.connection.commit()
                    return {
                        "mensaje": "El mecánico existe, pero no había cambios para realizar"
                    }, 200

                current_app.mysql.connection.rollback()
                return {
                    "error": "Mecánico no encontrado"
                }, 404

            current_app.mysql.connection.commit()
            return {
                "mensaje": "Mecánico actualizado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible actualizar el mecánico"
            }, 409

        finally:
            cursor.close()
    @staticmethod
    def delete(id_mecanico):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute(
                "DELETE FROM mecanicos WHERE id_mecanico = %s",
                (id_mecanico,)
            )

            if cursor.rowcount == 0:
                return {
                    "error": "Mecánico no encontrado"
                }, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Mecánico eliminado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No se puede eliminar el mecánico porque tiene servicios asociados"
            }, 409

        finally:
            cursor.close()
