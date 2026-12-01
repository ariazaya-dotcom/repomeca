
from flask import jsonify, request
from Services.Taller.DetalleRepuestoService import DetalleRepuestoService


class DetalleRepuestoController:

    @staticmethod
    def show_by_orden(id_orden):
        data = DetalleRepuestoService.show_by_orden(id_orden)
        return jsonify(data), 200

    @staticmethod
    def add():
        data = request.get_json() or {}
        respuesta, estado = DetalleRepuestoService.add(data)
        return jsonify(respuesta), estado
