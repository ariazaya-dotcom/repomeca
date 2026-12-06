
from flask import Blueprint
from Controllers.Taller.OrdenTrabajoController import OrdenTrabajoController

orden_trabajo_bp = Blueprint('orden_trabajo_bp', __name__)


@orden_trabajo_bp.route('/', methods=['GET'], strict_slashes=False)
def show():
    return OrdenTrabajoController.show()


@orden_trabajo_bp.route('/<int:id_orden>', methods=['GET'], strict_slashes=False)
def get_by_id(id_orden):
    return OrdenTrabajoController.get_by_id(id_orden)


@orden_trabajo_bp.route('/', methods=['POST'], strict_slashes=False)
def add():
    return OrdenTrabajoController.add()


@orden_trabajo_bp.route('/<int:id_orden>', methods=['PUT', 'PATCH'], strict_slashes=False)
def update(id_orden):
    return OrdenTrabajoController.update(id_orden)


@orden_trabajo_bp.route('/<int:id_orden>', methods=['DELETE'], strict_slashes=False)
def delete(id_orden):
    return OrdenTrabajoController.delete(id_orden)
