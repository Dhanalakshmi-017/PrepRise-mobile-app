import 'package:flutter/material.dart';
import 'package:shared_preferences/shared_preferences.dart';

class ThemeService {
  static const String _themePrefKey = 'preprise_theme';
  static final ValueNotifier<ThemeMode> themeModeNotifier = ValueNotifier<ThemeMode>(ThemeMode.dark);

  static Future<void> init() async {
    try {
      final prefs = await SharedPreferences.getInstance();
      final savedTheme = prefs.getString(_themePrefKey);
      if (savedTheme == 'light') {
        themeModeNotifier.value = ThemeMode.light;
      } else {
        themeModeNotifier.value = ThemeMode.dark;
      }
    } catch (_) {
      themeModeNotifier.value = ThemeMode.dark;
    }
  }

  static Future<void> toggleTheme() async {
    final current = themeModeNotifier.value;
    final next = current == ThemeMode.light ? ThemeMode.dark : ThemeMode.light;
    themeModeNotifier.value = next;
    try {
      final prefs = await SharedPreferences.getInstance();
      await prefs.setString(_themePrefKey, next == ThemeMode.light ? 'light' : 'dark');
    } catch (_) {}
  }

  static bool get isDark => themeModeNotifier.value == ThemeMode.dark;
}
