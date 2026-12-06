import 'package:material_ui/material_ui.dart';

import '../services/taller_service.dart';
import 'orden_detalle_screen.dart';

class CampoModulo {
  final String clave;
  final String etiqueta;
  final bool numerico;
  final bool obligatorio;

  const CampoModulo(
    this.clave,
    this.etiqueta, {
    this.numerico = false,
    this.obligatorio = false,
  });
}

class ModuloConfig {
  final String nombre;
  final String ruta;
  final String idKey;
  final String tituloKey;
  final List<String> resumenKeys;
  final List<CampoModulo> campos;

  const ModuloConfig({
    required this.nombre,
    required this.ruta,
    required this.idKey,
    required this.tituloKey,
    required this.resumenKeys,
    required this.campos,
  });

  static ModuloConfig porIndice(int indice) {
    switch (indice) {
      case 1:
        return const ModuloConfig(
          nombre: 'Clientes',
          ruta: '/clientes',
          idKey: 'id_cliente',
          tituloKey: 'nombres',
          resumenKeys: ['apellidos', 'documento', 'telefono'],
          campos: [
            CampoModulo('nombres', 'Nombres', obligatorio: true),
            CampoModulo('apellidos', 'Apellidos', obligatorio: true),
            CampoModulo('documento', 'Documento', obligatorio: true),
            CampoModulo('telefono', 'Teléfono', obligatorio: true),
            CampoModulo('correo', 'Correo electrónico'),
            CampoModulo('direccion', 'Dirección'),
          ],
        );
      case 2:
        return const ModuloConfig(
          nombre: 'Motocicletas',
          ruta: '/motocicletas',
          idKey: 'id_motocicleta',
          tituloKey: 'placa',
          resumenKeys: ['marca', 'modelo', 'cilindraje', 'color'],
          campos: [
            CampoModulo('placa', 'Placa', obligatorio: true),
            CampoModulo('marca', 'Marca', obligatorio: true),
            CampoModulo('modelo', 'Modelo', obligatorio: true),
            CampoModulo('cilindraje', 'Cilindraje', numerico: true, obligatorio: true),
            CampoModulo('color', 'Color'),
            CampoModulo('anio', 'Año', numerico: true),
            CampoModulo(
              'id_cliente',
              'ID del cliente',
              numerico: true,
              obligatorio: true,
            ),
          ],
        );
      case 3:
        return const ModuloConfig(
          nombre: 'Órdenes de trabajo',
          ruta: '/ordenes',
          idKey: 'id_orden',
          tituloKey: 'id_orden',
          resumenKeys: ['id_motocicleta', 'estado', 'descripcion_problema'],
          campos: [
            CampoModulo(
              'id_motocicleta',
              'ID de la motocicleta',
              numerico: true,
              obligatorio: true,
            ),
            CampoModulo(
              'descripcion_problema',
              'Descripción del problema',
              obligatorio: true,
            ),
            CampoModulo('diagnostico', 'Diagnóstico'),
            CampoModulo('estado', 'Estado'),
            CampoModulo('fecha_entrega', 'Fecha de entrega (AAAA-MM-DD)'),
          ],
        );
      case 4:
        return const ModuloConfig(
          nombre: 'Mecánicos',
          ruta: '/mecanicos',
          idKey: 'id_mecanico',
          tituloKey: 'nombres',
          resumenKeys: ['apellidos', 'documento', 'telefono', 'especialidad'],
          campos: [
            CampoModulo('nombres', 'Nombres', obligatorio: true),
            CampoModulo('apellidos', 'Apellidos', obligatorio: true),
            CampoModulo('documento', 'Documento', obligatorio: true),
            CampoModulo('telefono', 'Teléfono'),
            CampoModulo('especialidad', 'Especialidad'),
            CampoModulo('estado', 'Estado'),
          ],
        );
      case 5:
        return const ModuloConfig(
          nombre: 'Servicios',
          ruta: '/servicios',
          idKey: 'id_servicio',
          tituloKey: 'nombre',
          resumenKeys: ['descripcion', 'precio', 'duracion_estimada', 'estado'],
          campos: [
            CampoModulo('nombre', 'Nombre del servicio', obligatorio: true),
            CampoModulo('descripcion', 'Descripción'),
            CampoModulo('precio', 'Precio', numerico: true, obligatorio: true),
            CampoModulo(
              'duracion_estimada',
              'Duración estimada',
              numerico: true,
            ),
            CampoModulo('estado', 'Estado'),
          ],
        );
      default:
        return const ModuloConfig(
          nombre: 'Repuestos',
          ruta: '/repuestos',
          idKey: 'id_repuesto',
          tituloKey: 'nombre',
          resumenKeys: [
            'referencia',
            'precio',
            'stock',
            'stock_minimo',
            'estado',
          ],
          campos: [
            CampoModulo('nombre', 'Nombre', obligatorio: true),
            CampoModulo('descripcion', 'Descripción'),
            CampoModulo('referencia', 'Referencia', obligatorio: true),
            CampoModulo('precio', 'Precio', numerico: true, obligatorio: true),
            CampoModulo(
              'stock',
              'Existencias',
              numerico: true,
              obligatorio: true,
            ),
            CampoModulo('stock_minimo', 'Stock mínimo', numerico: true),
            CampoModulo('estado', 'Estado'),
          ],
        );
    }
  }
}

