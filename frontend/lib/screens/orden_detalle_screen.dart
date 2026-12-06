
import 'package:material_ui/material_ui.dart';
import '../services/taller_service.dart';

class OrdenDetalleScreen extends StatefulWidget {
  final String idOrden;

  const OrdenDetalleScreen({
    super.key,
    required this.idOrden,
  });

  @override
  State<OrdenDetalleScreen> createState() => _OrdenDetalleScreenState();
}

class _OrdenDetalleScreenState extends State<OrdenDetalleScreen> {
  late Future<List<dynamic>> datosOrden;

  List<dynamic> serviciosDisponibles = [];
  List<dynamic> mecanicosDisponibles = [];
  List<dynamic> repuestosDisponibles = [];

  bool cargandoCatalogos = true;

  @override
  void initState() {
    super.initState();
    cargarDetalle();
    cargarCatalogos();
  }

  void cargarDetalle() {
    datosOrden = Future.wait([
      TallerService.consultar('/ordenes/${widget.idOrden}'),
      TallerService.consultar(
        '/detalle-servicios/orden/${widget.idOrden}',
      ),
      TallerService.consultar(
        '/detalle-repuestos/orden/${widget.idOrden}',
      ),
    ]);
  }

  Future<void> cargarCatalogos() async {
    try {
      final resultados = await Future.wait([
        TallerService.consultar('/servicios'),
        TallerService.consultar('/mecanicos'),
        TallerService.consultar('/repuestos'),
      ]);

      if (!mounted) return;

      setState(() {
        serviciosDisponibles =
            TallerService.convertirLista(resultados[0]);
        mecanicosDisponibles =
            TallerService.convertirLista(resultados[1]);
        repuestosDisponibles =
            TallerService.convertirLista(resultados[2]);

        cargandoCatalogos = false;
      });
    } catch (e) {
      if (!mounted) return;

      setState(() {
        cargandoCatalogos = false;
      });

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('Error al cargar los catálogos: $e'),
        ),
      );
    }
  }

  String texto(dynamic dato) {
    return dato == null ? 'No registrado' : dato.toString();
  }

  String dinero(dynamic dato) {
    final numero = num.tryParse(dato.toString()) ?? 0;
    return '\$${numero.toStringAsFixed(0)}';
  }

  void actualizarDetalle() {
    setState(() {
      cargarDetalle();
    });
  }

  Future<void> registrarServicio(
    int idServicio,
    int idMecanico,
    int cantidad,
  ) async {
    try {
      await TallerService.crear(
        '/detalle-servicios/',
        {
          'id_orden': int.parse(widget.idOrden),
          'id_servicio': idServicio,
          'id_mecanico': idMecanico,
          'cantidad': cantidad,
        },
      );

      if (!mounted) return;

      actualizarDetalle();

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Servicio agregado correctamente'),
        ),
      );
    } catch (e) {
      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('No se pudo agregar el servicio: $e'),
        ),
      );
    }
  }

  Future<void> registrarRepuesto(
    int idRepuesto,
    int cantidad,
  ) async {
    try {
      await TallerService.crear(
        '/detalle-repuestos/',
        {
          'id_orden': int.parse(widget.idOrden),
          'id_repuesto': idRepuesto,
          'cantidad': cantidad,
        },
      );

      if (!mounted) return;

      actualizarDetalle();

      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Repuesto agregado correctamente'),
        ),
      );
    } catch (e) {
      if (!mounted) return;

      ScaffoldMessenger.of(context).showSnackBar(
        SnackBar(
          content: Text('No se pudo agregar el repuesto: $e'),
        ),
      );
    }
  }

  Future<void> mostrarDialogoServicio() async {
    int? idServicio;
    int? idMecanico;
    int cantidad = 1;

    await showDialog(
      context: context,
      builder: (dialogContext) {
        return StatefulBuilder(
          builder: (context, actualizarDialogo) {
            return AlertDialog(
              title: const Text('Agregar servicio'),
              content: SizedBox(
                width: 420,
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    DropdownButtonFormField<int>(
                      initialValue: idServicio,
                      isExpanded: true,
                      decoration: const InputDecoration(
                        labelText: 'Seleccionar servicio',
                        border: OutlineInputBorder(),
                      ),
                      items: serviciosDisponibles
                          .where((elemento) => elemento['estado'] == 'Activo')
                          .map((elemento) {
                        final item =
                            Map<String, dynamic>.from(elemento);

                        return DropdownMenuItem<int>(
                          value: int.parse(
                            item['id_servicio'].toString(),
                          ),
                          child: Text(
                            '${item['nombre']} - ${dinero(item['precio'])}',
                            overflow: TextOverflow.ellipsis,
                          ),
                        );
                      }).toList(),
                      onChanged: (valor) {
                        actualizarDialogo(() {
                          idServicio = valor;
                        });
                      },
                    ),
                    const SizedBox(height: 16),
                    DropdownButtonFormField<int>(
                      initialValue: idMecanico,
                      isExpanded: true,
                      decoration: const InputDecoration(
                        labelText: 'Seleccionar mecánico',
                        border: OutlineInputBorder(),
                      ),
                      items: mecanicosDisponibles
                          .where((elemento) => elemento['estado'] == 'Activo')
                          .map((elemento) {
                        final item =
                            Map<String, dynamic>.from(elemento);

                        return DropdownMenuItem<int>(
                          value: int.parse(
                            item['id_mecanico'].toString(),
                          ),
                          child: Text(
                            '${item['nombres']} ${item['apellidos']}',
                          ),
                        );
                      }).toList(),
                      onChanged: (valor) {
                        actualizarDialogo(() {
                          idMecanico = valor;
                        });
                      },
                    ),
                    const SizedBox(height: 16),
                    TextFormField(
                      initialValue: '1',
                      keyboardType: TextInputType.number,
                      decoration: const InputDecoration(
                        labelText: 'Cantidad',
                        border: OutlineInputBorder(),
                      ),
                      onChanged: (valor) {
                        cantidad = int.tryParse(valor) ?? 0;
                      },
                    ),
                  ],
                ),
              ),
              actions: [
                TextButton(
                  onPressed: () {
                    Navigator.pop(dialogContext);
                  },
                  child: const Text('Cancelar'),
                ),
                ElevatedButton(
                  onPressed: idServicio == null ||
                          idMecanico == null ||
                          cantidad <= 0
                      ? null
                      : () async {
                          Navigator.pop(dialogContext);
                          await registrarServicio(
                            idServicio!,
                            idMecanico!,
                            cantidad,
                          );
                        },
                  child: const Text('Agregar'),
                ),
              ],
            );
          },
        );
      },
    );
  }

  Future<void> mostrarDialogoRepuesto() async {
    int? idRepuesto;
    int cantidad = 1;

    await showDialog(
      context: context,
      builder: (dialogContext) {
        return StatefulBuilder(
          builder: (context, actualizarDialogo) {
            final repuestoSeleccionado =
                repuestosDisponibles.where((elemento) {
              final item = Map<String, dynamic>.from(elemento);

              return item['id_repuesto']?.toString() ==
                  idRepuesto?.toString();
            }).toList();

            final stockDisponible = repuestoSeleccionado.isEmpty
                ? 0
                : int.tryParse(
                      repuestoSeleccionado.first['stock'].toString(),
                    ) ??
                    0;

            return AlertDialog(
              title: const Text('Agregar repuesto'),
              content: SizedBox(
                width: 420,
                child: Column(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    DropdownButtonFormField<int>(
                      initialValue: idRepuesto,
                      isExpanded: true,
                      decoration: const InputDecoration(
                        labelText: 'Seleccionar repuesto',
                        border: OutlineInputBorder(),
                      ),
                      items: repuestosDisponibles
                          .where((elemento) => elemento['estado'] == 'Activo')
                          .map((elemento) {
                        final item =
                            Map<String, dynamic>.from(elemento);

                        final stock = item['stock'] ?? 0;

                        return DropdownMenuItem<int>(
                          value: int.parse(
                            item['id_repuesto'].toString(),
                          ),
                          enabled: (int.tryParse(stock.toString()) ?? 0) > 0,
                          child: Text(
                            '${item['nombre']} - Stock: $stock',
                            overflow: TextOverflow.ellipsis,
                          ),
                        );
                      }).toList(),
                      onChanged: (valor) {
                        actualizarDialogo(() {
                          idRepuesto = valor;
                          cantidad = 1;
                        });
                      },
                    ),
                    const SizedBox(height: 16),
                    Text(
                      'Stock disponible: $stockDisponible',
                    ),
                    const SizedBox(height: 12),
                    TextFormField(
                      initialValue: '1',
                      keyboardType: TextInputType.number,
                      decoration: const InputDecoration(
                        labelText: 'Cantidad',
                        border: OutlineInputBorder(),
                      ),
                      onChanged: (valor) {
                        cantidad = int.tryParse(valor) ?? 0;
                      },
                    ),
                  ],
                ),
              ),
              actions: [
                TextButton(
                  onPressed: () {
                    Navigator.pop(dialogContext);
                  },
                  child: const Text('Cancelar'),
                ),
                ElevatedButton(
                  onPressed: idRepuesto == null ||
                          cantidad <= 0 ||
                          cantidad > stockDisponible
                      ? null
                      : () async {
                          Navigator.pop(dialogContext);
                          await registrarRepuesto(
                            idRepuesto!,
                            cantidad,
                          );
                        },
                  child: const Text('Agregar'),
                ),
              ],
            );
          },
        );
      },
    );
  }

  Widget seccion(String titulo, List<dynamic> elementos) {
    return Card(
      color: Colors.white,
      margin: const EdgeInsets.only(bottom: 16),
      child: Padding(
        padding: const EdgeInsets.all(18),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            Text(
              titulo,
              style: const TextStyle(
                fontSize: 18,
                fontWeight: FontWeight.bold,
                color: Color(0xFF0F294A),
              ),
            ),
            const SizedBox(height: 12),
            if (elementos.isEmpty)
              const Text('No hay registros asociados')
            else
              ...elementos.map((elemento) {
                final item = Map<String, dynamic>.from(elemento);

                return ListTile(
                  contentPadding: EdgeInsets.zero,
                  title: Text(
                    texto(item['servicio'] ?? item['repuesto']),
                    style: const TextStyle(
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  subtitle: Text(
                    'Cantidad: ${texto(item['cantidad'])}\n'
                    'Precio unitario: ${dinero(item['precio_unitario'])}\n'
                    'Subtotal: ${dinero(item['subtotal'])}',
                  ),
                );
              }),
          ],
        ),
      ),
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: const Color(0xFFF7F9FC),
      appBar: AppBar(
        title: Text('Detalle de orden ${widget.idOrden}'),
        backgroundColor: const Color(0xFF0F294A),
        foregroundColor: Colors.white,
      ),
      body: FutureBuilder<List<dynamic>>(
        future: datosOrden,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(
              child: CircularProgressIndicator(),
            );
          }

          if (snapshot.hasError) {
            return Center(
              child: Text(
                'No se pudo cargar el detalle: ${snapshot.error}',
              ),
            );
          }

          if (!snapshot.hasData || snapshot.data!.isEmpty) {
            return const Center(
              child: Text('No se encontraron datos de la orden'),
            );
          }

          final orden =
              Map<String, dynamic>.from(snapshot.data![0]);

          final servicios =
              TallerService.convertirLista(snapshot.data![1]);

          final repuestos =
              TallerService.convertirLista(snapshot.data![2]);

          final estado = texto(orden['estado']).toLowerCase();

          final ordenBloqueada =
              estado == 'finalizada' ||
              estado == 'cancelada';

          return ListView(
            padding: const EdgeInsets.all(20),
            children: [
              Card(
                color: Colors.white,
                child: Padding(
                  padding: const EdgeInsets.all(18),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Text(
                        'Orden #${texto(orden['id_orden'])}',
                        style: const TextStyle(
                          fontSize: 22,
                          fontWeight: FontWeight.bold,
                          color: Color(0xFF0F294A),
                        ),
                      ),
                      const Divider(height: 24),
                      Text(
                        'Cliente: ${texto(orden['nombres'])} ${texto(orden['apellidos'])}',
                      ),
                      Text(
                        'Motocicleta: ${texto(orden['marca'])} ${texto(orden['modelo'])}',
                      ),
                      Text('Placa: ${texto(orden['placa'])}'),
                      Text('Estado: ${texto(orden['estado'])}'),
                      Text(
                        'Problema: ${texto(orden['descripcion_problema'])}',
                      ),
                      Text(
                        'Diagnóstico: ${texto(orden['diagnostico'])}',
                      ),
                      Text(
                        'Fecha de ingreso: ${texto(orden['fecha_ingreso'])}',
                      ),
                      Text(
                        'Fecha de entrega: ${texto(orden['fecha_entrega'])}',
                      ),
                      const Divider(height: 24),
                      Text(
                        'Costo total: ${dinero(orden['costo_total'])}',
                        style: const TextStyle(
                          fontSize: 20,
                          fontWeight: FontWeight.bold,
                          color: Color(0xFF1A62FE),
                        ),
                      ),
                    ],
                  ),
                ),
              ),

              if (!ordenBloqueada) ...[
                const SizedBox(height: 8),
                Wrap(
                  spacing: 12,
                  runSpacing: 12,
                  children: [
                    ElevatedButton.icon(
                      onPressed: cargandoCatalogos ||
                              serviciosDisponibles.isEmpty ||
                              mecanicosDisponibles.isEmpty
                          ? null
                          : mostrarDialogoServicio,
                      icon: const Icon(Icons.add),
                      label: const Text('Agregar servicio'),
                      style: ElevatedButton.styleFrom(
                        backgroundColor: const Color(0xFF0F294A),
                        foregroundColor: Colors.white,
                      ),
                    ),
                    ElevatedButton.icon(
                      onPressed: cargandoCatalogos ||
                              repuestosDisponibles.isEmpty
                          ? null
                          : mostrarDialogoRepuesto,
                      icon: const Icon(Icons.add_box),
                      label: const Text('Agregar repuesto'),
                      style: ElevatedButton.styleFrom(
                        backgroundColor: const Color(0xFF1A62FE),
                        foregroundColor: Colors.white,
                      ),
                    ),
                  ],
                ),
                if (cargandoCatalogos)
                  const Padding(
                    padding: EdgeInsets.all(12),
                    child: Center(
                      child: CircularProgressIndicator(),
                    ),
                  ),
              ] else
                const Card(
                  child: Padding(
                    padding: EdgeInsets.all(12),
                    child: Text(
                      'Esta orden está finalizada o cancelada. '
                      'No se pueden agregar más detalles.',
                    ),
                  ),
                ),

              const SizedBox(height: 16),

              seccion('Servicios asociados', servicios),

              seccion('Repuestos utilizados', repuestos),
            ],
          );
        },
      ),
    );
  }
}
