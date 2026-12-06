
import 'package:flutter_test/flutter_test.dart';
import 'package:material_ui/material_ui.dart';

import 'package:frontend/main.dart';

void main() {
  testWidgets('La aplicación RepoMeca inicia correctamente',
      (WidgetTester tester) async {
    await tester.pumpWidget(const MyApp());

    await tester.pump();

    expect(find.byType(MaterialApp), findsOneWidget);
  });
}

