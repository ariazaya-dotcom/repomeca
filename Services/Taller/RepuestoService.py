from flask import current_app
from Services.dbUtils import serialize_rows, serialize_row


class RepuestoService:

    @staticmethod
    def show():
        cursor = current_app.mysql.connection.cursor()
        try:
            cursor.execute("""
                SELECT *
                FROM repuestos
                ORDER BY id_repuesto DESC
            """)
            return serialize_rows(cursor.fetchall())
        finally:
            cursor.close()

    @staticmethod
    def get_by_id(id_repuesto):
        cursor = current_app.mysql.connection.cursor()
        try:
            cursor.execute("""
                SELECT *
                FROM repuestos
                WHERE id_repuesto = %s
            """, (id_repuesto,))
            return serialize_row(cursor.fetchone())
        finally:
            cursor.close()

    @staticmethod
    def add(data):
        campos = ['nombre', 'referencia', 'precio', 'stock']
        faltantes = [
            campo for campo in campos
            if data.get(campo) is None or data.get(campo) == ''
        ]

        if faltantes:
            return {
                "error": "Faltan campos obligatorios",
                "campos": faltantes
            }, 400

        if not isinstance(data['nombre'], str) or not data['nombre'].strip():
            return {"error": "El nombre del repuesto no es válido"}, 400

        if not isinstance(data['referencia'], str) or not data['referencia'].strip():
            return {"error": "La referencia del repuesto no es válida"}, 400

        try:
            precio = float(data['precio'])
            stock = data['stock']
            stock_minimo = data.get('stock_minimo', 5)
            if precio <= 0 or type(stock) is not int or stock < 0:
                raise ValueError
            if type(stock_minimo) is not int or stock_minimo < 0:
                raise ValueError
        except (ValueError, TypeError):
            return {
                "error": "El precio debe ser mayor que cero y el stock debe ser un entero no negativo"
            }, 400

        estado = data.get('estado', 'Activo')
        if estado not in ('Activo', 'Inactivo'):
            return {"error": "El estado debe ser Activo o Inactivo"}, 400

        cursor = current_app.mysql.connection.cursor()
        try:
            cursor.execute("""
                INSERT INTO repuestos
                (nombre, descripcion, referencia, precio, stock,
                 stock_minimo, estado)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
            """, (
                data['nombre'].strip(),
                data.get('descripcion'),
                data['referencia'].strip(),
                precio,
                stock,
                stock_minimo,
                estado
            ))
            current_app.mysql.connection.commit()
            return {
                "mensaje": "Repuesto registrado correctamente",
                "id_repuesto": cursor.lastrowid
            }, 201
        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No fue posible registrar el repuesto. Verifique que la referencia no exista y que los datos sean válidos."
            }, 409
        finally:
            cursor.close()

    @staticmethod
    def update(id_repuesto, data):
        campos_permitidos = [
            'nombre',
            'descripcion',
            'referencia',
            'precio',
            'stock',
            'stock_minimo',
            'estado'
        ]
        campos = [
            campo for campo in campos_permitidos
            if campo in data
        ]

        if not campos:
            return {
                "error": "Debe enviar al menos un campo para actualizar"
            }, 400

        if 'nombre' in data:
            if not isinstance(data['nombre'], str) or not data['nombre'].strip():
                return {"error": "El nombre del repuesto no es válido"}, 400
            data['nombre'] = data['nombre'].strip()

        if 'referencia' in data:
            if not isinstance(data['referencia'], str) or not data['referencia'].strip():
                return {"error": "La referencia del repuesto no es válida"}, 400
            data['referencia'] = data['referencia'].strip()

        if 'precio' in data:
            try:
                data['precio'] = float(data['precio'])
                if data['precio'] <= 0:
                    raise ValueError
            except (ValueError, TypeError):
                return {"error": "El precio debe ser un número mayor que cero"}, 400

        for campo in ('stock', 'stock_minimo'):
            if campo in data and (type(data[campo]) is not int or data[campo] < 0):
                return {
                    "error": f"{campo} debe ser un entero mayor o igual que cero"
                }, 400

        if 'estado' in data and data['estado'] not in ('Activo', 'Inactivo'):
            return {"error": "El estado debe ser Activo o Inactivo"}, 400

        cursor = current_app.mysql.connection.cursor()
        asignaciones = ', '.join(
            f"{campo} = %s" for campo in campos
        )
        valores = [data[campo] for campo in campos]
        valores.append(id_repuesto)

        try:
            cursor.execute(f"""
                UPDATE repuestos
                SET {asignaciones}
                WHERE id_repuesto = %s
            """, tuple(valores))

            if cursor.rowcount == 0:
                cursor.execute(
                    "SELECT id_repuesto FROM repuestos WHERE id_repuesto = %s",
                    (id_repuesto,)
                )
                repuesto = cursor.fetchone()
                if repuesto:
                    current_app.mysql.connection.commit()
                    return {
                        "mensaje": "El repuesto existe, pero no había cambios para realizar"
                    }, 200
                current_app.mysql.connection.rollback()
                return {"error": "Repuesto no encontrado"}, 404

            current_app.mysql.connection.commit()
            return {"mensaje": "Repuesto actualizado correctamente"}, 200
        except Exception:
            current_app.mysql.connection.rollback()
            return {"error": "No fue posible actualizar el repuesto"}, 409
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
                current_app.mysql.connection.rollback()
                return {"error": "Repuesto no encontrado"}, 404
            current_app.mysql.connection.commit()
            return {"mensaje": "Repuesto eliminado correctamente"}, 200
        except Exception:
            current_app.mysql.connection.rollback()
            return {
                "error": "No se puede eliminar el repuesto porque está asociado a una orden"
            }, 409
        finally:
            cursor.close()
