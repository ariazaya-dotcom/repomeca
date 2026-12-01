from flask import Blueprint
from Controllers.Taller.ServicioController import ServicioController

servicio_bp = Blueprint('servicio_bp', __name__)

@servicio_bp.route('/', methods=['GET'], strict_slashes=False)
def show():
    return ServicioController.show()

@servicio_bp.route('/<int:id_servicio>', methods=['GET'], strict_slashes=False)
def get_by_id(id_servicio):
    return ServicioController.get_by_id(id_servicio)

@servicio_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return ServicioController.add()

@servicio_bp.route('/<int:id_servicio>', methods=['PUT', 'PATCH'], strict_slashes=False)
def update(id_servicio):
    return ServicioController.update(id_servicio)

@servicio_bp.route('/<int:id_servicio>', methods=['DELETE'], strict_slashes=False)
def delete(id_servicio):
    return ServicioController.delete(id_servicio)
