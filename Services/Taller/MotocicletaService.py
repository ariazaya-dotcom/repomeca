from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class MotocicletaService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()

        sql = """
            SELECT *
            FROM motocicletas
            ORDER BY id_motocicleta DESC
        """

        cursor.execute(sql)
        data = cursor.fetchall()
        cursor.close()

        return serialize_rows(data)

    @staticmethod
    def get_by_id(id_motocicleta):
        cursor = current_app.mysql.connection.cursor()

        sql = """
            SELECT *
            FROM motocicletas
            WHERE id_motocicleta = %s
        """

        cursor.execute(sql, (id_motocicleta,))
        data = cursor.fetchone()
        cursor.close()

        return serialize_row(data)

    @staticmethod
    def add(data):
        campos_obligatorios = [
            'placa',
            'marca',
            'modelo',
            'cilindraje',
            'id_cliente'
        ]

        faltantes = [
            campo for campo in campos_obligatorios
            if data.get(campo) is None or data.get(campo) == ''
        ]

        if faltantes:
            return {
                "error": "Faltan campos obligatorios",
                "campos": faltantes
            }, 400

        cursor = current_app.mysql.connection.cursor()

        sql = """
            INSERT INTO motocicletas
            (placa, marca, modelo, cilindraje, color, anio, id_cliente)
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        try:
            cursor.execute(sql, (
                data['placa'],
                data['marca'],
                data['modelo'],
                data['cilindraje'],
                data.get('color'),
                data.get('anio'),
                data['id_cliente']
            ))

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Motocicleta registrada correctamente",
                "id_motocicleta": cursor.lastrowid
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar la motocicleta. Verifique la placa y el cliente."
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def update(id_motocicleta, data):
        cursor = current_app.mysql.connection.cursor()

        sql = """
            UPDATE motocicletas
            SET placa = %s,
                marca = %s,
                modelo = %s,
                cilindraje = %s,
                color = %s,
                anio = %s,
                id_cliente = %s
            WHERE id_motocicleta = %s
        """

        try:
            cursor.execute(sql, (
                data.get('placa'),
                data.get('marca'),
                data.get('modelo'),
                data.get('cilindraje'),
                data.get('color'),
                data.get('anio'),
                data.get('id_cliente'),
                id_motocicleta
            ))

            if cursor.rowcount == 0:
                current_app.mysql.connection.rollback()
                return {
                    "error": "Motocicleta no encontrada o sin cambios"
                }, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Motocicleta actualizada correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible actualizar la motocicleta. Verifique los datos y el cliente."
            }, 409

        finally:
            cursor.close()

    @staticmethod
    def delete(id_motocicleta):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute(
                "DELETE FROM motocicletas WHERE id_motocicleta = %s",
                (id_motocicleta,)
            )

            if cursor.rowcount == 0:
                return {
                    "error": "Motocicleta no encontrada"
                }, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Motocicleta eliminada correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No se puede eliminar la motocicleta porque tiene órdenes de trabajo asociadas"
            }, 409

        finally:
            cursor.close()