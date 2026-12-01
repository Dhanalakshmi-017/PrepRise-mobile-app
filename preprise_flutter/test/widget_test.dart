import 'package:flutter_test/flutter_test.dart';
import 'package:preprise_flutter/main.dart';
import 'package:preprise_flutter/screens/web_app_screen.dart';
import 'package:preprise_flutter/services/local_web_server.dart';

void main() {
  tearDown(() async {
    await LocalWebServer.stop();
  });

  testWidgets('PrepRise app smoke test', (WidgetTester tester) async {
    await tester.pumpWidget(const PrepRiseApp());
    expect(find.byType(WebAppScreen), findsOneWidget);
  });
}
