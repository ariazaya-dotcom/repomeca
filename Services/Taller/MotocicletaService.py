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

        if type(data['cilindraje']) is not int or data['cilindraje'] <= 0:
            return {"error": "El cilindraje debe ser un entero mayor que cero"}, 400

        if type(data['id_cliente']) is not int or data['id_cliente'] <= 0:
            return {"error": "El identificador del cliente debe ser un entero mayor que cero"}, 400

        if data.get('anio') is not None and (
            type(data['anio']) is not int or data['anio'] < 1900 or data['anio'] > 2100
        ):
            return {"error": "El año debe ser un entero entre 1900 y 2100"}, 400

        for campo in ('placa', 'marca', 'modelo'):
            if not isinstance(data[campo], str) or not data[campo].strip():
                return {"error": f"El campo {campo} debe contener texto válido"}, 400

        data['placa'] = data['placa'].strip().upper()
        data['marca'] = data['marca'].strip()
        data['modelo'] = data['modelo'].strip()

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
        campos_permitidos = [
            'placa',
            'marca',
            'modelo',
            'cilindraje',
            'color',
            'anio',
            'id_cliente'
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

        if 'cilindraje' in data and (
            type(data['cilindraje']) is not int or data['cilindraje'] <= 0
        ):
            return {"error": "El cilindraje debe ser un entero mayor que cero"}, 400

        if 'id_cliente' in data and (
            type(data['id_cliente']) is not int or data['id_cliente'] <= 0
        ):
            return {"error": "El identificador del cliente debe ser un entero mayor que cero"}, 400

        if 'anio' in data and data['anio'] is not None and (
            type(data['anio']) is not int or data['anio'] < 1900 or data['anio'] > 2100
        ):
            return {"error": "El año debe ser un entero entre 1900 y 2100"}, 400

        for campo in ('placa', 'marca', 'modelo'):
            if campo in data:
                if not isinstance(data[campo], str) or not data[campo].strip():
                    return {"error": f"El campo {campo} debe contener texto válido"}, 400
                data[campo] = data[campo].strip()

        if 'placa' in data:
            data['placa'] = data['placa'].upper()

        cursor = current_app.mysql.connection.cursor()

        asignaciones = ', '.join(
            f"{campo} = %s" for campo in campos
        )
        valores = [data[campo] for campo in campos]
        valores.append(id_motocicleta)

        try:
            cursor.execute(f"""
                UPDATE motocicletas
                SET {asignaciones}
                WHERE id_motocicleta = %s
            """, tuple(valores))

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT id_motocicleta FROM motocicletas WHERE id_motocicleta = %s",
                    (id_motocicleta,)
                )
                motocicleta = cursor.fetchone()

                if motocicleta:
                    current_app.mysql.connection.commit()
                    return {
                        "mensaje": "La motocicleta existe, pero no había cambios para realizar"
                    }, 200

                current_app.mysql.connection.rollback()
                return {
                    "error": "Motocicleta no encontrada"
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