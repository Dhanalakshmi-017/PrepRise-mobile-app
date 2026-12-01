import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../config/app_constants.dart';
import '../models/interview_question.dart';
import '../models/evaluation_result.dart';
import '../models/interview_history_item.dart';
import '../services/gemini_service.dart';
import '../services/storage_service.dart';
import '../services/history_service.dart';
import '../services/theme_service.dart';
import '../widgets/gradient_button.dart';

class HRInterviewScreen extends StatefulWidget {
  const HRInterviewScreen({super.key});

  @override
  State<HRInterviewScreen> createState() => _HRInterviewScreenState();
}

class _HRInterviewScreenState extends State<HRInterviewScreen> {
  final GeminiService _geminiService = GeminiService();
  final TextEditingController _answerController = TextEditingController();

  String _selectedRole = AppConstants.targetRoles.first;
  String _selectedDifficulty = AppConstants.difficultyLevels.first;
  bool _isResumeBased = false;

  bool _isGenerating = false;
  bool _isEvaluating = false;

  List<InterviewQuestion> _questions = [];
  int _currentIndex = 0;
  EvaluationResult? _lastEvaluation;

  @override
  void initState() {
    super.initState();
    _startNewSession();
  }

  @override
  void dispose() {
    _answerController.dispose();
    super.dispose();
  }

  Future<void> _startNewSession() async {
    setState(() {
      _isGenerating = true;
      _questions = [];
      _currentIndex = 0;
      _lastEvaluation = null;
      _answerController.clear();
    });

    final list = await _geminiService.generateHRQuestions(
      role: _selectedRole,
      difficulty: _selectedDifficulty,
    );

    if (mounted) {
      setState(() {
        _questions = list;
        _isGenerating = false;
      });
    }
  }

  Future<void> _submitAnswer() async {
    if (_answerController.text.trim().isEmpty || _questions.isEmpty) return;

    setState(() {
      _isEvaluating = true;
      _lastEvaluation = null;
    });

    final currentQ = _questions[_currentIndex];
    final result = await _geminiService.evaluateAnswer(
      question: currentQ.questionText,
      answer: _answerController.text.trim(),
      role: _selectedRole,
      interviewType: 'HR Behavioral',
    );

    await StorageService.recordInterviewScore(result.overallScore);

    if (mounted) {
      setState(() {
        _lastEvaluation = result;
        _isEvaluating = false;
      });
    }
  }

