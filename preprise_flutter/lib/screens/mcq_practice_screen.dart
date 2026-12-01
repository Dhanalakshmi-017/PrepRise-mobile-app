import 'dart:async';
import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../models/mcq_question.dart';
import '../services/question_data_service.dart';
import '../services/theme_service.dart';
import '../widgets/gradient_button.dart';

class MCQPracticeScreen extends StatefulWidget {
  final String initialLanguage;
  const MCQPracticeScreen({super.key, this.initialLanguage = 'python'});

  @override
  State<MCQPracticeScreen> createState() => _MCQPracticeScreenState();
}

class _MCQPracticeScreenState extends State<MCQPracticeScreen> {
  final QuestionDataService _dataService = QuestionDataService();

  late String _currentLanguage;
  List<MCQQuestion> _questions = [];
  int _currentIndex = 0;
  bool _isLoading = true;

  Map<int, int> _userSelectedOptions = {}; // { questionIndex: optionIndex }
  Set<int> _revealedExplanations = {}; // { questionIndex }

  Timer? _timer;
  int _secondsRemaining = 1800; // 30 mins
  bool _isTimerActive = true;

  @override
  void initState() {
    super.initState();
    _currentLanguage = widget.initialLanguage;
    _loadQuestions();
    _startTimer();
  }

  @override
  void dispose() {
    _timer?.cancel();
    super.dispose();
  }

  void _startTimer() {
    _timer?.cancel();
    _timer = Timer.periodic(const Duration(seconds: 1), (timer) {
      if (_secondsRemaining > 0 && _isTimerActive) {
        setState(() => _secondsRemaining--);
      } else if (_secondsRemaining == 0) {
        _timer?.cancel();
        _showScoreSummary();
      }
    });
  }

  Future<void> _loadQuestions() async {
    setState(() {
      _isLoading = true;
      _userSelectedOptions.clear();
      _revealedExplanations.clear();
      _currentIndex = 0;
    });

    final list = await _dataService.getMCQs(_currentLanguage);

    if (mounted) {
      setState(() {
        _questions = list;
        _isLoading = false;
      });
    }
  }

  String _formatTimer(int totalSecs) {
    int mins = totalSecs ~/ 60;
    int secs = totalSecs % 60;
    return '${mins.toString().padLeft(2, '0')}:${secs.toString().padLeft(2, '0')}';
  }

  int get _score {
    int correct = 0;
    _userSelectedOptions.forEach((idx, selected) {
      if (idx < _questions.length && selected == _questions[idx].answer) {
        correct++;
      }
    });
    return correct;
  }

