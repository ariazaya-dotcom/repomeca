
import 'package:material_ui/material_ui.dart';
import '../services/cliente_service.dart';

class ClientesScreen extends StatefulWidget {
  const ClientesScreen({super.key});

  @override
  State<ClientesScreen> createState() => _ClientesScreenState();
}

class _ClientesScreenState extends State<ClientesScreen> {
  late Future<List<dynamic>> clientes;

  @override
  void initState() {
    super.initState();
    clientes = ClienteService.obtenerClientes();
  }

  void actualizarClientes() {
    setState(() {
      clientes = ClienteService.obtenerClientes();
    });
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Clientes RepoMeca'),
        actions: [
          IconButton(
            onPressed: actualizarClientes,
            icon: const Icon(Icons.refresh),
          ),
        ],
      ),
      body: FutureBuilder<List<dynamic>>(
        future: clientes,
        builder: (context, snapshot) {
          if (snapshot.connectionState == ConnectionState.waiting) {
            return const Center(
              child: CircularProgressIndicator(),
            );
          }

          if (snapshot.hasError) {
            return Center(
              child: Text('Error: ${snapshot.error}'),
            );
          }

          final listaClientes = snapshot.data ?? [];

          if (listaClientes.isEmpty) {
            return const Center(
              child: Text('No hay clientes registrados'),
            );
          }

          return ListView.builder(
            itemCount: listaClientes.length,
            itemBuilder: (context, index) {
              final cliente = listaClientes[index];

              return Card(
                margin: const EdgeInsets.symmetric(
                  horizontal: 12,
                  vertical: 6,
                ),
                child: ListTile(
                  leading: const CircleAvatar(
                    child: Icon(Icons.person),
                  ),
                  title: Text(
                    '${cliente['nombres']} ${cliente['apellidos']}',
                  ),
                  subtitle: Text(
                    'Documento: ${cliente['documento']}\n'
                    'Teléfono: ${cliente['telefono']}',
                  ),
                  isThreeLine: true,
                ),
              );
            },
          );
        },
      ),
    );
  }
}
