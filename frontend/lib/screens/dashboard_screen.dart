import 'package:material_ui/material_ui.dart';
import 'modulo_screen.dart';

class DashboardScreen extends StatefulWidget {
  const DashboardScreen({super.key});

  @override
  State<DashboardScreen> createState() => _DashboardScreenState();
}

class _DashboardScreenState extends State<DashboardScreen> {
  int seleccion = 0;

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

  void seleccionarOpcion(int indice) {
    if (indice == 0) {
      setState(() {
        seleccion = 0;
      });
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
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      backgroundColor: fondo,
      body: Row(
        children: [
          Container(
            width: 245,
            color: azulOscuro,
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
                          onTap: () => seleccionarOpcion(index),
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
          ),
          Expanded(
            child: seleccion == 0
                ? _construirInicio()
                : _construirModulo(),
          ),
        ],
      ),
    );
  }

  Widget _construirInicio() {
    return SingleChildScrollView(
      padding: const EdgeInsets.all(28),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Text(
            'Panel de inicio',
            style: TextStyle(
              fontSize: 28,
              fontWeight: FontWeight.bold,
              color: azulOscuro,
            ),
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
            children: const [
              _TarjetaEstadistica(
                titulo: 'Clientes',
                cantidad: '4',
                icono: Icons.groups,
              ),
              _TarjetaEstadistica(
                titulo: 'Motocicletas',
                cantidad: '—',
                icono: Icons.two_wheeler,
              ),
              _TarjetaEstadistica(
                titulo: 'Órdenes de trabajo',
                cantidad: '—',
                icono: Icons.assignment,
              ),
              _TarjetaEstadistica(
                titulo: 'Repuestos',
                cantidad: '—',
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
                  const SizedBox(height: 20),
                  const Text(
                    'Consulta y administra las órdenes de tu taller desde el menú lateral.',
                    style: TextStyle(color: Colors.blueGrey),
                  ),
                  const SizedBox(height: 12),
                  Align(
                    alignment: Alignment.centerRight,
                    child: TextButton.icon(
                      onPressed: () => seleccionarOpcion(3),
                      icon: const Icon(Icons.arrow_forward),
                      label: const Text('Ver órdenes'),
                    ),
                  ),
                ],
              ),
            ),
          ),
        ],
      ),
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
              Icon(icono, color: const Color(0xFF1A62FE), size: 30),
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

