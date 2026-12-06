# RepoMeca — API de gestión de taller de motocicletas

API REST desarrollada con Flask y MySQL para administrar clientes, motocicletas, mecánicos, servicios, repuestos y órdenes de trabajo.

## Tecnologías

- Python 3
- Flask
- Flask-MySQLdb
- MySQL (Aiven compatible)
- python-dotenv
- Gunicorn (servidor de producción)

## Funcionalidades

- CRUD de clientes, motocicletas, mecánicos, servicios, repuestos y órdenes de trabajo.
- Registro de servicios y repuestos asociados a una orden.
- Descuento de inventario al registrar repuestos y actualización del costo total de la orden.
- Consultas de historial, órdenes pendientes, costos y actividad por periodo.


## Reglas de negocio adicionales

El sistema RepoMeca implementa las siguientes reglas para garantizar la integridad de la información y el correcto funcionamiento del taller:

1. **Documentos únicos de clientes:** no se permite registrar dos clientes con el mismo número de documento.
2. **Placas únicas:** cada motocicleta debe tener una placa diferente.
3. **Uso de recursos activos:** solamente se pueden agregar a una orden servicios, mecánicos y repuestos que se encuentren activos.
4. **Cantidades válidas:** las cantidades de servicios y repuestos deben ser números enteros mayores que cero.
5. **Control de inventario:** no se permite registrar una cantidad de repuestos superior a las unidades disponibles. Al registrar el repuesto, el sistema descuenta automáticamente la cantidad utilizada.

### Reglas complementarias

- No se pueden agregar servicios ni repuestos a órdenes finalizadas o canceladas.
- Al cancelar una orden, el inventario de los repuestos asociados se restituye dentro de la misma transacción.
- No se permite modificar una orden que ya esté finalizada o cancelada.
- Una orden no puede finalizarse si no tiene servicios registrados.
- El costo total de la orden se actualiza automáticamente con los subtotales de servicios y repuestos.
- No se permite eliminar registros que tengan relaciones asociadas que impidan su eliminación.

## Requisitos

- Python 3.10 o superior (se recomienda Python 3.13).
- MySQL 8 compatible.
- Git.

## Instalación local (Windows PowerShell)

Desde la carpeta raíz del repositorio:

```powershell
py -3.13 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

Si PowerShell bloquea la activación del entorno, abre una sesión permitida por la política del equipo o ejecuta la activación con los permisos autorizados por tu institución. No es necesario ejecutar los archivos de `Routes` directamente: inicia la aplicación desde `app.py`.

## Configuración de variables de entorno

Crea un archivo `.env` en la raíz (no lo subas a Git). Configura:

```dotenv
MYSQL_HOST=localhost
MYSQL_USER=root
MYSQL_PASSWORD=tu_clave
MYSQL_DB=defaultdb
MYSQL_PORT=3306
MYSQL_SSL_CA=ca.pem
```

Para una conexión remota Aiven, configura los datos entregados por Aiven y coloca su certificado CA en la ruta indicada por `MYSQL_SSL_CA`. El certificado y el archivo `.env` son secretos: no deben publicarse en GitHub.

En Render, configura las mismas variables como variables de entorno privadas. Para SSL puedes pegar el contenido PEM completo en `MYSQL_SSL_CA_CERT`; la aplicación lo guarda temporalmente para configurar la conexión TLS. No publiques el certificado en el repositorio.

## Base de datos

El script inicial está en `db/ADSO3294089.sql`. Está preparado para crear las ocho tablas del taller en la base `defaultdb` e insertar registros de demostración.

**Advertencia:** el script incluye datos de ejemplo y no está diseñado para importarse repetidamente sobre una base que ya contiene información. Haz una copia de seguridad antes de ejecutarlo en una base existente. En Aiven, verifica primero que el nombre de la base configurado sea el correcto.

## Ejecutar localmente

```powershell
python app.py
```

La API queda disponible en `http://127.0.0.1:5000`.

- Estado: `GET /`
- Documentacion interactiva: `/docs-taller/`.
- Especificacion OpenAPI: `/swagger-taller.json`.

## Rutas principales del taller

| Recurso | Ruta base | Métodos |
|---|---|---|
| Clientes | `/api/taller/clientes` | GET, POST, GET por ID, PUT/PATCH, DELETE |
| Motocicletas | `/api/taller/motocicletas` | GET, POST, GET por ID, PUT/PATCH, DELETE |
| Mecánicos | `/api/taller/mecanicos` | GET, POST, GET por ID, PUT/PATCH, DELETE |
| Servicios | `/api/taller/servicios` | GET, POST, GET por ID, PUT/PATCH, DELETE |
| Repuestos | `/api/taller/repuestos` | GET, POST, GET por ID, PUT/PATCH, DELETE |
| Órdenes | `/api/taller/ordenes` | GET, POST, GET por ID, PUT/PATCH, DELETE |
| Detalle de servicios | `/api/taller/detalle-servicios` | POST, GET por orden |
| Detalle de repuestos | `/api/taller/detalle-repuestos` | POST, GET por orden |
| Consultas | `/api/taller/consultas` | GET |