class ModuloScreen extends StatefulWidget {
  final ModuloConfig config;

  const ModuloScreen({super.key, required this.config});

  @override
  State<ModuloScreen> createState() => _ModuloScreenState();
}

class _ModuloScreenState extends State<ModuloScreen> {
  late Future<List<dynamic>> registros;
  dynamic registroSeleccionado;
  final Color azul = const Color(0xFF1A62FE);
  final Color oscuro = const Color(0xFF0F294A);

  @override
  void initState() {
    super.initState();
    cargar();
  }

  void cargar() {
    registros = TallerService.consultar(widget.config.ruta)
        .then(TallerService.convertirLista);
  }

  void actualizarLista() {
    setState(cargar);
  }

  String valor(Map registro, String clave) {
    final dato = registro[clave];
    return dato == null ? '' : dato.toString();
  }

  Future<void> formulario({Map? registro}) async {
    final controladores = <String, TextEditingController>{};

    for (final campo in widget.config.campos) {
      controladores[campo.clave] = TextEditingController(
        text: registro == null ? '' : valor(registro, campo.clave),
      );
    }

    String? error;

    await showDialog(
      context: context,
      builder: (dialogContext) {
        return StatefulBuilder(
          builder: (context, refrescarDialogo) {
            return AlertDialog(
              title: Text(
                registro == null
                    ? 'Registrar ${widget.config.nombre}'
                    : 'Editar ${widget.config.nombre}',
              ),
              content: SizedBox(
                width: 430,
                child: SingleChildScrollView(
                  child: Column(
                    mainAxisSize: MainAxisSize.min,
                    children: [
                      ...widget.config.campos.map((campo) {
                        return Padding(
                          padding: const EdgeInsets.only(bottom: 12),
                          child: TextField(
                            controller: controladores[campo.clave],
                            keyboardType: campo.numerico
                                ? TextInputType.number
                                : TextInputType.text,
                            decoration: InputDecoration(
                              labelText: campo.etiqueta,
                              border: const OutlineInputBorder(),
                              isDense: true,
                            ),
                          ),
                        );
                      }),
                      if (error != null)
                        Text(error!, style: const TextStyle(color: Colors.red)),
                    ],
                  ),
                ),
              ),
              actions: [
                TextButton(
                  onPressed: () => Navigator.pop(dialogContext),
                  child: const Text('Cancelar'),
                ),
                ElevatedButton(
                  onPressed: () async {
                    final datos = <String, dynamic>{};

                    for (final campo in widget.config.campos) {
                      final texto = controladores[campo.clave]!.text.trim();

                      if (campo.obligatorio && texto.isEmpty) {
                        refrescarDialogo(() {
                          error = 'Completa el campo ${campo.etiqueta}';
                        });
                        return;
                      }

                      if (texto.isEmpty) continue;

                      if (campo.numerico) {
                        final numero = num.tryParse(texto);

                        if (numero == null) {
                          refrescarDialogo(() {
                            error = '${campo.etiqueta} debe ser numérico';
                          });
                          return;
                        }

                        datos[campo.clave] = numero;
                      } else {
                        datos[campo.clave] = texto;
                      }
                    }

                    try {
                      if (registro == null) {
                        await TallerService.crear(widget.config.ruta, datos);
                      } else {
                        final id = registro[widget.config.idKey];
                        await TallerService.actualizar(
                          '${widget.config.ruta}/$id',
                          datos,
                        );
                      }

                      if (!dialogContext.mounted) return;
                      Navigator.pop(dialogContext);

                      if (!mounted) return;
                      actualizarLista();

                      ScaffoldMessenger.of(context).showSnackBar(
                        const SnackBar(
                          content: Text('Registro guardado correctamente'),
                        ),
                      );
                    } catch (e) {
                      if (!dialogContext.mounted) return;
                      refrescarDialogo(() {
                        error = e.toString().replaceFirst('Exception: ', '');
                      });
                    }
                  },
                  child: const Text('Guardar'),
                ),
              ],
            );
          },
        );
      },
    );

    for (final controlador in controladores.values) {
      controlador.dispose();
    }
  }