  void _showScoreSummary() {
    showDialog(
      context: context,
      barrierDismissible: false,
      builder: (ctx) {
        int total = _questions.length;
        int score = _score;
        int percent = total > 0 ? ((score / total) * 100).round() : 0;
        return AlertDialog(
          backgroundColor: AppTheme.surfaceDark,
          shape: RoundedRectangleBorder(
            borderRadius: BorderRadius.circular(20),
            side: const BorderSide(color: AppTheme.borderDark),
          ),
          title: const Text('Assessment Result', style: TextStyle(fontWeight: FontWeight.bold)),
          content: Column(
            mainAxisSize: MainAxisSize.min,
            children: [
              Text(
                '$percent%',
                style: TextStyle(
                  fontSize: 36,
                  fontWeight: FontWeight.bold,
                  color: percent >= 70 ? AppTheme.success : AppTheme.warning,
                ),
              ),
              const SizedBox(height: 8),
              Text(
                'You scored $score out of $total in ${_currentLanguage.toUpperCase()} MCQ assessment.',
                textAlign: TextAlign.center,
                style: const TextStyle(color: AppTheme.textSecondary, fontSize: 13.5),
              ),
            ],
          ),
          actions: [
            TextButton(
              onPressed: () {
                Navigator.pop(ctx);
                Navigator.pop(context);
              },
              child: const Text('Back to Dashboard'),
            ),
            ElevatedButton(
              onPressed: () {
                Navigator.pop(ctx);
                _loadQuestions();
              },
              child: const Text('Retake Test'),
            ),
          ],
        );
      },
    );
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('${_currentLanguage.toUpperCase()} MCQ Practice'),
        actions: [
          IconButton(
            onPressed: () => ThemeService.toggleTheme(),
            tooltip: 'Toggle Theme',
            icon: Icon(
              ThemeService.isDark ? Icons.wb_sunny_outlined : Icons.nightlight_round,
              color: ThemeService.isDark ? AppTheme.orange : AppTheme.purple,
            ),
          ),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
            margin: const EdgeInsets.only(right: 14),
            decoration: BoxDecoration(
              color: AppTheme.surfaceLightDark,
              borderRadius: BorderRadius.circular(10),
              border: Border.all(color: AppTheme.borderDark),
            ),
            child: Row(
              children: [
                const Icon(Icons.timer_outlined, size: 16, color: AppTheme.cyanAccent),
                const SizedBox(width: 6),
                Text(
                  _formatTimer(_secondsRemaining),
                  style: const TextStyle(
                    fontFamily: 'monospace',
                    fontWeight: FontWeight.bold,
                    color: AppTheme.cyanAccent,
                    fontSize: 13,
                  ),
                ),
              ],
            ),
          ),
        ],
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : Column(
              children: [
                // LANGUAGE SELECTOR TABS
                _buildLanguageTabBar(),

                // PROGRESS BAR
                LinearProgressIndicator(
                  value: _questions.isEmpty ? 0 : (_currentIndex + 1) / _questions.length,
                  backgroundColor: AppTheme.surfaceDark,
                  valueColor: const AlwaysStoppedAnimation<Color>(AppTheme.primary),
                  minHeight: 3,
                ),

                // CONTENT
                Expanded(
                  child: SingleChildScrollView(
                    padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        if (_questions.isNotEmpty) ...[
                          _buildQuestionCard(_questions[_currentIndex]),
                          const SizedBox(height: 16),
                          _buildOptionsList(_questions[_currentIndex]),
                          const SizedBox(height: 16),
                          if (_revealedExplanations.contains(_currentIndex))
                            _buildExplanationCard(_questions[_currentIndex]),
                          const SizedBox(height: 20),
                          _buildNavigationControls(),
                        ],
                        const SizedBox(height: 30),
                      ],
                    ),
                  ),
                ),
              ],
            ),
    );
  }

  Widget _buildLanguageTabBar() {
    final langs = ['python', 'java', 'c'];
    return Container(
      color: AppTheme.surfaceDark,
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Row(
        children: langs.map((lang) {
          final isSelected = _currentLanguage == lang;
          return Padding(
            padding: const EdgeInsets.only(right: 8),
            child: ChoiceChip(
              label: Text(
                lang.toUpperCase(),
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.bold,
                  color: isSelected ? Colors.white : AppTheme.textSecondary,
                ),
              ),
              selected: isSelected,
              selectedColor: AppTheme.primary,
              backgroundColor: AppTheme.surfaceLightDark,
              onSelected: (val) {
                if (val && _currentLanguage != lang) {
                  setState(() => _currentLanguage = lang);
                  _loadQuestions();
                }
              },
            ),
          );
        }).toList(),
      ),
    );
  }

  Widget _buildQuestionCard(MCQQuestion q) {
    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
                decoration: BoxDecoration(
                  color: AppTheme.primary.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(8),
                ),
                child: Text(
                  'QUESTION ${_currentIndex + 1} OF ${_questions.length}',
                  style: const TextStyle(
                    color: AppTheme.primary,
                    fontSize: 11,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
              Text(
                'Score: $_score',
                style: const TextStyle(fontSize: 12, color: AppTheme.success, fontWeight: FontWeight.bold),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Text(
            q.question,
            style: const TextStyle(
              fontSize: 16,
              fontWeight: FontWeight.bold,
              color: AppTheme.textPrimary,
              height: 1.4,
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildOptionsList(MCQQuestion q) {
    final selectedOption = _userSelectedOptions[_currentIndex];

    return Column(
      children: List.generate(q.options.length, (optIdx) {
        final optText = q.options[optIdx];
        final isSelected = selectedOption == optIdx;
        final isCorrect = optIdx == q.answer;

        Color borderColor = AppTheme.borderDark;
        Color bgColor = AppTheme.surfaceDark;
        Color textColor = AppTheme.textPrimary;

        if (selectedOption != null) {
          if (isCorrect) {
            borderColor = AppTheme.success;
            bgColor = AppTheme.success.withOpacity(0.12);
            textColor = AppTheme.success;
          } else if (isSelected && !isCorrect) {
            borderColor = AppTheme.error;
            bgColor = AppTheme.error.withOpacity(0.12);
            textColor = AppTheme.error;
          }
        }

        return Container(
          margin: const EdgeInsets.only(bottom: 10),
          decoration: BoxDecoration(
            color: bgColor,
            borderRadius: BorderRadius.circular(14),
            border: Border.all(color: borderColor, width: isSelected ? 1.8 : 1),
          ),
          child: Material(
            color: Colors.transparent,
            child: InkWell(
              borderRadius: BorderRadius.circular(14),
              onTap: selectedOption != null
                  ? null
                  : () {
                      setState(() {
                        _userSelectedOptions[_currentIndex] = optIdx;
                      });
                    },
              child: Padding(
                padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                child: Row(
                  children: [
                    Container(
                      width: 26,
                      height: 26,
                      alignment: Alignment.center,
                      decoration: BoxDecoration(
                        shape: BoxShape.circle,
                        color: isSelected ? borderColor : AppTheme.surfaceLightDark,
                      ),
                      child: Text(
                        String.fromCharCode(65 + optIdx),
                        style: TextStyle(
                          fontSize: 12,
                          fontWeight: FontWeight.bold,
                          color: isSelected ? Colors.white : AppTheme.textSecondary,
                        ),
                      ),
                    ),
                    const SizedBox(width: 14),
                    Expanded(
                      child: Text(
                        optText,
                        style: TextStyle(fontSize: 14, color: textColor, fontWeight: FontWeight.w500),
                      ),
                    ),
                    if (selectedOption != null)
                      Icon(
                        isCorrect
                            ? Icons.check_circle_rounded
                            : isSelected
                                ? Icons.cancel_rounded
                                : null,
                        color: isCorrect ? AppTheme.success : AppTheme.error,
                        size: 20,
                      ),
                  ],
                ),
              ),
            ),
          ),
        );
      }),
    );
  }

  Widget _buildExplanationCard(MCQQuestion q) {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: AppTheme.surfaceLightDark,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Row(
            children: [
              Icon(Icons.lightbulb_outline_rounded, color: AppTheme.warning, size: 18),
              SizedBox(width: 8),
              Text('Explanation', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13, color: AppTheme.warning)),
            ],
          ),
          const SizedBox(height: 8),
          Text(q.explanation, style: const TextStyle(fontSize: 13, color: AppTheme.textSecondary, height: 1.4)),
        ],
      ),
    );
  }

  Widget _buildNavigationControls() {
    final selectedOption = _userSelectedOptions[_currentIndex];

    return Column(
      children: [
        if (selectedOption != null && !_revealedExplanations.contains(_currentIndex)) ...[
          OutlinedButton.icon(
            style: OutlinedButton.styleFrom(
              minimumSize: const Size.fromHeight(44),
              side: const BorderSide(color: AppTheme.warning),
            ),
            icon: const Icon(Icons.help_outline, color: AppTheme.warning, size: 16),
            label: const Text('View Detailed Explanation', style: TextStyle(color: AppTheme.warning, fontSize: 13)),
            onPressed: () {
              setState(() => _revealedExplanations.add(_currentIndex));
            },
          ),
          const SizedBox(height: 12),
        ],
        Row(
          children: [
            if (_currentIndex > 0)
              Expanded(
                child: OutlinedButton(
                  style: OutlinedButton.styleFrom(
                    minimumSize: const Size.fromHeight(46),
                    side: const BorderSide(color: AppTheme.borderDark),
                  ),
                  onPressed: () => setState(() => _currentIndex--),
                  child: const Text('← Previous', style: TextStyle(color: AppTheme.textSecondary)),
                ),
              ),
            if (_currentIndex > 0) const SizedBox(width: 12),
            Expanded(
              child: GradientButton(
                text: _currentIndex < _questions.length - 1 ? 'Next Question →' : 'Submit Assessment',
                height: 46,
                onPressed: () {
                  if (_currentIndex < _questions.length - 1) {
                    setState(() => _currentIndex++);
                  } else {
                    _showScoreSummary();
                  }
                },
              ),
            ),
          ],
        ),
      ],
    );
  }
}