  Future<void> _nextQuestion() async {
    if (_currentIndex < _questions.length - 1) {
      setState(() {
        _currentIndex++;
        _lastEvaluation = null;
        _answerController.clear();
      });
    } else {
      final score = _lastEvaluation?.overallScore ?? 80;
      await HistoryService.addHistoryItem(
        InterviewHistoryItem(
          type: 'HR Behavioral Interview',
          track: [_selectedRole],
          dateStr: '${DateTime.now().day} Sep 2026',
          questionsCount: _questions.length,
          difficulty: _selectedDifficulty,
          overallScore: score,
          grade: score >= 85 ? 'GRADE A' : score >= 70 ? 'GRADE B' : 'GRADE C',
          verdict: score >= 75 ? 'Job Ready • Excellent STAR Communication' : 'Promising • Practice Recommended',
          strengths: _lastEvaluation?.keyStrengths ?? ['Good context awareness'],
          improvements: _lastEvaluation?.areasForImprovement ?? ['Provide more quantified metrics'],
          domainBreakdown: {
            'communication': score,
            'behavioral_alignment': (score + 2).clamp(0, 100),
            'star_methodology': (score - 4).clamp(0, 100),
            'role_relevance': score,
          },
          topicPerformance: [],
          timestamp: DateTime.now().millisecondsSinceEpoch / 1000.0,
        ),
      );

      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(
            content: Text('Interview session complete! Scores saved to your readiness dashboard.'),
            backgroundColor: AppTheme.success,
          ),
        );
        Navigator.pop(context);
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('AI HR Mock Interview'),
        actions: [
          IconButton(
            onPressed: () => ThemeService.toggleTheme(),
            tooltip: 'Toggle Theme',
            icon: Icon(
              ThemeService.isDark ? Icons.wb_sunny_outlined : Icons.nightlight_round,
              color: ThemeService.isDark ? AppTheme.orange : AppTheme.purple,
            ),
          ),
          IconButton(
            icon: const Icon(Icons.refresh_rounded),
            tooltip: 'Regenerate Questions',
            onPressed: _isGenerating || _isEvaluating ? null : _startNewSession,
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // SETUP DROPDOWNS
            _buildSetupControls(),
            const SizedBox(height: 18),

            if (_isGenerating)
              const Center(
                child: Padding(
                  padding: EdgeInsets.symmetric(vertical: 40),
                  child: Column(
                    children: [
                      CircularProgressIndicator(),
                      SizedBox(height: 16),
                      Text(
                        'Gemini AI is crafting contextual HR interview questions...',
                        style: TextStyle(color: AppTheme.textSecondary),
                      ),
                    ],
                  ),
                ),
              )
            else if (_questions.isNotEmpty) ...[
              // QUESTION CARD
              _buildQuestionCard(),
              const SizedBox(height: 16),

              // ANSWER INPUT FIELD
              _buildAnswerField(),
              const SizedBox(height: 16),

              // ACTION BUTTONS
              GradientButton(
                text: _isEvaluating ? 'Evaluating with Gemini...' : 'Evaluate Answer with AI',
                icon: Icons.auto_awesome_rounded,
                isLoading: _isEvaluating,
                onPressed: _isEvaluating ? null : _submitAnswer,
              ),

              // EVALUATION RESULTS
              if (_lastEvaluation != null) ...[
                const SizedBox(height: 20),
                _buildEvaluationResultCard(_lastEvaluation!),
                const SizedBox(height: 16),
                GradientButton(
                  text: _currentIndex < _questions.length - 1 ? 'Next Question →' : 'Finish & Save Session',
                  gradientColors: const [AppTheme.success, Color(0xFF059669)],
                  icon: Icons.check_circle_outline,
                  onPressed: _nextQuestion,
                ),
              ],
            ],
            const SizedBox(height: 30),
          ],
        ),
      ),
    );
  }

  Widget _buildSetupControls() {
    return Container(
      padding: const EdgeInsets.all(16),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              ChoiceChip(
                label: const Text('Role-Based', style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold)),
                selected: !_isResumeBased,
                selectedColor: AppTheme.accent,
                backgroundColor: AppTheme.surfaceLightDark,
                onSelected: (val) {
                  if (val && _isResumeBased) {
                    setState(() => _isResumeBased = false);
                    _startNewSession();
                  }
                },
              ),
              const SizedBox(width: 8),
              ChoiceChip(
                label: const Text('Resume-Based', style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold)),
                selected: _isResumeBased,
                selectedColor: AppTheme.primary,
                backgroundColor: AppTheme.surfaceLightDark,
                onSelected: (val) {
                  if (val && !_isResumeBased) {
                    setState(() => _isResumeBased = true);
                    _startNewSession();
                  }
                },
              ),
            ],
          ),
          const SizedBox(height: 12),
          Text(
            _isResumeBased ? 'Target Role & Resume Context' : 'Target Role & Level',
            style: const TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary),
          ),
          const SizedBox(height: 8),
          DropdownButtonFormField<String>(
            value: _selectedRole,
            dropdownColor: AppTheme.surfaceLightDark,
            decoration: const InputDecoration(contentPadding: EdgeInsets.symmetric(horizontal: 14, vertical: 10)),
            items: AppConstants.targetRoles.map((role) {
              return DropdownMenuItem(value: role, child: Text(role, style: const TextStyle(fontSize: 14)));
            }).toList(),
            onChanged: (val) {
              if (val != null) {
                setState(() => _selectedRole = val);
                _startNewSession();
              }
            },
          ),
        ],
      ),
    );
  }

  Widget _buildQuestionCard() {
    final q = _questions[_currentIndex];
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.accent.withOpacity(0.4)),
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
                  color: AppTheme.accent.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(8),
                ),
                child: Text(
                  'QUESTION ${_currentIndex + 1} OF ${_questions.length}',
                  style: const TextStyle(
                    color: AppTheme.accent,
                    fontSize: 11,
                    fontWeight: FontWeight.bold,
                    letterSpacing: 0.5,
                  ),
                ),
              ),
              Text(
                q.category,
                style: const TextStyle(fontSize: 12, color: AppTheme.textMuted),
              ),
            ],
          ),
          const SizedBox(height: 14),
          Text(
            q.questionText,
            style: const TextStyle(
              fontSize: 18,
              fontWeight: FontWeight.bold,
              color: AppTheme.textPrimary,
              height: 1.35,
            ),
          ),
          if (q.contextTip != null) ...[
            const SizedBox(height: 12),
            Container(
              padding: const EdgeInsets.all(10),
              decoration: BoxDecoration(
                color: AppTheme.surfaceLightDark,
                borderRadius: BorderRadius.circular(10),
              ),
              child: Row(
                children: [
                  const Icon(Icons.info_outline, size: 16, color: AppTheme.cyanAccent),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      'Tip: ${q.contextTip}',
                      style: const TextStyle(fontSize: 12, color: AppTheme.cyanAccent),
                    ),
                  ),
                ],
              ),
            ),
          ],
        ],
      ),
    );
  }

  Widget _buildAnswerField() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            const Text(
              'Your Response (STAR Format)',
              style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary),
            ),
            TextButton.icon(
              icon: const Icon(Icons.paste_rounded, size: 14),
              label: const Text('Sample Answer', style: TextStyle(fontSize: 12)),
              onPressed: () {
                _answerController.text =
                    'In my final year capstone project, our backend service crashed under 500 simultaneous users due to unindexed database queries. I took ownership of the profiling, introduced composite B-Tree indexes, and configured Redis query caching. As a result, our latency dropped by 65% and the presentation was delivered with zero downtime.';
              },
            ),
          ],
        ),
        const SizedBox(height: 6),
        TextField(
          controller: _answerController,
          maxLines: 6,
          decoration: const InputDecoration(
            hintText: 'Describe the Situation, Task, your specific Action, and the measurable Result...',
          ),
        ),
      ],
    );
  }

  Widget _buildEvaluationResultCard(EvaluationResult eval) {
    Color scoreColor = eval.overallScore >= 80
        ? AppTheme.success
        : eval.overallScore >= 60
            ? AppTheme.warning
            : AppTheme.error;

    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: scoreColor.withOpacity(0.5)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('AI Rubric Score', style: TextStyle(color: AppTheme.textSecondary, fontSize: 12)),
                  Text(
                    '${eval.overallScore} / 100',
                    style: TextStyle(color: scoreColor, fontSize: 26, fontWeight: FontWeight.bold),
                  ),
                ],
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 12, vertical: 6),
                decoration: BoxDecoration(
                  color: scoreColor.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(20),
                ),
                child: Text(
                  eval.rating.toUpperCase(),
                  style: TextStyle(color: scoreColor, fontSize: 12, fontWeight: FontWeight.bold),
                ),
              ),
            ],
          ),
          const Divider(color: AppTheme.borderDark, height: 28),

          // STRENGTHS
          const Text('Key Strengths:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
          const SizedBox(height: 6),
          ...eval.keyStrengths.map((s) => Padding(
                padding: const EdgeInsets.only(bottom: 4),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Icon(Icons.check_circle, color: AppTheme.success, size: 16),
                    const SizedBox(width: 8),
                    Expanded(child: Text(s, style: const TextStyle(fontSize: 13, color: AppTheme.textPrimary))),
                  ],
                ),
              )),
          const SizedBox(height: 12),

          // IMPROVEMENTS
          const Text('Areas for Improvement:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
          const SizedBox(height: 6),
          ...eval.areasForImprovement.map((imp) => Padding(
                padding: const EdgeInsets.only(bottom: 4),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Icon(Icons.error_outline, color: AppTheme.warning, size: 16),
                    const SizedBox(width: 8),
                    Expanded(child: Text(imp, style: const TextStyle(fontSize: 13, color: AppTheme.textPrimary))),
                  ],
                ),
              )),
          const SizedBox(height: 14),

          // DETAILED RECRUITER FEEDBACK
          const Text('Recruiter Feedback:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 14)),
          const SizedBox(height: 4),
          Text(eval.detailedFeedback, style: const TextStyle(fontSize: 13, color: AppTheme.textSecondary, height: 1.4)),
          const SizedBox(height: 14),

          // MODEL ANSWER
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: AppTheme.surfaceLightDark,
              borderRadius: BorderRadius.circular(10),
            ),
            child: Column(
              crossAxisAlignment: CrossAxisAlignment.start,
              children: [
                const Text('Benchmark Ideal Answer:',
                    style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12.5, color: AppTheme.accent)),
                const SizedBox(height: 4),
                Text(eval.modelAnswer,
                    style: const TextStyle(fontSize: 12.5, color: AppTheme.textPrimary, height: 1.35)),
              ],
            ),
          ),
        ],
      ),
    );
  }
}
