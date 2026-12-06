from flask import Flask, jsonify, send_from_directory, request, redirect
from flask_mysqldb import MySQL
from Config import Config


from Routes.Taller.ClienteRoutes import cliente_bp
from Routes.Taller.MotocicletaRoutes import motocicleta_bp
from Routes.Taller.MecanicoRoutes import mecanico_bp
from Routes.Taller.ServicioRoutes import servicio_bp
from Routes.Taller.RepuestoRoutes import repuesto_bp
from Routes.Taller.OrdenTrabajoRoutes import orden_trabajo_bp
from Routes.Taller.DetalleServicioRoutes import detalle_servicio_bp
from Routes.Taller.DetalleRepuestoRoutes import detalle_repuesto_bp

from Routes.Taller.ConsultasRoutes import consultas_bp


app = Flask(__name__)
app.url_map.strict_slashes = False
app.config.from_object(Config)

mysql = MySQL(app)
app.mysql = mysql

# Endpoints base

# Endpoints del taller de motocicletas
app.register_blueprint(cliente_bp, url_prefix='/api/taller/clientes')
app.register_blueprint(motocicleta_bp, url_prefix='/api/taller/motocicletas')
app.register_blueprint(mecanico_bp, url_prefix='/api/taller/mecanicos')
app.register_blueprint(servicio_bp, url_prefix='/api/taller/servicios')
app.register_blueprint(repuesto_bp, url_prefix='/api/taller/repuestos')
app.register_blueprint(orden_trabajo_bp, url_prefix='/api/taller/ordenes')
app.register_blueprint(detalle_servicio_bp, url_prefix='/api/taller/detalle-servicios')
app.register_blueprint(detalle_repuesto_bp, url_prefix='/api/taller/detalle-repuestos')

app.register_blueprint(consultas_bp, url_prefix='/api/taller/consultas')

@app.after_request
def add_cors_headers(response):
    response.headers['Access-Control-Allow-Origin'] = '*'
    response.headers['Access-Control-Allow-Headers'] = 'Content-Type,Authorization'
    response.headers['Access-Control-Allow-Methods'] = 'GET,PUT,POST,DELETE,PATCH,OPTIONS'
    return response

@app.route('/', methods=['GET'])
def index():
    return jsonify({"status": "online"}), 200

@app.route('/swagger-taller.json', methods=['GET'])
def get_swagger_taller_json():
    return send_from_directory('.', 'swagger_taller.json')

@app.route('/docs', methods=['GET'])
@app.route('/docs/', methods=['GET'])
@app.route('/docs/<path:path>', methods=['GET'])
def redirect_docs(path=None):
    destino = '/docs-taller/' + path if path else '/docs-taller/'
    return redirect(destino)

@app.route('/docs-taller', methods=['GET'])
def redirect_docs_taller():
    return redirect('/docs-taller/')

@app.route('/docs-taller/', methods=['GET'])
@app.route('/docs-taller/<path:path>', methods=['GET'])
def get_swagger_taller_ui(path='index.html'):
    return send_from_directory('swagger-ui', path)



if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
