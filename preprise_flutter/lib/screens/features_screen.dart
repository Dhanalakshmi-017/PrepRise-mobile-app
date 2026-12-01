import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';
import '../theme/app_theme.dart';
import '../services/theme_service.dart';
import '../widgets/cosmic_background.dart';
import '../widgets/app_header.dart';
import 'choose_language_screen.dart';
import 'dsa_practice_screen.dart';
import 'resume_analyzer_screen.dart';
import 'mock_interview_screen.dart';

class FeaturesScreen extends StatelessWidget {
  const FeaturesScreen({super.key});

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      body: SafeArea(
        child: CosmicBackground(
          child: Column(
            children: [
              // Header with Back button & Theme toggle
              const AppHeader(isHome: false),

              // Scrollable 4 Feature Cards & Hero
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
                          const SizedBox(height: 10),

                          // Hero Title
                          Text.rich(
                            TextSpan(
                              style: GoogleFonts.playfairDisplay(
                                fontSize: 30,
                                fontWeight: FontWeight.w600,
                                height: 1.2,
                                color: isDark ? AppTheme.textWhite : AppTheme.textDark,
                              ),
                              children: [
                                const TextSpan(text: 'Everything You\nNeed to '),
                                WidgetSpan(
                                  child: ShaderMask(
                                    shaderCallback: (bounds) =>
                                        AppTheme.textGradient.createShader(bounds),
                                    child: Text(
                                      'Succeed',
                                      style: GoogleFonts.playfairDisplay(
                                        fontSize: 30,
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

                          const SizedBox(height: 10),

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

                          const SizedBox(height: 8),

                          // Subtitle
                          Text(
                            'Your all-in-one space to practice, prepare\nand get placed.',
                            style: GoogleFonts.inter(
                              fontSize: 13,
                              color: isDark
                                  ? AppTheme.textMutedDark
                                  : AppTheme.textMutedLight,
                              height: 1.45,
                            ),
                            textAlign: TextAlign.center,
                          ),

                          const SizedBox(height: 22),

                          // 4 Feature Cards (2x2 Grid)
                          GridView.count(
                            shrinkWrap: true,
                            physics: const NeverScrollableScrollPhysics(),
                            crossAxisCount: 2,
                            mainAxisSpacing: 12,
                            crossAxisSpacing: 12,
                            childAspectRatio: 0.88,
                            children: [
                              // Card 1: Coding Simulator (Orange)
                              _buildFeatureCard(
                                context: context,
                                color: AppTheme.orange,
                                icon: Icons.code_rounded,
                                title: 'Coding\nSimulator',
                                desc: 'Practice coding with handpicked problems and instant results.',
                                linkText: 'Start Coding',
                                isDark: isDark,
                                onTap: () {
                                  Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                      builder: (_) => const ChooseLanguageScreen(),
                                    ),
                                  );
                                },
                              ),

                              // Card 2: DSA Tracker (Red)
                              _buildFeatureCard(
                                context: context,
                                color: AppTheme.red,
                                icon: Icons.account_tree_outlined,
                                title: 'DSA\nTracker',
                                desc: 'Learn data structures and algorithms step by step.',
                                linkText: 'Explore DSA',
                                isDark: isDark,
                                onTap: () {
                                  Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                      builder: (_) => const DSAPracticeScreen(),
                                    ),
                                  );
                                },
                              ),

                              // Card 3: Resume Scorer (Purple)
                              _buildFeatureCard(
                                context: context,
                                color: AppTheme.purple,
                                icon: Icons.description_outlined,
                                title: 'Resume\nScorer',
                                desc: 'Get AI suggestions to improve your resume and boost your score.',
                                linkText: 'Check Score',
                                isDark: isDark,
                                onTap: () {
                                  Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                      builder: (_) => const ResumeAnalyzerScreen(),
                                    ),
                                  );
                                },
                              ),

                              // Card 4: Mock Interview (Blue)
                              _buildFeatureCard(
                                context: context,
                                color: AppTheme.blue,
                                icon: Icons.forum_outlined,
                                title: 'Mock\nInterview',
                                desc: 'Practice real interview questions and build your confidence.',
                                linkText: 'Start Practice',
                                isDark: isDark,
                                onTap: () {
                                  Navigator.push(
                                    context,
                                    MaterialPageRoute(
                                      builder: (_) => const MockInterviewScreen(),
                                    ),
                                  );
                                },
                              ),
                            ],
                          ),

                          const SizedBox(height: 28),

                          // Bottom banner with rocket & tagline
                          Column(
                            children: [
                              Container(
                                width: 44,
                                height: 44,
                                decoration: BoxDecoration(
                                  shape: BoxShape.circle,
                                  color: AppTheme.orange.withOpacity(isDark ? 0.12 : 0.08),
                                  border: Border.all(
                                    color: AppTheme.orange.withOpacity(0.35),
                                  ),
                                ),
                                child: const Icon(
                                  Icons.rocket_launch_rounded,
                                  color: AppTheme.orange,
                                  size: 22,
                                ),
                              ),
                              const SizedBox(height: 8),
                              Row(
                                mainAxisAlignment: MainAxisAlignment.center,
                                children: [
                                  Container(
                                    width: 24,
                                    height: 1,
                                    color: isDark
                                        ? Colors.white.withOpacity(0.2)
                                        : Colors.black.withOpacity(0.2),
                                  ),
                                  Padding(
                                    padding: const EdgeInsets.symmetric(horizontal: 8),
                                    child: Text(
                                      '• Start small, dream big. •',
                                      style: GoogleFonts.inter(
                                        fontSize: 13,
                                        fontWeight: FontWeight.w500,
                                        color: isDark
                                            ? AppTheme.textWhite
                                            : AppTheme.textDark,
                                      ),
                                    ),
                                  ),
                                  Container(
                                    width: 24,
                                    height: 1,
                                    color: isDark
                                        ? Colors.white.withOpacity(0.2)
                                        : Colors.black.withOpacity(0.2),
                                  ),
                                ],
                              ),
                              const SizedBox(height: 6),
                              Text.rich(
                                TextSpan(
                                  style: GoogleFonts.inter(
                                    fontSize: 13.5,
                                    color: isDark
                                        ? AppTheme.textMutedDark
                                        : AppTheme.textMutedLight,
                                  ),
                                  children: const [
                                    TextSpan(text: 'Your dream job is '),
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

  Widget _buildFeatureCard({
    required BuildContext context,
    required Color color,
    required IconData icon,
    required String title,
    required String desc,
    required String linkText,
    required bool isDark,
    required VoidCallback onTap,
  }) {
    return GestureDetector(
      onTap: onTap,
      child: Container(
        padding: const EdgeInsets.all(14),
        decoration: BoxDecoration(
          color: isDark ? AppTheme.surfaceDark : Colors.white,
          borderRadius: BorderRadius.circular(16),
          border: Border.all(color: color, width: 1.5),
          boxShadow: [
            BoxShadow(
              color: color.withOpacity(isDark ? 0.15 : 0.08),
              blurRadius: 14,
              offset: const Offset(0, 4),
            ),
          ],
        ),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // Icon Box
            Container(
              width: 38,
              height: 38,
              decoration: BoxDecoration(
                borderRadius: BorderRadius.circular(10),
                color: color.withOpacity(isDark ? 0.15 : 0.1),
                border: Border.all(color: color.withOpacity(0.3)),
              ),
              child: Icon(icon, color: color, size: 20),
            ),
            const SizedBox(height: 10),

            // Title
            Text(
              title,
              style: GoogleFonts.plusJakartaSans(
                fontSize: 15,
                fontWeight: FontWeight.w700,
                color: color,
                height: 1.15,
              ),
            ),
            const SizedBox(height: 6),

            // Description
            Expanded(
              child: Text(
                desc,
                style: GoogleFonts.inter(
                  fontSize: 11,
                  color: isDark ? AppTheme.textMutedDark : AppTheme.textMutedLight,
                  height: 1.3,
                ),
                maxLines: 3,
                overflow: TextOverflow.ellipsis,
              ),
            ),

            // Link Action
            Row(
              children: [
                Text(
                  linkText,
                  style: GoogleFonts.inter(
                    fontSize: 11.5,
                    fontWeight: FontWeight.w600,
                    color: isDark ? Colors.white : AppTheme.textDark,
                  ),
                ),
                const SizedBox(width: 4),
                Icon(
                  Icons.arrow_forward_rounded,
                  size: 13,
                  color: isDark ? Colors.white : AppTheme.textDark,
                ),
              ],
            ),
          ],
        ),
      ),
    );
  }
}
