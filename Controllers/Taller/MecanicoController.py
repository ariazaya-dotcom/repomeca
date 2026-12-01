
from flask import jsonify, request
from Services.Taller.MecanicoService import MecanicoService


class MecanicoController:

    @staticmethod
    def show():
        data = MecanicoService.show()
        return jsonify(data), 200

    @staticmethod
    def get_by_id(id_mecanico):
        data = MecanicoService.get_by_id(id_mecanico)

        if not data:
            return jsonify({
                "error": "Mecánico no encontrado"
            }), 404

        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = MecanicoService.add(data)
        return jsonify(respuesta), estado

    @staticmethod
    def update(id_mecanico):
        data = request.get_json() or {}
        respuesta, estado = MecanicoService.update(id_mecanico, data)
        return jsonify(respuesta), estado

    @staticmethod
    def delete(id_mecanico):
        respuesta, estado = MecanicoService.delete(id_mecanico)
        return jsonify(respuesta), estado