  Future<void> eliminar(Map registro) async {
    final confirmar = await showDialog<bool>(
      context: context,
      builder: (context) => AlertDialog(
        title: const Text('Eliminar registro'),
        content: const Text('¿Seguro que deseas eliminar este registro?'),
        actions: [
          TextButton(
            onPressed: () => Navigator.pop(context, false),
            child: const Text('Cancelar'),
          ),
          ElevatedButton(
            onPressed: () => Navigator.pop(context, true),
            child: const Text('Eliminar'),
          ),
        ],
      ),
    );

    if (confirmar != true) return;

    try {
      await TallerService.eliminar(
        '${widget.config.ruta}/${registro[widget.config.idKey]}',
      );

      if (!mounted) return;
      actualizarLista();

      ScaffoldMessenger.of(context)
          .showSnackBar(const SnackBar(content: Text('Registro eliminado')));
    } catch (e) {
      if (!mounted) return;
      ScaffoldMessenger.of(context)
          .showSnackBar(SnackBar(content: Text(e.toString())));
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF7F9FC),
      appBar: AppBar(
        backgroundColor: oscuro,
        foregroundColor: Colors.white,
        title: Text(widget.config.nombre),
        actions: [
          IconButton(
            onPressed: actualizarLista,
            icon: const Icon(Icons.refresh),
            tooltip: 'Actualizar',
          ),
        ],
      ),
      floatingActionButton: FloatingActionButton.extended(
        backgroundColor: azul,
        foregroundColor: Colors.white,
        onPressed: () => formulario(),
        icon: const Icon(Icons.add),
        label: const Text('Nuevo registro'),
      ),
      body: FutureBuilder<List<dynamic>>(
        future: registros,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(child: CircularProgressIndicator());
          }

          if (snapshot.hasError) {
            return Center(
              child: Padding(
                padding: const EdgeInsets.all(24),
                child: Text(
                  'No se pudo cargar la información:\n${snapshot.error}',
                ),
              ),
            );
          }

          final lista = snapshot.data ?? [];

          if (lista.isEmpty) {
            return const Center(child: Text('No hay registros disponibles'));
          }

          return ListView.builder(
            padding: const EdgeInsets.fromLTRB(18, 18, 18, 90),
            itemCount: lista.length,
            itemBuilder: (context, index) {
              final registro = Map<String, dynamic>.from(lista[index]);
              final idRegistro = registro[widget.config.idKey];
              final seleccionado =
                  registroSeleccionado?.toString() == idRegistro?.toString();
              final titulo = valor(registro, widget.config.tituloKey);

              final resumen = widget.config.resumenKeys
                  .map((clave) {
                    final dato = valor(registro, clave);
                    return dato.isEmpty ? null : '$clave: $dato';
                  })
                  .whereType<String>()
                  .join('  •  ');

              return Card(
                color: seleccionado
                    ? azul.withValues(alpha: 0.10)
                    : Colors.white,
                margin: const EdgeInsets.only(bottom: 12),
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(12),
                ),
                child: ListTile(
                  selected: seleccionado,
                  selectedTileColor: azul.withValues(alpha: 0.10),
                  shape: RoundedRectangleBorder(
                    borderRadius: BorderRadius.circular(12),
                  ),
                  contentPadding: const EdgeInsets.symmetric(
                    horizontal: 18,
                    vertical: 8,
                  ),
                  leading: CircleAvatar(
                    backgroundColor: azul.withValues(alpha: 0.12),
                    child: Icon(Icons.description_outlined, color: azul),
                  ),
                  title: Text(
                    titulo.isEmpty ? widget.config.nombre : titulo,
                    style: TextStyle(
                      color: oscuro,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  subtitle: Padding(
                    padding: const EdgeInsets.only(top: 7),
                    child: Text(
                      resumen.isEmpty ? 'Sin información adicional' : resumen,
                    ),
                  ),
                  onTap: () {
                    setState(() {
                      registroSeleccionado = idRegistro;
                    });

                    if (widget.config.nombre == 'Órdenes de trabajo') {
                      Navigator.push(
                        context,
                        MaterialPageRoute(
                          builder: (context) => OrdenDetalleScreen(
                            idOrden: idRegistro.toString(),
                          ),
                        ),
                      );
                    }
                  },
                  trailing: Wrap(
                    spacing: 0,
                    children: [
                      IconButton(
                        tooltip: 'Editar',
                        onPressed: () => formulario(registro: registro),
                        icon: const Icon(Icons.edit_outlined),
                      ),
                      IconButton(
                        tooltip: 'Eliminar',
                        onPressed: () => eliminar(registro),
                        icon: const Icon(
                          Icons.delete_outline,
                          color: Colors.red,
                        ),
                      ),
                    ],
                  ),
                ),
              );
            },
          );
        },
      ),
    );
  }
}

