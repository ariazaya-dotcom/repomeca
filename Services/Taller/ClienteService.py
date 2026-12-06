from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class ClienteService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()

        sql = """
            SELECT *
            FROM clientes
            ORDER BY id_cliente DESC
        """

        cursor.execute(sql)
        data = cursor.fetchall()
        cursor.close()

        return serialize_rows(data)

    @staticmethod
    def get_by_id(id_cliente):
        cursor = current_app.mysql.connection.cursor()

        sql = """
            SELECT *
            FROM clientes
            WHERE id_cliente = %s
        """

        cursor.execute(sql, (id_cliente,))
        data = cursor.fetchone()
        cursor.close()

        return serialize_row(data)

    @staticmethod
    def add(data):
        campos_obligatorios = [
            'nombres',
            'apellidos',
            'documento',
            'telefono'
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
            INSERT INTO clientes
            (nombres, apellidos, documento, telefono, correo, direccion)
            VALUES (%s, %s, %s, %s, %s, %s)
        """

        try:
            cursor.execute(sql, (
                data['nombres'],
                data['apellidos'],
                data['documento'],
                data['telefono'],
                data.get('correo'),
                data.get('direccion')
            ))

            current_app.mysql.connection.commit()

            id_cliente = cursor.lastrowid

            return {
                "mensaje": "Cliente registrado correctamente",
                "id_cliente": id_cliente
            }, 201

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar el cliente. Verifique que el documento no exista."
            }, 409

        finally:
            cursor.close()

   
    
    @staticmethod
    def update(id_cliente, data):
        cursor = current_app.mysql.connection.cursor()

        campos_permitidos = [
            'nombres',
            'apellidos',
            'documento',
            'telefono',
            'correo',
            'direccion'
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
        valores.append(id_cliente)

        sql = f"""
            UPDATE clientes
            SET {asignaciones}
            WHERE id_cliente = %s
        """

        try:
            cursor.execute(sql, tuple(valores))

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT id_cliente FROM clientes WHERE id_cliente = %s",
                    (id_cliente,)
                )

                cliente = cursor.fetchone()

                if cliente:
                    current_app.mysql.connection.commit()
                    return {
                        "mensaje": "El cliente existe, pero no había cambios para realizar"
                    }, 200

                current_app.mysql.connection.rollback()
                return {
                    "error": "Cliente no encontrado"
                }, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Cliente actualizado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible actualizar el cliente"
            }, 409

        finally:
            cursor.close()



    @staticmethod
    def delete(id_cliente):
        cursor = current_app.mysql.connection.cursor()

        try:
            cursor.execute(
                "DELETE FROM clientes WHERE id_cliente = %s",
                (id_cliente,)
            )

            if cursor.rowcount == 0:
                return {"error": "Cliente no encontrado"}, 404

            current_app.mysql.connection.commit()

            return {
                "mensaje": "Cliente eliminado correctamente"
            }, 200

        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No se puede eliminar el cliente porque tiene motocicletas asociadas"
            }, 409

        finally:
            cursor.close()