from flask import Blueprint
from Controllers.Taller.MotocicletaController import MotocicletaController

motocicleta_bp = Blueprint('motocicleta_bp', __name__)

@motocicleta_bp.route('/', methods=['GET'], strict_slashes=False)
def show():
    return MotocicletaController.show()

@motocicleta_bp.route('/<int:id_motocicleta>', methods=['GET'], strict_slashes=False)
def get_by_id(id_motocicleta):
    return MotocicletaController.get_by_id(id_motocicleta)

@motocicleta_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return MotocicletaController.add()

@motocicleta_bp.route('/<int:id_motocicleta>', methods=['PUT', 'PATCH'], strict_slashes=False)
def update(id_motocicleta):
    return MotocicletaController.update(id_motocicleta)

@motocicleta_bp.route('/<int:id_motocicleta>', methods=['DELETE'], strict_slashes=False)
def delete(id_motocicleta):
    return MotocicletaController.delete(id_motocicleta)
