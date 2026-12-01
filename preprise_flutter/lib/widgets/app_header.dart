import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../theme/app_theme.dart';
import '../services/theme_service.dart';
import '../screens/auth_screen.dart';

class AppHeader extends StatelessWidget {
  final bool isHome;
  final VoidCallback? onBack;

  const AppHeader({
    super.key,
    this.isHome = false,
    this.onBack,
  });

  @override
  Widget build(BuildContext context) {
    return ValueListenableBuilder<ThemeMode>(
      valueListenable: ThemeService.themeModeNotifier,
      builder: (context, mode, _) {
        final isDark = mode == ThemeMode.dark;

        return Padding(
          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
          child: Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              // PrepRise Logo
              GestureDetector(
                onTap: isHome ? null : () => Navigator.popUntil(context, (r) => r.isFirst),
                child: Row(
                  children: [
                    const Text(
                      '✦',
                      style: TextStyle(
                        color: AppTheme.orange,
                        fontSize: 18,
                        fontWeight: FontWeight.bold,
                      ),
                    ),
                    const SizedBox(width: 8),
                    Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      mainAxisSize: MainAxisSize.min,
                      children: [
                        Text(
                          'PrepRise',
                          style: GoogleFonts.playfairDisplay(
                            fontSize: 20,
                            fontWeight: FontWeight.w700,
                            color: isDark ? AppTheme.textWhite : AppTheme.textDark,
                            letterSpacing: -0.2,
                          ),
                        ),
                        if (isHome)
                          Text(
                            'Prepare Today. Place Tomorrow.',
                            style: GoogleFonts.inter(
                              fontSize: 9,
                              color: isDark ? AppTheme.textMutedDark : AppTheme.textMutedLight,
                              letterSpacing: 0.2,
                            ),
                          ),
                      ],
                    ),
                  ],
                ),
              ),

              // Actions: Theme toggle + Sign in / Back
              Row(
                children: [
                  // Theme Toggle Button (Sun / Moon)
                  IconButton(
                    onPressed: () => ThemeService.toggleTheme(),
                    tooltip: isDark ? 'Switch to Light Mode' : 'Switch to Dark Mode',
                    icon: Container(
                      width: 36,
                      height: 36,
                      decoration: BoxDecoration(
                        color: isDark
                            ? Colors.white.withOpacity(0.06)
                            : const Color(0xFFF1F5F9),
                        shape: BoxShape.circle,
                        border: Border.all(
                          color: isDark
                              ? Colors.white.withOpacity(0.16)
                              : AppTheme.purple.withOpacity(0.4),
                          width: 1.2,
                        ),
                      ),
                      child: Icon(
                        isDark ? Icons.wb_sunny_outlined : Icons.nightlight_round,
                        color: isDark ? AppTheme.orange : AppTheme.purple,
                        size: 18,
                      ),
                    ),
                  ),

                  if (isHome) ...[
                    const SizedBox(width: 4),
                    // Sign In Button
                    OutlinedButton(
                      style: OutlinedButton.styleFrom(
                        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                        minimumSize: Size.zero,
                        tapTargetSize: MaterialTapTargetSize.shrinkWrap,
                        side: BorderSide(
                          color: isDark ? Colors.white.withOpacity(0.25) : AppTheme.borderLight,
                        ),
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(20),
                        ),
                        backgroundColor: isDark ? Colors.black.withOpacity(0.4) : Colors.white,
                      ),
                      onPressed: () {
                        Navigator.push(
                          context,
                          MaterialPageRoute(builder: (_) => const AuthScreen()),
                        );
                      },
                      child: Text(
                        'Sign in',
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.w500,
                          color: isDark ? AppTheme.textWhite : AppTheme.textDark,
                        ),
                      ),
                    ),
                    const SizedBox(width: 6),
                    // Sign Up Button
                    ElevatedButton(
                      style: ElevatedButton.styleFrom(
                        padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 6),
                        minimumSize: Size.zero,
                        tapTargetSize: MaterialTapTargetSize.shrinkWrap,
                        elevation: 0,
                        backgroundColor: isDark ? const Color(0xFFFDE0D7) : AppTheme.purple,
                        foregroundColor: isDark ? const Color(0xFF121217) : Colors.white,
                        shape: RoundedRectangleBorder(
                          borderRadius: BorderRadius.circular(20),
                        ),
                      ),
                      onPressed: () {
                        Navigator.push(
                          context,
                          MaterialPageRoute(builder: (_) => const AuthScreen()),
                        );
                      },
                      child: const Text(
                        'Sign up',
                        style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600),
                      ),
                    ),
                  ] else ...[
                    // Back Button (Matching .btn-back in style.css)
                    IconButton(
                      onPressed: onBack ?? () => Navigator.pop(context),
                      tooltip: 'Back',
                      icon: Container(
                        width: 36,
                        height: 36,
                        decoration: BoxDecoration(
                          shape: BoxShape.circle,
                          color: isDark
                              ? Colors.white.withOpacity(0.06)
                              : Colors.black.withOpacity(0.04),
                          border: Border.all(
                            color: isDark
                                ? Colors.white.withOpacity(0.2)
                                : Colors.black.withOpacity(0.12),
                          ),
                        ),
                        child: Icon(
                          Icons.arrow_back,
                          size: 18,
                          color: isDark ? Colors.white : AppTheme.textDark,
                        ),
                      ),
                    ),
                  ],
                ],
              ),
            ],
          ),
        );
      },
    );
  }
}
