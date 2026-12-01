from flask import Blueprint
from Controllers.Taller.ClienteController import ClienteController

cliente_bp = Blueprint('cliente_bp', __name__)

@cliente_bp.route('/', methods=['GET'], strict_slashes=False)
def show():
    return ClienteController.show()

@cliente_bp.route('/<int:id_cliente>', methods=['GET'], strict_slashes=False)
def get_by_id(id_cliente):
    return ClienteController.get_by_id(id_cliente)

@cliente_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return ClienteController.add()

@cliente_bp.route('/<int:id_cliente>', methods=['PUT', 'PATCH'], strict_slashes=False)
def update(id_cliente):
    return ClienteController.update(id_cliente)

@cliente_bp.route('/<int:id_cliente>', methods=['DELETE'], strict_slashes=False)
def delete(id_cliente):
    return ClienteController.delete(id_cliente)