Las rutas de detalle permiten agregar líneas a una orden; el costo total se recalcula en el servidor. Al agregar un repuesto, el inventario se descuenta dentro de la misma operación.

## Despliegue en Render

El repositorio incluye `render.yaml` para crear un servicio web Python:

1. En Render, crea un Blueprint nuevo y conecta este repositorio.
2. Configura las variables privadas `MYSQL_HOST`, `MYSQL_USER`, `MYSQL_PASSWORD`, `MYSQL_DB`, `MYSQL_PORT` y `MYSQL_SSL_CA_CERT` con los datos de Aiven.
3. Confirma el despliegue. Render instalará `requirements.txt` y ejecutará Gunicorn.
4. Comprueba la ruta raíz del servicio: debe responder `{"status":"online"}`.
5. Prueba después las rutas GET de consulta antes de ejecutar operaciones que creen, actualicen o eliminen registros.

No agregues credenciales, certificados, archivos `.env` ni volcados con datos privados al repositorio.

## Estado de validación conocido

En pruebas manuales anteriores se verificaron las operaciones CRUD de clientes y motocicletas contra la base conectada. Las rutas GET de los recursos del taller y varias consultas también respondieron. Las pruebas de mecánicos quedaron pendientes de repetirse en el entorno local correcto; no se debe asumir que todo el CRUD está validado hasta completar esas pruebas.

## Seguridad y buenas prácticas

- Mantén `.env` y certificados fuera del control de versiones.
- Usa variables privadas de Render para las credenciales.
- No ejecutes el SQL de inicialización repetidamente sobre una base con datos.
- Antes de probar DELETE, usa registros de prueba que no estén relacionados con órdenes.
- Ejecuta la aplicación desde `app.py`, no desde módulos individuales de rutas.

## Modelo relacional

El modelo del taller utiliza ocho entidades y sus relaciones principales:

```mermaid
erDiagram
    CLIENTES ||--o{ MOTOCICLETAS : posee
    MOTOCICLETAS ||--o{ ORDENES_TRABAJO : ingresa
    ORDENES_TRABAJO ||--o{ DETALLE_SERVICIOS : contiene
    SERVICIOS ||--o{ DETALLE_SERVICIOS : corresponde
    MECANICOS ||--o{ DETALLE_SERVICIOS : realiza
    ORDENES_TRABAJO ||--o{ DETALLE_REPUESTOS : utiliza
    REPUESTOS ||--o{ DETALLE_REPUESTOS : registra
```

El script `db/ADSO3294089.sql` define las claves primarias, claves foráneas y restricciones de unicidad. También crea datos de demostración; los repuestos incluidos en las órdenes de ejemplo se descuentan del inventario inicial.

## Arquitectura por capas

- **Models/Taller:** representa las entidades del taller.
- **Routes/Taller:** declara las rutas y métodos HTTP.
- **Controllers/Taller:** recibe las solicitudes, invoca los servicios y coordina las respuestas HTTP.
- **Services/Taller:** contiene las consultas SQL, valida los datos y aplica las reglas de negocio.
- **Services/dbUtils.py:** serializa los resultados de MySQL para responder en JSON.
- **app.py:** configura Flask, MySQL, CORS y registra los blueprints.

La aplicación Flutter consume exclusivamente la API mediante `frontend/lib/services/taller_service.dart`; no contiene credenciales ni conexiones directas a MySQL.

## Consultas relacionadas disponibles

La API implementa ocho consultas de negocio:

1. `GET /api/taller/consultas/historial-motocicleta/{id_motocicleta}`
2. `GET /api/taller/consultas/historial-cliente/{id_cliente}`
3. `GET /api/taller/consultas/ordenes-pendientes`
4. `GET /api/taller/consultas/servicios-periodo?desde=AAAA-MM-DD&hasta=AAAA-MM-DD` (recaudo de órdenes finalizadas).
5. `GET /api/taller/consultas/repuestos-orden/{id_orden}`
6. `GET /api/taller/consultas/mecanicos-orden/{id_orden}`
7. `GET /api/taller/consultas/costo-orden/{id_orden}`
8. `GET /api/taller/consultas/motocicletas-pendientes`

## Ejecutar y validar Flutter

Desde la carpeta raíz:

```powershell
cd frontend
flutter pub get
flutter analyze
flutter test --reporter expanded
flutter run -d chrome
```

El panel principal adapta la navegación a pantallas pequeñas mediante un menú lateral desplegable y conserva la barra lateral en pantallas amplias. Los módulos permiten consultar y gestionar los recursos mediante la API.

## Evidencias para la socialización

Antes de la entrega final, captura evidencias propias del entorno funcionando:

- Diagrama entidad-relación y tablas en MySQL.
- Estructura de carpetas por capas en Flask.
- Swagger con operaciones y consultas.
- Una consulta relacionada ejecutada desde Swagger.
- Registro de una motocicleta desde Flutter y su consulta posterior en la API.
- Una orden con servicios y repuestos, mostrando el costo calculado y el inventario actualizado.
- Video corto mostrando el recorrido Flutter → Flask → MySQL.

Las capturas y el video deben generarse durante la demostración real; no se incluyen evidencias ficticias en este repositorio.
