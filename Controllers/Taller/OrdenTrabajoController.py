
from flask import jsonify, request
from Services.Taller.OrdenTrabajoService import OrdenTrabajoService


class OrdenTrabajoController:

    @staticmethod
    def show():
        data = OrdenTrabajoService.show()
        return jsonify(data), 200

    @staticmethod
    def get_by_id(id_orden):
        data = OrdenTrabajoService.get_by_id(id_orden)

        if not data:
            return jsonify({
                "error": "Orden de trabajo no encontrada"
            }), 404

        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = OrdenTrabajoService.add(data)
        return jsonify(respuesta), estado

    @staticmethod
    def update(id_orden):
        data = request.get_json() or {}
        respuesta, estado = OrdenTrabajoService.update(id_orden, data)
        return jsonify(respuesta), estado

    @staticmethod
    def delete(id_orden):
        respuesta, estado = OrdenTrabajoService.delete(id_orden)
        return jsonify(respuesta), estado