class ConsultasScreen extends StatefulWidget {
  const ConsultasScreen({super.key});

  @override
  State<ConsultasScreen> createState() => _ConsultasScreenState();
}

class _ConsultasScreenState extends State<ConsultasScreen> {
  final idController = TextEditingController();
  final desdeController = TextEditingController();
  final hastaController = TextEditingController();

  String consultaSeleccionada = 'ordenes-pendientes';
  dynamic resultado;
  String? error;
  bool cargando = false;

  final consultas = const {
    'ordenes-pendientes': 'Órdenes pendientes',
    'motocicletas-pendientes': 'Motocicletas pendientes',
    'historial-motocicleta': 'Historial de motocicleta',
    'historial-cliente': 'Historial de cliente',
    'repuestos-orden': 'Repuestos de una orden',
    'mecanicos-orden': 'Mecánicos de una orden',
    'costo-orden': 'Costo de una orden',
    'servicios-periodo': 'Servicios por período',
  };

  bool get requiereId => ![
    'ordenes-pendientes',
    'motocicletas-pendientes',
    'servicios-periodo',
  ].contains(consultaSeleccionada);

  bool get requiereFechas => consultaSeleccionada == 'servicios-periodo';

  Future<void> ejecutarConsulta() async {
    if (requiereId && idController.text.trim().isEmpty) {
      setState(() => error = 'Escribe el identificador solicitado');
      return;
    }

    if (requiereFechas &&
        (desdeController.text.isEmpty || hastaController.text.isEmpty)) {
      setState(() => error = 'Debes indicar las dos fechas');
      return;
    }

    setState(() {
      cargando = true;
      error = null;
      resultado = null;
    });

    try {
      String ruta =
          '/consultas/${consultaSeleccionada == 'historial-motocicleta'
              ? 'historial-motocicleta'
              : consultaSeleccionada == 'historial-cliente'
              ? 'historial-cliente'
              : consultaSeleccionada}';

      final parametros = <String, String>{};

      if (requiereId) {
        ruta += '/${idController.text.trim()}';
      }

      if (requiereFechas) {
        parametros['desde'] = desdeController.text.trim();
        parametros['hasta'] = hastaController.text.trim();
      }

      final datos = await TallerService.consultar(
        ruta,
        parametros: parametros.isEmpty ? null : parametros,
      );

      if (!mounted) return;
      setState(() => resultado = datos);
    } catch (e) {
      if (!mounted) return;
      setState(() => error = e.toString());
    } finally {
      if (mounted) setState(() => cargando = false);
    }
  }

  String formatearEtiqueta(String clave) {
    return clave
        .replaceAll('_', ' ')
        .split(' ')
        .map(
          (palabra) => palabra.isEmpty
              ? palabra
              : '${palabra[0].toUpperCase()}${palabra.substring(1)}',
        )
        .join(' ');
  }

  String formatearValor(dynamic dato) {
    if (dato == null) return 'No registrado';

    return dato.toString();
  }

  Widget construirResultado() {
    final elementos = resultado is List ? resultado as List : [resultado];

    if (elementos.isEmpty) {
      return const Card(
        child: Padding(
          padding: EdgeInsets.all(16),
          child: Text('No se encontraron resultados'),
        ),
      );
    }

    return Column(
      children: elementos.asMap().entries.map((entrada) {
        final elemento = entrada.value;

        if (elemento is Map) {
          final datos = Map<String, dynamic>.from(elemento);

          return Card(
            margin: const EdgeInsets.only(top: 12),
            color: Colors.white,
            shape: RoundedRectangleBorder(
              borderRadius: BorderRadius.circular(12),
            ),
            child: Padding(
              padding: const EdgeInsets.all(16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text(
                    'Resultado ${entrada.key + 1}',
                    style: const TextStyle(
                      fontSize: 17,
                      fontWeight: FontWeight.bold,
                      color: Color(0xFF0F294A),
                    ),
                  ),
                  const Divider(height: 20),
                  ...datos.entries.map((campo) {
                    return Padding(
                      padding: const EdgeInsets.symmetric(vertical: 5),
                      child: Row(
                        crossAxisAlignment: CrossAxisAlignment.start,
                        children: [
                          Expanded(
                            flex: 2,
                            child: Text(
                              formatearEtiqueta(campo.key),
                              style: const TextStyle(
                                fontWeight: FontWeight.bold,
                                color: Color(0xFF0F294A),
                              ),
                            ),
                          ),
                          Expanded(
                            flex: 3,
                            child: Text(formatearValor(campo.value)),
                          ),
                        ],
                      ),
                    );
                  }),
                ],
              ),
            ),
          );
        }

        return Card(
          margin: const EdgeInsets.only(top: 12),
          child: ListTile(
            leading: const Icon(Icons.description_outlined),
            title: Text(formatearValor(elemento)),
          ),
        );
      }).toList(),
    );
  }

  @override
  void dispose() {
    idController.dispose();
    desdeController.dispose();
    hastaController.dispose();
    super.dispose();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF7F9FC),
      appBar: AppBar(
        title: const Text('Consultas'),
        backgroundColor: const Color(0xFF0F294A),
        foregroundColor: Colors.white,
      ),
      body: ListView(
        padding: const EdgeInsets.all(22),
        children: [
          const Text(
            'Consultas del taller',
            style: TextStyle(fontSize: 25, fontWeight: FontWeight.bold),
          ),
          const SizedBox(height: 18),
          DropdownButtonFormField<String>(
            initialValue: consultaSeleccionada,
            decoration: const InputDecoration(
              labelText: 'Tipo de consulta',
              border: OutlineInputBorder(),
            ),
            items: consultas.entries.map((entrada) {
              return DropdownMenuItem(
                value: entrada.key,
                child: Text(entrada.value),
              );
            }).toList(),
            onChanged: (valor) {
              if (valor != null) {
                setState(() {
                  consultaSeleccionada = valor;
                  resultado = null;
                  error = null;
                });
              }
            },
          ),
          const SizedBox(height: 14),
          if (requiereId)
            TextField(
              controller: idController,
              keyboardType: TextInputType.number,
              decoration: const InputDecoration(
                labelText: 'Identificador',
                border: OutlineInputBorder(),
              ),
            ),
          if (requiereFechas) ...[
            TextField(
              controller: desdeController,
              decoration: const InputDecoration(
                labelText: 'Desde (AAAA-MM-DD)',
                border: OutlineInputBorder(),
              ),
            ),
            const SizedBox(height: 12),
            TextField(
              controller: hastaController,
              decoration: const InputDecoration(
                labelText: 'Hasta (AAAA-MM-DD)',
                border: OutlineInputBorder(),
              ),
            ),
          ],
          const SizedBox(height: 16),
          ElevatedButton.icon(
            onPressed: cargando ? null : ejecutarConsulta,
            icon: const Icon(Icons.search),
            label: const Text('Consultar'),
          ),
          if (cargando)
            const Padding(
              padding: EdgeInsets.all(20),
              child: Center(child: CircularProgressIndicator()),
            ),
          if (error != null)
            Padding(
              padding: const EdgeInsets.only(top: 16),
              child: Text(error!, style: const TextStyle(color: Colors.red)),
            ),
          if (resultado != null) construirResultado(),
        ],
      ),
    );
  }
}
