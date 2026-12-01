from flask import Blueprint
from Controllers.Taller.DetalleServicioController import DetalleServicioController

detalle_servicio_bp = Blueprint('detalle_servicio_bp', __name__)

@detalle_servicio_bp.route('/orden/<int:id_orden>', methods=['GET'], strict_slashes=False)
def show_by_orden(id_orden):
    return DetalleServicioController.show_by_orden(id_orden)

@detalle_servicio_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return DetalleServicioController.add()
