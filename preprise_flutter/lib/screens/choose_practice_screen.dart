import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../theme/app_theme.dart';
import '../services/theme_service.dart';
import '../widgets/cosmic_background.dart';
import '../widgets/app_header.dart';
import 'mcq_practice_screen.dart';
import 'interview_qa_screen.dart';
import 'coding_simulator_screen.dart';

class ChoosePracticeScreen extends StatefulWidget {
  final String language;

  const ChoosePracticeScreen({super.key, this.language = 'Python'});

  @override
  State<ChoosePracticeScreen> createState() => _ChoosePracticeScreenState();
}

class _ChoosePracticeScreenState extends State<ChoosePracticeScreen> {
  String _selectedOption = 'mcq'; // 'mcq', 'interview', 'coding'

  void _onContinue() {
    final langKey = widget.language.toLowerCase();
    if (_selectedOption == 'mcq') {
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (_) => MCQPracticeScreen(initialLanguage: langKey),
        ),
      );
    } else if (_selectedOption == 'interview') {
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (_) => InterviewQAScreen(initialLanguage: langKey),
        ),
      );
    } else {
      Navigator.push(
        context,
        MaterialPageRoute(
          builder: (_) => CodingSimulatorScreen(initialLanguage: langKey),
        ),
      );
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: CosmicBackground(
          child: Column(
            children: [
              const AppHeader(isHome: false),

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
                          const SizedBox(height: 8),

                          // Hero Title
                          Text.rich(
                            TextSpan(
                              style: GoogleFonts.playfairDisplay(
                                fontSize: 28,
                                fontWeight: FontWeight.w600,
                                height: 1.22,
                                color: isDark ? AppTheme.textWhite : AppTheme.textDark,
                              ),
                              children: [
                                const TextSpan(text: 'Choose What\nYou Want to '),
                                WidgetSpan(
                                  child: ShaderMask(
                                    shaderCallback: (bounds) =>
                                        AppTheme.textGradient.createShader(bounds),
                                    child: Text(
                                      'Practice',
                                      style: GoogleFonts.playfairDisplay(
                                        fontSize: 28,
                                        fontWeight: FontWeight.w700,
                                        color: Colors.white,
                                      ),
                                    ),
                                  ),
                                ),
                              ],
                            ),
                            textAlign: TextAlign.center,
                          ),

                          const SizedBox(height: 8),

                          // Pill badge: Choose one
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 4),
                            decoration: BoxDecoration(
                              color: AppTheme.purple.withOpacity(0.1),
                              borderRadius: BorderRadius.circular(20),
                              border: Border.all(
                                color: AppTheme.purple.withOpacity(0.35),
                              ),
                            ),
                            child: Text(
                              'Choose one (${widget.language})',
                              style: GoogleFonts.inter(
                                fontSize: 11.5,
                                color: isDark ? const Color(0xFFCBD5E1) : AppTheme.purple,
                                fontWeight: FontWeight.w600,
                              ),
                            ),
                          ),

                          const SizedBox(height: 6),

                          Text(
                            'Pick one to get started.',
                            style: GoogleFonts.inter(
                              fontSize: 13,
                              color: isDark ? AppTheme.textMutedDark : AppTheme.textMutedLight,
                            ),
                          ),

                          const SizedBox(height: 8),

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

                          const SizedBox(height: 18),

                          // 3 Practice Options (Stacked Vertically)
                          _buildPracticeOption(
                            keyVal: 'mcq',
                            num: '01',
                            title: 'MCQ Basics',
                            desc: 'Test your concepts with multiple choice questions.',
                            color: AppTheme.orange,
                            icon: Icons.checklist_rounded,
                            isDark: isDark,
                          ),
                          const SizedBox(height: 12),
                          _buildPracticeOption(
                            keyVal: 'interview',
                            num: '02',
                            title: 'Interview MCQs / Q&A',
                            desc: 'Prepare with real interview-focused technical questions.',
                            color: AppTheme.pink,
                            icon: Icons.contact_support_outlined,
                            isDark: isDark,
                          ),
                          const SizedBox(height: 12),
                          _buildPracticeOption(
                            keyVal: 'coding',
                            num: '03',
                            title: 'Coding Problems',
                            desc: 'Practice programming concepts and run code tests.',
                            color: AppTheme.purple,
                            icon: Icons.terminal_rounded,
                            isDark: isDark,
                          ),

                          const SizedBox(height: 28),

                          // Continue Button
                          GestureDetector(
                            onTap: _onContinue,
                            child: Container(
                              width: double.infinity,
                              constraints: const BoxConstraints(maxWidth: 320),
                              padding: const EdgeInsets.symmetric(
                                horizontal: 26,
                                vertical: 15,
                              ),
                              decoration: BoxDecoration(
                                gradient: AppTheme.ctaGradient,
                                borderRadius: BorderRadius.circular(999),
                                boxShadow: [
                                  BoxShadow(
                                    color: AppTheme.orangeBright.withOpacity(0.35),
                                    blurRadius: 24,
                                    offset: const Offset(0, 6),
                                  ),
                                ],
                              ),
                              child: Row(
                                mainAxisAlignment: MainAxisAlignment.center,
                                children: [
                                  Text(
                                    'Continue',
                                    style: GoogleFonts.inter(
                                      fontSize: 16,
                                      fontWeight: FontWeight.w700,
                                      color: Colors.white,
                                    ),
                                  ),
                                  const SizedBox(width: 8),
                                  const Text(
                                    '→',
                                    style: TextStyle(
                                      fontSize: 18,
                                      fontWeight: FontWeight.bold,
                                      color: Colors.white,
                                    ),
                                  ),
                                ],
                              ),
                            ),
                          ),

                          const SizedBox(height: 24),

                          // Step Indicator
                          Row(
                            mainAxisAlignment: MainAxisAlignment.center,
                            children: [
                              Container(
                                width: 32,
                                height: 1,
                                color: isDark
                                    ? Colors.white.withOpacity(0.2)
                                    : Colors.black.withOpacity(0.2),
                              ),
                              Padding(
                                padding: const EdgeInsets.symmetric(horizontal: 10),
                                child: Text(
                                  'STEP 2 OF 2',
                                  style: GoogleFonts.inter(
                                    fontSize: 10,
                                    fontWeight: FontWeight.w700,
                                    letterSpacing: 1.2,
                                    color: AppTheme.orange,
                                  ),
                                ),
                              ),
                              Container(
                                width: 32,
                                height: 1,
                                color: isDark
                                    ? Colors.white.withOpacity(0.2)
                                    : Colors.black.withOpacity(0.2),
                              ),
                            ],
                          ),

                          const SizedBox(height: 20),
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

  Widget _buildPracticeOption({
    required String keyVal,
    required String num,
    required String title,
    required String desc,
    required Color color,
    required IconData icon,
    required bool isDark,
  }) {
    final isSelected = _selectedOption == keyVal;

    return GestureDetector(
      onTap: () => setState(() => _selectedOption = keyVal),
      child: AnimatedContainer(
        duration: const Duration(milliseconds: 200),
        padding: const EdgeInsets.all(16),
        decoration: BoxDecoration(
          color: isDark ? AppTheme.surfaceDark : Colors.white,
          borderRadius: BorderRadius.circular(16),
          border: Border.all(
            color: isSelected
                ? AppTheme.orange
                : (isDark
                    ? AppTheme.purple.withOpacity(0.22)
                    : AppTheme.borderLight),
            width: isSelected ? 2.0 : 1.2,
          ),
          boxShadow: isSelected
              ? [
                  BoxShadow(
                    color: AppTheme.orange.withOpacity(0.2),
                    blurRadius: 18,
                    offset: const Offset(0, 4),
                  ),
                ]
              : null,
        ),
        child: Row(
          children: [
            // Icon
            Container(
              width: 44,
              height: 44,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: color.withOpacity(0.12),
                border: Border.all(color: color, width: 1.5),
              ),
              child: Icon(icon, color: color, size: 22),
            ),
            const SizedBox(width: 14),

            // Content
            Expanded(
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Row(
                    children: [
                      Text(
                        num,
                        style: GoogleFonts.inter(
                          fontSize: 11,
                          fontWeight: FontWeight.w800,
                          color: color,
                        ),
                      ),
                      const SizedBox(width: 6),
                      Text(
                        title,
                        style: GoogleFonts.plusJakartaSans(
                          fontSize: 15.5,
                          fontWeight: FontWeight.w700,
                          color: isDark ? AppTheme.textWhite : AppTheme.textDark,
                        ),
                      ),
                    ],
                  ),
                  const SizedBox(height: 4),
                  Text(
                    desc,
                    style: GoogleFonts.inter(
                      fontSize: 11.5,
                      color: isDark ? AppTheme.textMutedDark : AppTheme.textMutedLight,
                      height: 1.3,
                    ),
                  ),
                ],
              ),
            ),

            // Check Circle
            Container(
              width: 24,
              height: 24,
              decoration: BoxDecoration(
                shape: BoxShape.circle,
                color: isSelected ? AppTheme.orange : Colors.transparent,
                border: Border.all(
                  color: isSelected
                      ? AppTheme.orange
                      : (isDark
                          ? Colors.white.withOpacity(0.3)
                          : Colors.black.withOpacity(0.3)),
                  width: 1.5,
                ),
              ),
              child: isSelected
                  ? const Icon(Icons.check, color: Colors.white, size: 15)
                  : null,
            ),
          ],
        ),
      ),
    );
  }
}
