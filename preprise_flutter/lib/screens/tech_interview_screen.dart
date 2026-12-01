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

class TechInterviewScreen extends StatefulWidget {
  const TechInterviewScreen({super.key});

  @override
  State<TechInterviewScreen> createState() => _TechInterviewScreenState();
}

class _TechInterviewScreenState extends State<TechInterviewScreen> {
  final GeminiService _geminiService = GeminiService();
  final TextEditingController _codeController = TextEditingController();

  String _selectedDomain = AppConstants.technicalDomains.first;
  String _selectedRole = AppConstants.targetRoles.first;
  String _selectedDifficulty = AppConstants.difficultyLevels.first;

  bool _isGenerating = false;
  bool _isEvaluating = false;

  List<InterviewQuestion> _questions = [];
  int _currentIndex = 0;
  EvaluationResult? _lastEvaluation;

  @override
  void initState() {
    super.initState();
    _fetchTechQuestions();
  }

  @override
  void dispose() {
    _codeController.dispose();
    super.dispose();
  }

  Future<void> _fetchTechQuestions() async {
    setState(() {
      _isGenerating = true;
      _questions = [];
      _currentIndex = 0;
      _lastEvaluation = null;
      _codeController.clear();
    });

    final list = await _geminiService.generateTechnicalQuestions(
      domain: _selectedDomain,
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

  Future<void> _evaluateTechnicalAnswer() async {
    if (_codeController.text.trim().isEmpty || _questions.isEmpty) return;

    setState(() {
      _isEvaluating = true;
      _lastEvaluation = null;
    });

    final q = _questions[_currentIndex];
    final result = await _geminiService.evaluateAnswer(
      question: q.questionText,
      answer: _codeController.text.trim(),
      role: _selectedRole,
      interviewType: 'Technical Architecture & Code',
    );

    await StorageService.recordInterviewScore(result.overallScore);

    if (mounted) {
      setState(() {
        _lastEvaluation = result;
        _isEvaluating = false;
      });
    }
  }

  Future<void> _finishInterview() async {
    final score = _lastEvaluation?.overallScore ?? 82;
    await HistoryService.addHistoryItem(
      InterviewHistoryItem(
        type: 'Technical Interview',
        track: [_selectedDomain],
        dateStr: '${DateTime.now().day} Sep 2026',
        questionsCount: _questions.length,
        difficulty: _selectedDifficulty,
        overallScore: score,
        grade: score >= 80 ? 'GRADE A' : score >= 65 ? 'GRADE B' : 'GRADE C',
        verdict: score >= 75
            ? 'Strong System & Algorithmic Foundation'
            : 'Foundational Knowledge • Practice Recommended',
        strengths: _lastEvaluation?.keyStrengths ?? ['Good architectural awareness'],
        improvements: _lastEvaluation?.areasForImprovement ?? ['Elaborate on edge cases and Big-O bounds'],
        domainBreakdown: {
          'technical_knowledge': score,
          'problem_solving': (score - 4).clamp(0, 100),
          'coding_ability': _lastEvaluation?.technicalAccuracyScore ?? score,
          'conceptual_understanding': score,
        },
        topicPerformance: [],
        timestamp: DateTime.now().millisecondsSinceEpoch / 1000.0,
      ),
    );

    if (!mounted) return;
    ScaffoldMessenger.of(context).showSnackBar(
      const SnackBar(
        content: Text('Technical Arena complete! Session saved to your history.'),
        backgroundColor: AppTheme.success,
      ),
    );
    Navigator.pop(context);
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Technical Coding Arena'),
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
            onPressed: _isGenerating || _isEvaluating ? null : _fetchTechQuestions,
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // DOMAIN SELECTOR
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
                  const Text(
                    'Select Technical Domain',
                    style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary),
                  ),
                  const SizedBox(height: 8),
                  DropdownButtonFormField<String>(
                    value: _selectedDomain,
                    dropdownColor: AppTheme.surfaceLightDark,
                    items: AppConstants.technicalDomains.map((d) {
                      return DropdownMenuItem(value: d, child: Text(d, style: const TextStyle(fontSize: 13.5)));
                    }).toList(),
                    onChanged: (val) {
                      if (val != null) {
                        setState(() => _selectedDomain = val);
                        _fetchTechQuestions();
                      }
                    },
                  ),
                ],
              ),
            ),
            const SizedBox(height: 18),

            if (_isGenerating)
              const Center(
                child: Padding(
                  padding: EdgeInsets.symmetric(vertical: 40),
                  child: Column(
                    children: [
                      CircularProgressIndicator(color: AppTheme.primary),
                      SizedBox(height: 16),
                      Text(
                        'Generating technical interview challenge via Gemini AI...',
                        style: TextStyle(color: AppTheme.textSecondary),
                      ),
                    ],
                  ),
                ),
              )
            else if (_questions.isNotEmpty) ...[
              _buildTechQuestionCard(),
              const SizedBox(height: 16),

              // CODE / TEXT INPUT
              _buildCodeInputField(),
              const SizedBox(height: 16),

              GradientButton(
                text: _isEvaluating ? 'Evaluating Code with Gemini...' : 'Analyze Architecture & Code',
                gradientColors: const [AppTheme.primary, AppTheme.cyanAccent],
                icon: Icons.code_rounded,
                isLoading: _isEvaluating,
                onPressed: _isEvaluating ? null : _evaluateTechnicalAnswer,
              ),

              if (_lastEvaluation != null) ...[
                const SizedBox(height: 20),
                _buildTechEvaluationCard(_lastEvaluation!),
                const SizedBox(height: 16),
                GradientButton(
                  text: _currentIndex < _questions.length - 1 ? 'Next Technical Problem →' : 'Complete Arena',
                  gradientColors: const [AppTheme.success, Color(0xFF059669)],
                  icon: Icons.navigate_next,
                  onPressed: () {
                    if (_currentIndex < _questions.length - 1) {
                      setState(() {
                        _currentIndex++;
                        _lastEvaluation = null;
                        _codeController.clear();
                      });
                    } else {
                      _finishInterview();
                    }
                  },
                ),
              ],
            ],
            const SizedBox(height: 30),
          ],
        ),
      ),
    );
  }

  Widget _buildTechQuestionCard() {
    final q = _questions[_currentIndex];
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.primary.withOpacity(0.4)),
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
                  'PROBLEM ${_currentIndex + 1} OF ${_questions.length}',
                  style: const TextStyle(
                    color: AppTheme.primary,
                    fontSize: 11,
                    fontWeight: FontWeight.bold,
                  ),
                ),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                decoration: BoxDecoration(
                  color: AppTheme.surfaceLightDark,
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Text(
                  q.category,
                  style: const TextStyle(fontSize: 11, color: AppTheme.cyanAccent),
                ),
              ),
            ],
          ),
          const SizedBox(height: 14),
          Text(
            q.questionText,
            style: const TextStyle(
              fontSize: 17,
              fontWeight: FontWeight.bold,
              color: AppTheme.textPrimary,
              height: 1.35,
            ),
          ),
          if (q.contextTip != null) ...[
            const SizedBox(height: 12),
            Text(
              'Key expectation: ${q.contextTip}',
              style: const TextStyle(fontSize: 12, color: AppTheme.textMuted, fontStyle: FontStyle.italic),
            ),
          ],
        ],
      ),
    );
  }

  Widget _buildCodeInputField() {
    return Column(
      crossAxisAlignment: CrossAxisAlignment.start,
      children: [
        Row(
          mainAxisAlignment: MainAxisAlignment.spaceBetween,
          children: [
            const Text(
              'Technical Solution / Pseudo-code / Architecture',
              style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary),
            ),
            TextButton.icon(
              icon: const Icon(Icons.code, size: 14),
              label: const Text('Insert Sample', style: TextStyle(fontSize: 12)),
              onPressed: () {
                _codeController.text = r'''
// High concurrency caching with Mutex lock to prevent Cache Stampede
public async Task<DataResult> GetDataAsync(string key) {
    var cached = await _redis.GetAsync(key);
    if (cached != null) return cached;

    // Acquire distributed lock for single worker DB query
    using (var lockHandle = await _redis.AcquireLockAsync($"lock:{key}", timeout: 5000)) {
        // Double check cache
        cached = await _redis.GetAsync(key);
        if (cached != null) return cached;

        var freshData = await _db.QueryAsync(key);
        await _redis.SetAsync(key, freshData, TimeSpan.FromMinutes(10));
        return freshData;
    }
}
''';
              },
            ),
          ],
        ),
        const SizedBox(height: 6),
        TextField(
          controller: _codeController,
          maxLines: 8,
          style: const TextStyle(fontFamily: 'monospace', fontSize: 13),
          decoration: const InputDecoration(
            hintText: 'Write your technical explanation, algorithmic approach, Big-O bounds, or code...',
          ),
        ),
      ],
    );
  }

  Widget _buildTechEvaluationCard(EvaluationResult eval) {
    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: AppTheme.cyanAccent.withOpacity(0.5)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                'Technical Score: ${eval.overallScore}%',
                style: const TextStyle(fontSize: 20, fontWeight: FontWeight.bold, color: AppTheme.cyanAccent),
              ),
              Text(
                'Accuracy: ${eval.technicalAccuracyScore}%',
                style: const TextStyle(fontSize: 13, color: AppTheme.textSecondary),
              ),
            ],
          ),
          const SizedBox(height: 12),
          Text(eval.detailedFeedback, style: const TextStyle(fontSize: 13, color: AppTheme.textPrimary, height: 1.4)),
          const SizedBox(height: 14),
          const Text('Optimal Architecture / Tradeoffs:',
              style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13, color: AppTheme.primary)),
          const SizedBox(height: 4),
          Text(eval.modelAnswer, style: const TextStyle(fontSize: 12.5, color: AppTheme.textSecondary, height: 1.35)),
        ],
      ),
    );
  }
}
