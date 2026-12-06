import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:frontend/main.dart';

void main() {
  testWidgets('RepoMeca inicia y muestra el panel principal',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());
    await tester.pump();

    expect(find.byType(MaterialApp), findsOneWidget);
    expect(find.text('RepoMeca'), findsOneWidget);
    expect(find.text('Panel de inicio'), findsOneWidget);
  });
}
