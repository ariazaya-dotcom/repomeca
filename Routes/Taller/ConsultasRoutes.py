from datetime import datetime
from flask import Blueprint, jsonify, request
from Controllers.Taller.ConsultasController import ConsultasController

consultas_bp = Blueprint('consultas', __name__)


@consultas_bp.route('/historial-motocicleta/<int:id_motocicleta>', methods=['GET'])
def historial_motocicleta(id_motocicleta):
    datos = ConsultasController.historial_motocicleta(id_motocicleta)
    return jsonify(datos), 200


@consultas_bp.route('/historial-cliente/<int:id_cliente>', methods=['GET'])
def historial_cliente(id_cliente):
    datos = ConsultasController.historial_cliente(id_cliente)
    return jsonify(datos), 200


@consultas_bp.route('/ordenes-pendientes', methods=['GET'])
def ordenes_pendientes():
    datos = ConsultasController.ordenes_pendientes()
    return jsonify(datos), 200


@consultas_bp.route('/servicios-periodo', methods=['GET'])
def servicios_periodo():
    fecha_inicio = request.args.get('desde')
    fecha_fin = request.args.get('hasta')

    if not fecha_inicio or not fecha_fin:
        return jsonify({
            'error': 'Debe proporcionar las fechas desde y hasta'
        }), 400

    try:
        inicio = datetime.strptime(fecha_inicio, '%Y-%m-%d').date()
        fin = datetime.strptime(fecha_fin, '%Y-%m-%d').date()
    except ValueError:
        return jsonify({
            'error': 'Las fechas deben tener el formato AAAA-MM-DD'
        }), 400

    if inicio > fin:
        return jsonify({
            'error': 'La fecha inicial no puede ser posterior a la fecha final'
        }), 400

    datos = ConsultasController.servicios_periodo(fecha_inicio, fecha_fin)
    return jsonify(datos), 200


@consultas_bp.route('/repuestos-orden/<int:id_orden>', methods=['GET'])
def repuestos_orden(id_orden):
    datos = ConsultasController.repuestos_orden(id_orden)
    return jsonify(datos), 200


@consultas_bp.route('/mecanicos-orden/<int:id_orden>', methods=['GET'])
def mecanicos_orden(id_orden):
    datos = ConsultasController.mecanicos_orden(id_orden)
    return jsonify(datos), 200


@consultas_bp.route('/costo-orden/<int:id_orden>', methods=['GET'])
def costo_orden(id_orden):
    datos = ConsultasController.costo_orden(id_orden)

    if not datos:
        return jsonify({'error': 'Orden no encontrada'}), 404

    return jsonify(datos), 200


@consultas_bp.route('/motocicletas-pendientes', methods=['GET'])
def motocicletas_pendientes():
    datos = ConsultasController.motocicletas_pendientes()
    return jsonify(datos), 200