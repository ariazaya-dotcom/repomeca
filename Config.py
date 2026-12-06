import os
import tempfile
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = os.path.abspath(os.path.dirname(__file__))


def obtener_certificado_ssl():
    """
    Permite usar un certificado CA desde un archivo local (MYSQL_SSL_CA)
    o desde una variable privada (MYSQL_SSL_CA_CERT), útil en Render.
    """
    certificado = os.getenv('MYSQL_SSL_CA_CERT')

    if certificado:
        ruta_certificado = os.path.join(
            tempfile.gettempdir(),
            'repomeca-aiven-ca.pem'
        )
        with open(ruta_certificado, 'w', encoding='utf-8') as archivo:
            archivo.write(certificado.strip() + '\n')
        return ruta_certificado

    ca_file = os.getenv('MYSQL_SSL_CA', 'ca.pem')
    return ca_file if os.path.isabs(ca_file) else os.path.join(BASE_DIR, ca_file)


class Config:

    MYSQL_HOST = os.getenv('MYSQL_HOST')
    MYSQL_USER = os.getenv('MYSQL_USER')
    MYSQL_PASSWORD = os.getenv('MYSQL_PASSWORD')
    MYSQL_DB = os.getenv('MYSQL_DB')
    MYSQL_PORT = int(os.getenv('MYSQL_PORT', 3306))
    MYSQL_CURSORCLASS = 'DictCursor'

    # SSL para Aiven y otros servidores MySQL remotos.
    MYSQL_CUSTOM_OPTIONS = {}
    ca_path = obtener_certificado_ssl()

    if os.path.exists(ca_path) and MYSQL_HOST not in ('localhost', '127.0.0.1', None):
        MYSQL_CUSTOM_OPTIONS['ssl'] = {'ca': ca_path}
