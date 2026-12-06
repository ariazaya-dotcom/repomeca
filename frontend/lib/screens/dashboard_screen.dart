
import 'package:material_ui/material_ui.dart';
import 'modulo_screen.dart';
import 'orden_detalle_screen.dart';
import '../services/taller_service.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  int seleccion = 0;

  late Future<Map<String, dynamic>> resumenFuture;

  final List<Map<String, dynamic>> opciones = [
    {'nombre': 'Inicio', 'icono': Icons.dashboard_outlined},
    {'nombre': 'Clientes', 'icono': Icons.groups_outlined},
    {'nombre': 'Motocicletas', 'icono': Icons.two_wheeler},
    {'nombre': 'Órdenes de trabajo', 'icono': Icons.assignment_outlined},
    {'nombre': 'Mecánicos', 'icono': Icons.engineering},
    {'nombre': 'Servicios', 'icono': Icons.build_outlined},
    {'nombre': 'Repuestos', 'icono': Icons.inventory_2_outlined},
    {'nombre': 'Consultas', 'icono': Icons.manage_search},
  ];

  static const Color azulOscuro = Color(0xFF0F294A);
  static const Color azul = Color(0xFF1A62FE);
  static const Color fondo = Color(0xFFF7F9FC);

  @override
  void initState() {
    super.initState();
    resumenFuture = _cargarResumen();
  }

  Future<Map<String, dynamic>> _cargarResumen() async {
    final resultados = await Future.wait([
      TallerService.consultar('/clientes'),
      TallerService.consultar('/motocicletas'),
      TallerService.consultar('/ordenes'),
      TallerService.consultar('/repuestos'),
    ]);

    final clientes = TallerService.convertirLista(resultados[0]);
    final motocicletas = TallerService.convertirLista(resultados[1]);
    final ordenes = TallerService.convertirLista(resultados[2]);
    final repuestos = TallerService.convertirLista(resultados[3]);

    return {
      'clientes': clientes,
      'motocicletas': motocicletas,
      'ordenes': ordenes,
      'repuestos': repuestos,
    };
  }

  void _recargarResumen() {
    setState(() {
      resumenFuture = _cargarResumen();
    });
  }

  void seleccionarOpcion(int indice) {
    if (indice == 0) {
      setState(() {
        seleccion = 0;
      });
      _recargarResumen();
      return;
    }

    if (indice == 7) {
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (context) => const ConsultasScreen(),
        ),
      );
      return;
    }

    final config = ModuloConfig.porIndice(indice);

    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) => ModuloScreen(config: config),
      ),
    ).then((_) {
      _recargarResumen();
    });
  }

  void _abrirOrden(dynamic idOrden) {
    Navigator.push(
      context,
      MaterialPageRoute(
        builder: (context) => OrdenDetalleScreen(
          idOrden: idOrden.toString(),
        ),
      ),
    ).then((_) {
      _recargarResumen();
    });
  }

  @override
  Widget build(BuildContext context) {
    return LayoutBuilder(
      builder: (context, constraints) {
        final esMovil = constraints.maxWidth < 800;

        return Scaffold(
          backgroundColor: fondo,
          appBar: esMovil
              ? AppBar(
                  backgroundColor: azulOscuro,
                  foregroundColor: Colors.white,
                  title: const Text('RepoMeca'),
                  actions: [
                    IconButton(
                      tooltip: 'Actualizar información',
                      onPressed: _recargarResumen,
                      icon: const Icon(Icons.refresh),
                    ),
                  ],
                )
              : null,
          drawer: esMovil
              ? Drawer(
                  child: Container(
                    color: azulOscuro,
                    child: _construirMenu(movil: true),
                  ),
                )
              : null,
          body: esMovil
              ? _construirInicio()
              : Row(
                  children: [
                    SizedBox(
                      width: 245,
                      child: Container(
                        color: azulOscuro,
                        child: _construirMenu(movil: false),
                      ),
                    ),
                    Expanded(
                      child: seleccion == 0
                          ? _construirInicio()
                          : _construirModulo(),
                    ),
                  ],
                ),
        );
      },
    );
  }

  Widget _construirMenu({required bool movil}) {
    return SafeArea(
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Padding(
            padding: EdgeInsets.all(24),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Text(
                  'RepoMeca',
                  style: TextStyle(
                    color: Colors.white,
                    fontSize: 25,
                    fontWeight: FontWeight.bold,
                  ),
                ),
                SizedBox(height: 5),
                Text(
                  'Gestión de taller',
                  style: TextStyle(color: Colors.white70),
                ),
              ],
            ),
          ),
          const Divider(color: Colors.white24),
          Expanded(
            child: ListView.builder(
              itemCount: opciones.length,
              itemBuilder: (context, index) {
                final opcion = opciones[index];
                final activo = seleccion == index;

                return Padding(
                  padding: const EdgeInsets.symmetric(
                    horizontal: 12,
                    vertical: 4,
                  ),
                  child: Material(
                    color: Colors.transparent,
                    child: ListTile(
                      selected: activo,
                      selectedTileColor: azul,
                      shape: RoundedRectangleBorder(
                        borderRadius: BorderRadius.circular(10),
                      ),
                      leading: Icon(
                        opcion['icono'],
                        color: Colors.white,
                      ),
                      title: Text(
                        opcion['nombre'],
                        style: const TextStyle(
                          color: Colors.white,
                          fontSize: 14,
                        ),
                      ),
                      onTap: () {
                        if (movil) Navigator.pop(context);
                        seleccionarOpcion(index);
                      },
                    ),
                  ),
                );
              },
            ),
          ),
          const Padding(
            padding: EdgeInsets.all(20),
            child: Text(
              'RepoMeca © 2026',
              style: TextStyle(color: Colors.white60),
            ),
          ),
        ],
      ),
    );
  }

  Widget _construirInicio() {
    return FutureBuilder<Map<String, dynamic>>(
      future: resumenFuture,
      builder: (context, snapshot) {
        if (snapshot.connectionState == ConnectionState.waiting) {
          return const Center(
            child: CircularProgressIndicator(),
          );
        }

        if (snapshot.hasError) {
          return Center(
            child: Padding(
              padding: const EdgeInsets.all(24),
              child: Column(
                mainAxisAlignment: MainAxisAlignment.center,
                children: [
                  const Icon(
                    Icons.cloud_off,
                    size: 55,
                    color: Colors.blueGrey,
                  ),
                  const SizedBox(height: 16),
                  const Text(
                    'No fue posible cargar los datos del taller',
                    textAlign: TextAlign.center,
                    style: TextStyle(
                      fontSize: 18,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  const SizedBox(height: 12),
                  Text(
                    '${snapshot.error}',
                    textAlign: TextAlign.center,
                  ),
                  const SizedBox(height: 16),
                  ElevatedButton.icon(
                    onPressed: _recargarResumen,
                    icon: const Icon(Icons.refresh),
                    label: const Text('Reintentar'),
                  ),
                ],
              ),
            ),
          );
        }

        final datos = snapshot.data!;
        final clientes = datos['clientes'] as List<dynamic>;
        final motocicletas = datos['motocicletas'] as List<dynamic>;
        final ordenes = datos['ordenes'] as List<dynamic>;
        final repuestos = datos['repuestos'] as List<dynamic>;

        final ordenesRecientes = ordenes.take(5).toList();

        return SingleChildScrollView(
          padding: const EdgeInsets.all(28),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Row(
                children: [
                  const Expanded(
                    child: Text(
                      'Panel de inicio',
                      style: TextStyle(
                        fontSize: 28,
                        fontWeight: FontWeight.bold,
                        color: azulOscuro,
                      ),
                    ),
                  ),
                  IconButton(
                    tooltip: 'Actualizar información',
                    onPressed: _recargarResumen,
                    icon: const Icon(
                      Icons.refresh,
                      color: azul,
                    ),
                  ),
                ],
              ),
              const SizedBox(height: 8),
              const Text(
                'Bienvenido al sistema de gestión de RepoMeca',
                style: TextStyle(color: Colors.blueGrey),
              ),
              const SizedBox(height: 28),
              Wrap(
                spacing: 16,
                runSpacing: 16,
                children: [
                  _TarjetaEstadistica(
                    titulo: 'Clientes',
                    cantidad: clientes.length.toString(),
                    icono: Icons.groups,
                  ),
                  _TarjetaEstadistica(
                    titulo: 'Motocicletas',
                    cantidad: motocicletas.length.toString(),
                    icono: Icons.two_wheeler,
                  ),
                  _TarjetaEstadistica(
                    titulo: 'Órdenes de trabajo',
                    cantidad: ordenes.length.toString(),
                    icono: Icons.assignment,
                  ),
                  _TarjetaEstadistica(
                    titulo: 'Repuestos',
                    cantidad: repuestos.length.toString(),
                    icono: Icons.inventory_2,
                  ),
                ],
              ),
              const SizedBox(height: 32),
              Card(
                color: Colors.white,
                elevation: 1,
                shape: RoundedRectangleBorder(
                  borderRadius: BorderRadius.circular(14),
                ),
                child: Padding(
                  padding: const EdgeInsets.all(22),
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      const Text(
                        'Órdenes de trabajo recientes',
                        style: TextStyle(
                          fontSize: 19,
                          fontWeight: FontWeight.bold,
                          color: azulOscuro,
                        ),
                      ),
                      const SizedBox(height: 16),
                      if (ordenesRecientes.isEmpty)
                        const Text(
                          'No hay órdenes de trabajo registradas.',
                          style: TextStyle(color: Colors.blueGrey),
                        )
                      else
                        ...ordenesRecientes.map((orden) {
                          final registro =
                              orden as Map<String, dynamic>;

                          final id = registro['id_orden'];
                          final cliente =
                              '${registro['nombres'] ?? ''} '
                              '${registro['apellidos'] ?? ''}'.trim();

                          final motocicleta =
                              '${registro['marca'] ?? ''} '
                              '${registro['modelo'] ?? ''}'.trim();

                          final placa =
                              registro['placa']?.toString() ?? '';

                          final estado =
                              registro['estado']?.toString() ?? '';

                          return ListTile(
                            contentPadding: EdgeInsets.zero,
                            leading: CircleAvatar(
                              backgroundColor:
                                  azul.withValues(alpha: 0.10),
                              child: const Icon(
                                Icons.assignment,
                                color: azul,
                              ),
                            ),
                            title: Text(
                              'Orden #$id',
                              style: const TextStyle(
                                fontWeight: FontWeight.bold,
                                color: azulOscuro,
                              ),
                            ),
                            subtitle: Text(
                              '$cliente\n$motocicleta - $placa\n'
                              'Estado: $estado',
                            ),
                            isThreeLine: true,
                            trailing: const Icon(
                              Icons.arrow_forward_ios,
                              size: 16,
                              color: azul,
                            ),
                            onTap: () => _abrirOrden(id),
                          );
                        }),
                    ],
                  ),
                ),
              ),
              const SizedBox(height: 20),
              const Text(
                'Información actualizada desde la API de RepoMeca',
                style: TextStyle(
                  color: Colors.blueGrey,
                  fontSize: 12,
                ),
              ),
            ],
          ),
        );
      },
    );
  }

  Widget _construirModulo() {
    return Center(
      child: Column(
        mainAxisAlignment: MainAxisAlignment.center,
        children: [
          Icon(
            opciones[seleccion]['icono'],
            size: 65,
            color: azul,
          ),
          const SizedBox(height: 16),
          Text(
            opciones[seleccion]['nombre'],
            style: const TextStyle(
              fontSize: 26,
              fontWeight: FontWeight.bold,
              color: azulOscuro,
            ),
          ),
          const SizedBox(height: 8),
          const Text(
            'Módulo preparado para conectar con la API.',
            style: TextStyle(color: Colors.blueGrey),
          ),
        ],
      ),
    );
  }
}

class _TarjetaEstadistica extends StatelessWidget {
  final String titulo;
  final String cantidad;
  final IconData icono;

  const _TarjetaEstadistica({
    required this.titulo,
    required this.cantidad,
    required this.icono,
  });

  @override
  Widget build(BuildContext context) {
    return SizedBox(
      width: 220,
      child: Card(
        color: Colors.white,
        elevation: 1,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.circular(14),
        ),
        child: Padding(
          padding: const EdgeInsets.all(20),
          child: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              Icon(
                icono,
                color: const Color(0xFF1A62FE),
                size: 30,
              ),
              const SizedBox(height: 18),
              Text(
                cantidad,
                style: const TextStyle(
                  fontSize: 29,
                  fontWeight: FontWeight.bold,
                  color: Color(0xFF0F294A),
                ),
              ),
              const SizedBox(height: 5),
              Text(
                titulo,
                style: const TextStyle(color: Colors.blueGrey),
              ),
            ],
          ),
        ),
      ),
    );
  }
}
