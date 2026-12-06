import 'dart:convert';
import 'package:http/http.dart' as http;

class TallerService {
  static const String baseUrl =
      'https://repomeca-api.onrender.com/api/taller';
  static const Duration _timeout = Duration(seconds: 90);

  static dynamic _decodificar(http.Response respuesta) {
    if (respuesta.body.isEmpty) {
      if (respuesta.statusCode >= 200 && respuesta.statusCode < 300) {
        return null;
      }
      throw Exception(
        'Error ${respuesta.statusCode}: el servidor devolvió una respuesta vacía',
      );
    }

    dynamic datos;
    try {
      datos = jsonDecode(respuesta.body);
    } catch (_) {
      throw Exception(
        'El servidor devolvió una respuesta no válida (HTTP ${respuesta.statusCode})',
      );
    }

    if (respuesta.statusCode >= 200 && respuesta.statusCode < 300) {
      return datos;
    }

    String mensaje = 'Error ${respuesta.statusCode}';

    if (datos is Map) {
      mensaje = datos['error']?.toString() ??
          datos['mensaje']?.toString() ??
          datos['message']?.toString() ??
          mensaje;
    }

    throw Exception(mensaje);
  }

  static Future<dynamic> consultar(
    String ruta, {
    Map<String, String>? parametros,
  }) async {
    var uri = Uri.parse('$baseUrl$ruta');

    if (parametros != null) {
      uri = uri.replace(queryParameters: parametros);
    }

    final respuesta = await http.get(uri).timeout(_timeout);
    return _decodificar(respuesta);
  }

  static Future<dynamic> crear(
    String ruta,
    Map<String, dynamic> datos,
  ) async {
    final respuesta = await http.post(
      Uri.parse('$baseUrl$ruta'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode(datos),
    ).timeout(_timeout);

    return _decodificar(respuesta);
  }

  static Future<dynamic> actualizar(
    String ruta,
    Map<String, dynamic> datos,
  ) async {
    final respuesta = await http.put(
      Uri.parse('$baseUrl$ruta'),
      headers: {'Content-Type': 'application/json'},
      body: jsonEncode(datos),
    ).timeout(_timeout);

    return _decodificar(respuesta);
  }

  static Future<dynamic> eliminar(String ruta) async {
    final respuesta = await http.delete(
      Uri.parse('$baseUrl$ruta'),
    ).timeout(_timeout);

    return _decodificar(respuesta);
  }

  static List<dynamic> convertirLista(dynamic datos) {
    if (datos is List) return datos;

    if (datos is Map) {
      for (final clave in ['value', 'data', 'results', 'items']) {
        if (datos[clave] is List) {
          return datos[clave] as List<dynamic>;
        }
      }

      return [datos];
    }

    return [];
  }
}
