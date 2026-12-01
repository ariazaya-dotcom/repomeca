
from flask import jsonify, request
from Services.Taller.RepuestoService import RepuestoService


class RepuestoController:

    @staticmethod
    def show():
        data = RepuestoService.show()
        return jsonify(data), 200

    @staticmethod
    def get_by_id(id_repuesto):
        data = RepuestoService.get_by_id(id_repuesto)

        if not data:
            return jsonify({
                "error": "Repuesto no encontrado"
            }), 404

        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = RepuestoService.add(data)
        return jsonify(respuesta), estado

    @staticmethod
    def update(id_repuesto):
        data = request.get_json() or {}
        respuesta, estado = RepuestoService.update(id_repuesto, data)
        return jsonify(respuesta), estado

    @staticmethod
    def delete(id_repuesto):
        respuesta, estado = RepuestoService.delete(id_repuesto)
        return jsonify(respuesta), estado
