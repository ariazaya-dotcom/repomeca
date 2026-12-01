
from flask import jsonify, request
from Services.Taller.DetalleServicioService import DetalleServicioService


class DetalleServicioController:

    @staticmethod
    def show_by_orden(id_orden):
        data = DetalleServicioService.show_by_orden(id_orden)
        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = DetalleServicioService.add(data)
        return jsonify(respuesta), estado
