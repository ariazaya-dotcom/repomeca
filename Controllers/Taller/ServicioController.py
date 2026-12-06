
from flask import jsonify, request
from Services.Taller.ServicioService import ServicioService


class ServicioController:

    @staticmethod
    def show():
        data = ServicioService.show()
        return jsonify(data), 200

    @staticmethod
    def get_by_id(id_servicio):
        data = ServicioService.get_by_id(id_servicio)

        if not data:
            return jsonify({
                "error": "Servicio no encontrado"
            }), 404

        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = ServicioService.add(data)
        return jsonify(respuesta), estado

    @staticmethod
    def update(id_servicio):
        data = request.get_json() or {}
        respuesta, estado = ServicioService.update(id_servicio, data)
        return jsonify(respuesta), estado

    @staticmethod
    def delete(id_servicio):
        respuesta, estado = ServicioService.delete(id_servicio)
        return jsonify(respuesta), estado
