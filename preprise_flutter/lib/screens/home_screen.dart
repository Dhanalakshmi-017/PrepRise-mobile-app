import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../theme/app_theme.dart';
import '../services/theme_service.dart';
import '../widgets/cosmic_background.dart';
import '../widgets/app_header.dart';
import 'features_screen.dart';

class HomeScreen extends StatelessWidget {
  const HomeScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: CosmicBackground(
          child: Column(
            children: [
              // Universal Header
              const AppHeader(isHome: true),

              // Scrollable Hero & Steps
              Expanded(
                child: SingleChildScrollView(
                  padding: const EdgeInsets.symmetric(horizontal: 20),
                  child: ValueListenableBuilder<ThemeMode>(
                    valueListenable: ThemeService.themeModeNotifier,
                    builder: (context, mode, _) {
                      final isDark = mode == ThemeMode.dark;

                      return Column(
                        crossAxisAlignment: CrossAxisAlignment.center,
                        children: [
                          const SizedBox(height: 12),

                          // Quote Mark Open
                          Align(
                            alignment: Alignment.centerLeft,
                            child: Padding(
                              padding: const EdgeInsets.only(left: 14),
                              child: Text(
                                '“',
                                style: GoogleFonts.playfairDisplay(
                                  fontSize: 44,
                                  color: AppTheme.pink,
                                  fontWeight: FontWeight.bold,
                                  height: 0.8,
                                ),
                              ),
                            ),
                          ),

                          // Hero Title
                          Text.rich(
                            TextSpan(
                              style: GoogleFonts.playfairDisplay(
                                fontSize: 32,
                                fontWeight: FontWeight.w600,
                                height: 1.22,
                                color: isDark ? AppTheme.textWhite : AppTheme.textDark,
                                letterSpacing: -0.4,
                              ),
                              children: [
                                const TextSpan(text: 'From preparation\nto '),
                                WidgetSpan(
                                  child: ShaderMask(
                                    shaderCallback: (bounds) =>
                                        AppTheme.textGradient.createShader(bounds),
                                    child: Text(
                                      'placement.',
                                      style: GoogleFonts.playfairDisplay(
                                        fontSize: 32,
                                        fontWeight: FontWeight.w700,
                                        color: Colors.white,
                                        letterSpacing: -0.4,
                                      ),
                                    ),
                                  ),
                                ),
                                const TextSpan(text: '\nWe track, you crack.'),
                              ],
                            ),
                            textAlign: TextAlign.center,
                          ),

                          // Quote Mark Close
                          Align(
                            alignment: Alignment.centerRight,
                            child: Padding(
                              padding: const EdgeInsets.only(right: 14),
                              child: Text(
                                '”',
                                style: GoogleFonts.playfairDisplay(
                                  fontSize: 44,
                                  color: AppTheme.pink,
                                  fontWeight: FontWeight.bold,
                                  height: 0.8,
                                ),
                              ),
                            ),
                          ),

                          const SizedBox(height: 6),

                          // Divider Line with Star
                          Row(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Container(
                                width: 36,
                                height: 1,
                                decoration: BoxDecoration(
                                  gradient: LinearGradient(
                                    colors: [
                                      Colors.transparent,
                                      AppTheme.orange.withOpacity(0.5),
                                    ],
                                  ),
                                ),
                              ),
                              const Padding(
                                padding: EdgeInsets.symmetric(horizontal: 10),
                                child: Text(
                                  '✦',
                                  style: TextStyle(
                                    color: AppTheme.orange,
                                    fontSize: 10,
                                  ),
                                ),
                              ),
                              Container(
                                width: 36,
                                height: 1,
                                decoration: BoxDecoration(
                                  gradient: LinearGradient(
                                    colors: [
                                      AppTheme.orange.withOpacity(0.5),
                                      Colors.transparent,
                                    ],
                                  ),
                                ),
                              ),
                            ],
                          ),

                          const SizedBox(height: 12),

                          // Subtitle
                          Text.rich(
                            TextSpan(
                              style: GoogleFonts.inter(
                                fontSize: 13.5,
                                height: 1.5,
                                color: isDark
                                    ? AppTheme.textMutedDark
                                    : AppTheme.textMutedLight,
                              ),
                              children: [
                                const TextSpan(text: "You don't need more time,\nyou need "),
                                WidgetSpan(
                                  child: ShaderMask(
                                    shaderCallback: (bounds) =>
                                        AppTheme.warmGradient.createShader(bounds),
                                    child: Text(
                                      'right direction.',
                                      style: GoogleFonts.inter(
                                        fontSize: 13.5,
                                        fontWeight: FontWeight.w600,
                                        color: Colors.white,
                                      ),
                                    ),
                                  ),
                                ),
                              ],
                            ),
                            textAlign: TextAlign.center,
                          ),

                          const SizedBox(height: 28),

                          // 4 Step Process Row (PLAN, PREPARE, PRACTICE, PLACE)
                          FittedBox(
                            fit: BoxFit.scaleDown,
                            child: Row(
                              mainAxisAlignment: MainAxisAlignment.center,
                              crossAxisAlignment: CrossAxisAlignment.start,
                              children: [
                                _buildStepItem(
                                  label: 'PLAN',
                                  desc: 'Set your goals',
                                  color: AppTheme.orange,
                                  icon: Icons.adjust_rounded,
                                  isDark: isDark,
                                ),
                                _buildStepArrow(),
                                _buildStepItem(
                                  label: 'PREPARE',
                                  desc: 'Learn with purpose',
                                  color: AppTheme.pink,
                                  icon: Icons.menu_book_rounded,
                                  isDark: isDark,
                                ),
                                _buildStepArrow(),
                                _buildStepItem(
                                  label: 'PRACTICE',
                                  desc: 'Improve every day',
                                  color: AppTheme.magenta,
                                  icon: Icons.trending_up_rounded,
                                  isDark: isDark,
                                ),
                                _buildStepArrow(),
                                _buildStepItem(
                                  label: 'PLACE',
                                  desc: 'Get your dream job',
                                  color: AppTheme.purple,
                                  icon: Icons.badge_outlined,
                                  isDark: isDark,
                                ),
                              ],
                            ),
                          ),

                          const SizedBox(height: 36),

                          // CTA Button (Start Preparing ->)
                          GestureDetector(
                            onTap: () {
                              Navigator.push(
                                context,
                                MaterialPageRoute(
                                  builder: (_) => const FeaturesScreen(),
                                ),
                              );
                            },
                            child: Container(
                              width: double.infinity,
                              constraints: const BoxConstraints(maxWidth: 320),
                              padding: const EdgeInsets.symmetric(
                                horizontal: 20,
                                vertical: 15,
                              ),
                              decoration: BoxDecoration(
                                gradient: AppTheme.ctaGradient,
                                borderRadius: BorderRadius.circular(999),
                                boxShadow: [
                                  BoxShadow(
                                    color: AppTheme.orangeBright.withOpacity(0.35),
                                    blurRadius: 28,
                                    offset: const Offset(0, 8),
                                  ),
                                  BoxShadow(
                                    color: AppTheme.pink.withOpacity(0.2),
                                    blurRadius: 18,
                                  ),
                                ],
                              ),
                              child: FittedBox(
                                fit: BoxFit.scaleDown,
                                child: Row(
                                  mainAxisAlignment: MainAxisAlignment.center,
                                  children: [
                                    const Icon(
                                      Icons.rocket_launch_rounded,
                                      color: Colors.white,
                                      size: 22,
                                    ),
                                    const SizedBox(width: 10),
                                    Text(
                                      'Start Preparing',
                                      style: GoogleFonts.inter(
                                        fontSize: 16.5,
                                        fontWeight: FontWeight.w700,
                                        color: Colors.white,
                                        letterSpacing: 0.2,
                                      ),
                                    ),
                                    const SizedBox(width: 8),
                                    const Text(
                                      '→',
                                      style: TextStyle(
                                        fontSize: 20,
                                        fontWeight: FontWeight.bold,
                                        color: Colors.white,
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                            ),
                          ),

                          const SizedBox(height: 32),

                          // Bottom Message
                          Column(
                            children: [
                              Container(
                                width: 24,
                                height: 24,
                                decoration: BoxDecoration(
                                  shape: BoxShape.circle,
                                  border: Border.all(
                                    color: isDark
                                        ? Colors.white.withOpacity(0.2)
                                        : Colors.black.withOpacity(0.15),
                                  ),
                                ),
                                child: Center(
                                  child: Text(
                                    '+',
                                    style: TextStyle(
                                      color: isDark
                                          ? AppTheme.textMutedDark
                                          : AppTheme.textMutedLight,
                                      fontSize: 14,
                                    ),
                                  ),
                                ),
                              ),
                              const SizedBox(height: 6),
                              Text.rich(
                                TextSpan(
                                  style: GoogleFonts.inter(
                                    fontSize: 13,
                                    color: isDark
                                        ? AppTheme.textMutedDark
                                        : AppTheme.textMutedLight,
                                  ),
                                  children: const [
                                    TextSpan(text: 'Your dream job is\n'),
                                    TextSpan(
                                      text: 'waiting ',
                                      style: TextStyle(
                                        color: AppTheme.orange,
                                        fontWeight: FontWeight.w600,
                                      ),
                                    ),
                                    TextSpan(
                                      text: 'for you.',
                                      style: TextStyle(
                                        color: AppTheme.purple,
                                        fontWeight: FontWeight.w600,
                                      ),
                                    ),
                                  ],
                                ),
                                textAlign: TextAlign.center,
                              ),
                            ],
                          ),

                          const SizedBox(height: 24),
                        ],
                      );
                    },
                  ),
                ),
              ),
            ],
          ),
        ),
      ),
    );
  }

  Widget _buildStepItem({
    required String label,
    required String desc,
    required Color color,
    required IconData icon,
    required bool isDark,
  }) {
    return SizedBox(
      width: 70,
      child: Column(
        children: [
          Container(
            width: 48,
            height: 48,
            decoration: BoxDecoration(
              shape: BoxShape.circle,
              color: color.withOpacity(isDark ? 0.08 : 0.06),
              border: Border.all(color: color, width: 1.5),
              boxShadow: [
                BoxShadow(
                  color: color.withOpacity(0.2),
                  blurRadius: 14,
                ),
              ],
            ),
            child: Icon(icon, color: color, size: 22),
          ),
          const SizedBox(height: 6),
          Text(
            label,
            style: GoogleFonts.inter(
              fontSize: 9.5,
              fontWeight: FontWeight.w800,
              letterSpacing: 1.1,
              color: color,
            ),
            textAlign: TextAlign.center,
          ),
          const SizedBox(height: 2),
          Text(
            desc,
            style: GoogleFonts.inter(
              fontSize: 8.5,
              color: isDark ? AppTheme.textDimDark : AppTheme.textDimLight,
              height: 1.2,
            ),
            textAlign: TextAlign.center,
            maxLines: 2,
          ),
        ],
      ),
    );
  }

  Widget _buildStepArrow() {
    return const Padding(
      padding: EdgeInsets.only(top: 12),
      child: Text(
        '›',
        style: TextStyle(
          color: AppTheme.orange,
          fontSize: 18,
          fontWeight: FontWeight.w300,
        ),
      ),
    );
  }
}
