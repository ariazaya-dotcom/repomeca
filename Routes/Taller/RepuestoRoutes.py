from flask import Blueprint
from Controllers.Taller.RepuestoController import RepuestoController

repuesto_bp = Blueprint('repuesto_bp', __name__)

@repuesto_bp.route('/', methods=['GET'], strict_slashes=False)
def show():
    return RepuestoController.show()

@repuesto_bp.route('/<int:id_repuesto>', methods=['GET'], strict_slashes=False)
def get_by_id(id_repuesto):
    return RepuestoController.get_by_id(id_repuesto)

@repuesto_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return RepuestoController.add()

@repuesto_bp.route('/<int:id_repuesto>', methods=['PUT', 'PATCH'], strict_slashes=False)
def update(id_repuesto):
    return RepuestoController.update(id_repuesto)

@repuesto_bp.route('/<int:id_repuesto>', methods=['DELETE'], strict_slashes=False)
def delete(id_repuesto):
    return RepuestoController.delete(id_repuesto)
