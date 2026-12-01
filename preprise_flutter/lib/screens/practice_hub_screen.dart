import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import 'mcq_practice_screen.dart';
import 'coding_simulator_screen.dart';
import 'interview_qa_screen.dart';
import 'dsa_practice_screen.dart';

class PracticeHubScreen extends StatefulWidget {
  const PracticeHubScreen({super.key});

  @override
  State<PracticeHubScreen> createState() => _PracticeHubScreenState();
}

class _PracticeHubScreenState extends State<PracticeHubScreen> {
  String _selectedLanguage = 'python';

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Language & Core Practice'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // LANGUAGE PICKER CARD
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: AppTheme.surfaceDark,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: AppTheme.borderDark),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('Select Target Language',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
                  const SizedBox(height: 10),
                  Row(
                    children: ['python', 'java', 'c'].map((lang) {
                      final isSelected = _selectedLanguage == lang;
                      return Expanded(
                        child: Padding(
                          padding: const EdgeInsets.symmetric(horizontal: 4),
                          child: InkWell(
                            borderRadius: BorderRadius.circular(10),
                            onTap: () => setState(() => _selectedLanguage = lang),
                            child: Container(
                              padding: const EdgeInsets.symmetric(vertical: 12),
                              alignment: Alignment.center,
                              decoration: BoxDecoration(
                                color: isSelected ? AppTheme.primary : AppTheme.surfaceLightDark,
                                borderRadius: BorderRadius.circular(10),
                                border: Border.all(
                                  color: isSelected ? AppTheme.primary : AppTheme.borderDark,
                                ),
                              ),
                              child: Text(
                                lang.toUpperCase(),
                                style: TextStyle(
                                  fontWeight: FontWeight.bold,
                                  fontSize: 13,
                                  color: isSelected ? Colors.white : AppTheme.textSecondary,
                                ),
                              ),
                            ),
                          ),
                        ),
                      );
                    }).toList(),
                  ),
                ],
              ),
            ),
            const SizedBox(height: 20),

            const Text(
              'Practice Modes',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: AppTheme.textPrimary),
            ),
            const SizedBox(height: 12),

            // MODE 1: MCQ PRACTICE
            _buildModeTile(
              title: '${_selectedLanguage.toUpperCase()} MCQ Assessment',
              description: '30 timed questions with instant answers, options scoring, and full explanations.',
              icon: Icons.quiz_outlined,
              accentColor: AppTheme.accent,
              badgeText: '30 QUESTIONS',
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (context) => MCQPracticeScreen(initialLanguage: _selectedLanguage),
                  ),
                );
              },
            ),
            const SizedBox(height: 12),

            // MODE 2: CODING SIMULATOR
            _buildModeTile(
              title: '${_selectedLanguage.toUpperCase()} Code Sandbox',
              description: 'Solve real placement coding challenges with test case execution and Gemini AI review.',
              icon: Icons.terminal_rounded,
              accentColor: AppTheme.primary,
              badgeText: 'LIVE RUNNER',
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (context) => CodingSimulatorScreen(initialLanguage: _selectedLanguage),
                  ),
                );
              },
            ),
            const SizedBox(height: 12),

            // MODE 3: TECHNICAL Q&A FLASHCARDS
            _buildModeTile(
              title: '${_selectedLanguage.toUpperCase()} Interview Q&A Bank',
              description: 'Curated technical interview questions and comprehensive answers for placement rounds.',
              icon: Icons.menu_book_rounded,
              accentColor: AppTheme.cyanAccent,
              badgeText: 'KNOWLEDGE BANK',
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(
                    builder: (context) => InterviewQAScreen(initialLanguage: _selectedLanguage),
                  ),
                );
              },
            ),
            const SizedBox(height: 12),

            // MODE 4: DSA PROBLEM LAB
            _buildModeTile(
              title: 'DSA Code Lab (All Topics)',
              description: 'Arrays, Strings, Linked Lists, Trees, and Dynamic Programming with starter code in Python, Java, and C.',
              icon: Icons.data_object_rounded,
              accentColor: AppTheme.success,
              badgeText: '40 PROBLEMS',
              onTap: () {
                Navigator.push(
                  context,
                  MaterialPageRoute(builder: (context) => const DSAPracticeScreen()),
                );
              },
            ),
            const SizedBox(height: 30),
          ],
        ),
      ),
    );
  }

  Widget _buildModeTile({
    required String title,
    required String description,
    required IconData icon,
    required Color accentColor,
    required String badgeText,
    required VoidCallback onTap,
  }) {
    return Container(
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Material(
        color: Colors.transparent,
        child: InkWell(
          borderRadius: BorderRadius.circular(16),
          onTap: onTap,
          child: Padding(
            padding: const EdgeInsets.all(16),
            child: Row(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                Container(
                  padding: const EdgeInsets.all(12),
                  decoration: BoxDecoration(
                    color: accentColor.withOpacity(0.12),
                    borderRadius: BorderRadius.circular(14),
                    border: Border.all(color: accentColor.withOpacity(0.3)),
                  ),
                  child: Icon(icon, color: accentColor, size: 24),
                ),
                const SizedBox(width: 14),
                Expanded(
                  child: Column(
                    crossAxisAlignment: CrossAxisAlignment.start,
                    children: [
                      Row(
                        mainAxisAlignment: MainAxisAlignment.spaceBetween,
                        children: [
                          Flexible(
                            child: Text(
                              title,
                              style: const TextStyle(
                                fontSize: 15,
                                fontWeight: FontWeight.bold,
                                color: AppTheme.textPrimary,
                              ),
                            ),
                          ),
                          Container(
                            padding: const EdgeInsets.symmetric(horizontal: 7, vertical: 2),
                            decoration: BoxDecoration(
                              color: accentColor.withOpacity(0.15),
                              borderRadius: BorderRadius.circular(6),
                            ),
                            child: Text(
                              badgeText,
                              style: TextStyle(
                                color: accentColor,
                                fontSize: 9.5,
                                fontWeight: FontWeight.bold,
                              ),
                            ),
                          ),
                        ],
                      ),
                      const SizedBox(height: 4),
                      Text(
                        description,
                        style: const TextStyle(fontSize: 12.5, color: AppTheme.textSecondary, height: 1.35),
                      ),
                    ],
                  ),
                ),
              ],
            ),
          ),
        ),
      ),
    );
  }
}
