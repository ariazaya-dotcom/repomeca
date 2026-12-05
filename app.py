from flask import Flask, jsonify, send_from_directory, request, redirect
from flask_mysqldb import MySQL
from Config import Config

from Routes.persona_bp import persona_bp
from Routes.aprendiz_bp import apr_bp
from Routes.instructor_bp import instructor_bp
from Routes.matricula_bp import matricula_bp
from Routes.curso_bp import curso_bp
from Routes.imparte_bp import imparte_bp
from Routes.evaluacion_bp import evaluacion_bp
from Routes.matEva_bp import mat_eva_bp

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
app.register_blueprint(persona_bp, url_prefix='/api/persona')
app.register_blueprint(apr_bp, url_prefix='/api/aprendiz')
app.register_blueprint(instructor_bp, url_prefix='/api/instructor')
app.register_blueprint(matricula_bp, url_prefix='/api/matricula')
app.register_blueprint(curso_bp, url_prefix='/api/curso')
app.register_blueprint(imparte_bp, url_prefix='/api/imparte')
app.register_blueprint(evaluacion_bp, url_prefix='/api/evaluacion')
app.register_blueprint(mat_eva_bp, url_prefix='/api/mat-eva')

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

@app.route('/swagger.json', methods=['GET'])
def get_swagger_json():
    return send_from_directory('.', 'swagger.json')

@app.route('/swagger-taller.json', methods=['GET'])
def get_swagger_taller_json():
    return send_from_directory('.', 'swagger_taller.json')

@app.route('/docs', methods=['GET'])
def redirect_docs():
    return redirect('/docs/')

@app.route('/docs/', methods=['GET'])
@app.route('/docs/<path:path>', methods=['GET'])
def get_swagger_ui(path='index.html'):
    return send_from_directory('swagger-ui', path)

@app.route('/docs-taller', methods=['GET'])
def redirect_docs_taller():
    return redirect('/docs-taller/')

@app.route('/docs-taller/', methods=['GET'])
@app.route('/docs-taller/<path:path>', methods=['GET'])
def get_swagger_taller_ui(path='index.html'):
    return send_from_directory('swagger-ui', path)



if __name__ == '__main__':
    app.run(debug=True, port=5000, host='0.0.0.0')
