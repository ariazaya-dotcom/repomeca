
from flask import jsonify, request
from Services.Taller.MotocicletaService import MotocicletaService


class MotocicletaController:

    @staticmethod
    def show():
        data = MotocicletaService.show()
        return jsonify(data), 200

    @staticmethod
    def get_by_id(id_motocicleta):
        data = MotocicletaService.get_by_id(id_motocicleta)

        if not data:
            return jsonify({
                "error": "Motocicleta no encontrada"
            }), 404

        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = MotocicletaService.add(data)
        return jsonify(respuesta), estado

    @staticmethod
    def update(id_motocicleta):
        data = request.get_json() or {}
        respuesta, estado = MotocicletaService.update(
            id_motocicleta, data
        )
        return jsonify(respuesta), estado

    @staticmethod
    def delete(id_motocicleta):
        respuesta, estado = MotocicletaService.delete(id_motocicleta)
        return jsonify(respuesta), estado
