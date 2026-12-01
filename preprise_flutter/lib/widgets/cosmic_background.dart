import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../services/theme_service.dart';

class CosmicBackground extends StatelessWidget {
  final Widget child;

  const CosmicBackground({super.key, required this.child});

  @override
  Widget build(BuildContext context) {
    return ValueListenableBuilder<ThemeMode>(
      valueListenable: ThemeService.themeModeNotifier,
      builder: (context, mode, _) {
        final isDark = mode == ThemeMode.dark;

        return Stack(
          children: [
            // Background Canvas
            Positioned.fill(
              child: Container(
                decoration: BoxDecoration(
                  color: isDark ? AppTheme.bgDark : AppTheme.bgLight,
                  gradient: isDark
                      ? const RadialGradient(
                          center: Alignment(-0.8, -0.7),
                          radius: 1.2,
                          colors: [
                            Color(0x18FF6B00), // subtle orange glow
                            Colors.transparent,
                          ],
                        )
                      : const RadialGradient(
                          center: Alignment(-0.8, -0.7),
                          radius: 1.2,
                          colors: [
                            Color(0x14F59E0B),
                            Colors.transparent,
                          ],
                        ),
                ),
              ),
            ),

            // Top-Left Orange Planet
            Positioned(
              top: 36,
              left: -12,
              child: Container(
                width: 48,
                height: 48,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  gradient: const RadialGradient(
                    center: Alignment(-0.3, -0.3),
                    colors: [
                      Color(0xFFFFBE76),
                      Color(0xFFFF5722),
                      Color(0xFF8E1800),
                    ],
                  ),
                  boxShadow: [
                    BoxShadow(
                      color: isDark
                          ? const Color(0x66FF6B00)
                          : const Color(0x33FF6B00),
                      blurRadius: 24,
                      spreadRadius: 2,
                    ),
                  ],
                ),
              ),
            ),

            // Mid-Right Purple Planet
            Positioned(
              top: 240,
              right: -14,
              child: Container(
                width: 38,
                height: 38,
                decoration: BoxDecoration(
                  shape: BoxShape.circle,
                  gradient: const RadialGradient(
                    center: Alignment(-0.3, -0.3),
                    colors: [
                      Color(0xFFE0C3FC),
                      Color(0xFF8B5CF6),
                      Color(0xFF4C1D95),
                    ],
                  ),
                  boxShadow: [
                    BoxShadow(
                      color: isDark
                          ? const Color(0x55A855F7)
                          : const Color(0x2AA855F7),
                      blurRadius: 22,
                      spreadRadius: 1,
                    ),
                  ],
                ),
              ),
            ),

            // Subtle Celestial Sparkles
            Positioned(
              top: 90,
              right: 40,
              child: Text(
                '✦',
                style: TextStyle(
                  color: isDark ? const Color(0x88F59E0B) : const Color(0x66F59E0B),
                  fontSize: 14,
                ),
              ),
            ),
            Positioned(
              top: 190,
              left: 30,
              child: Text(
                '✦',
                style: TextStyle(
                  color: isDark ? const Color(0x66EC4899) : const Color(0x55EC4899),
                  fontSize: 11,
                ),
              ),
            ),
            Positioned(
              bottom: 120,
              right: 32,
              child: Text(
                '✦',
                style: TextStyle(
                  color: isDark ? const Color(0x88A855F7) : const Color(0x66A855F7),
                  fontSize: 13,
                ),
              ),
            ),

            // Foreground Content
            Positioned.fill(child: child),
          ],
        );
      },
    );
  }
}
