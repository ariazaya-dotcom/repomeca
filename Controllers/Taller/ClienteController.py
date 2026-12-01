
from flask import jsonify, request
from Services.Taller.ClienteService import ClienteService


class ClienteController:

    @staticmethod
    def show():
        data = ClienteService.show()
        return jsonify(data), 200

    @staticmethod
    def get_by_id(id_cliente):
        data = ClienteService.get_by_id(id_cliente)

        if not data:
            return jsonify({
                "error": "Cliente no encontrado"
            }), 404

        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = ClienteService.add(data)
        return jsonify(respuesta), estado

    @staticmethod
    def update(id_cliente):
        data = request.get_json() or {}
        respuesta, estado = ClienteService.update(id_cliente, data)
        return jsonify(respuesta), estado

    @staticmethod
    def delete(id_cliente):
        respuesta, estado = ClienteService.delete(id_cliente)
        return jsonify(respuesta), estado
