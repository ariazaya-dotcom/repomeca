from flask import Blueprint
from Controllers.Taller.DetalleRepuestoController import DetalleRepuestoController

detalle_repuesto_bp = Blueprint('detalle_repuesto_bp', __name__)

@detalle_repuesto_bp.route('/orden/<int:id_orden>', methods=['GET'], strict_slashes=False)
def show_by_orden(id_orden):
    return DetalleRepuestoController.show_by_orden(id_orden)

@detalle_repuesto_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return DetalleRepuestoController.add()
