from flask import Blueprint
from Controllers.Taller.MecanicoController import MecanicoController

mecanico_bp = Blueprint('mecanico_bp', __name__)

@mecanico_bp.route('/', methods=['GET'], strict_slashes=False)
def show():
    return MecanicoController.show()

@mecanico_bp.route('/<int:id_mecanico>', methods=['GET'], strict_slashes=False)
def get_by_id(id_mecanico):
    return MecanicoController.get_by_id(id_mecanico)

@mecanico_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return MecanicoController.add()

@mecanico_bp.route('/<int:id_mecanico>', methods=['PUT', 'PATCH'], strict_slashes=False)
def update(id_mecanico):
    return MecanicoController.update(id_mecanico)

@mecanico_bp.route('/<int:id_mecanico>', methods=['DELETE'], strict_slashes=False)
def delete(id_mecanico):
    return MecanicoController.delete(id_mecanico)
