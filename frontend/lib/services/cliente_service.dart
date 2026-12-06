import 'dart:convert';
import 'package:http/http.dart' as http;

class ClienteService {
  static const String baseUrl =
      'https://repomeca-api.onrender.com/api/taller';

  static Future<List<dynamic>> obtenerClientes() async {
    final respuesta = await http.get(
      Uri.parse('$baseUrl/clientes'),
    );

    if (respuesta.statusCode == 200) {
      final datos = jsonDecode(respuesta.body);

      if (datos is List) {
        return datos;
      }

      if (datos is Map<String, dynamic> && datos['value'] is List) {
        return datos['value'] as List<dynamic>;
      }

      throw FormatException('Formato de respuesta inesperado');
    } else {
      throw Exception(
        'Error al consultar clientes: ${respuesta.statusCode}',
      );
    }
  }
}
