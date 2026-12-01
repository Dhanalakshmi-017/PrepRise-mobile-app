import 'dart:convert';
import 'package:flutter/material.dart';
import 'package:flutter/services.dart';
import '../theme/app_theme.dart';
import '../models/dsa_problem.dart';
import '../services/gemini_service.dart';
import '../services/storage_service.dart';
import '../services/theme_service.dart';
import '../widgets/gradient_button.dart';

class DSAPracticeScreen extends StatefulWidget {
  const DSAPracticeScreen({super.key});

  @override
  State<DSAPracticeScreen> createState() => _DSAPracticeScreenState();
}

class _DSAPracticeScreenState extends State<DSAPracticeScreen> {
  final GeminiService _geminiService = GeminiService();
  final TextEditingController _codeController = TextEditingController();

  List<DSAProblem> _problems = [];
  DSAProblem? _selectedProblem;
  String _selectedLanguage = 'python';
  String _filterDifficulty = 'All';

  bool _isLoading = true;
  bool _isExplaining = false;
  String? _aiExplanation;
  List<String> _solvedProblemIds = [];

  @override
  void initState() {
    super.initState();
    _loadData();
  }

  @override
  void dispose() {
    _codeController.dispose();
    super.dispose();
  }

  Future<void> _loadData() async {
    final solved = await StorageService.getCompletedDsaList();
    List<DSAProblem> loaded = [];

    try {
      final jsonStr = await rootBundle.loadString('assets/data/dsa_questions.json');
      final Map<String, dynamic> data = jsonDecode(jsonStr);
      data.forEach((key, val) {
        if (val is Map<String, dynamic>) {
          loaded.add(DSAProblem.fromJson(key, val));
        }
      });
    } catch (_) {
      // Fallback DSA questions
      loaded = _getFallbackProblems();
    }

    if (loaded.isEmpty) {
      loaded = _getFallbackProblems();
    }

    if (mounted) {
      setState(() {
        _problems = loaded;
        _solvedProblemIds = solved;
        _selectedProblem = loaded.first;
        _updateCodeForLanguage();
        _isLoading = false;
      });
    }
  }

  void _updateCodeForLanguage() {
    if (_selectedProblem != null) {
      final starter = _selectedProblem!.starterCode[_selectedLanguage] ??
          '// Write your $_selectedLanguage solution here\n';
      _codeController.text = starter;
      _aiExplanation = null;
    }
  }

  Future<void> _explainWithGemini() async {
    if (_selectedProblem == null || _codeController.text.trim().isEmpty) return;

    setState(() {
      _isExplaining = true;
      _aiExplanation = null;
    });

    final explanation = await _geminiService.explainDSACode(
      problemTitle: _selectedProblem!.title,
      userCode: _codeController.text.trim(),
      language: _selectedLanguage,
    );

    if (mounted) {
      setState(() {
        _aiExplanation = explanation;
        _isExplaining = false;
      });
    }
  }

  Future<void> _toggleSolved() async {
    if (_selectedProblem == null) return;
    await StorageService.toggleDsaCompleted(_selectedProblem!.id);
    final updated = await StorageService.getCompletedDsaList();
    setState(() {
      _solvedProblemIds = updated;
    });
  }

  List<DSAProblem> get _filteredProblems {
    if (_filterDifficulty == 'All') return _problems;
    return _problems.where((p) => p.difficulty.toLowerCase() == _filterDifficulty.toLowerCase()).toList();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('DSA Progress Tracker & Lab'),
        actions: [
          IconButton(
            onPressed: () => ThemeService.toggleTheme(),
            tooltip: 'Toggle Theme',
            icon: Icon(
              ThemeService.isDark ? Icons.wb_sunny_outlined : Icons.nightlight_round,
              color: ThemeService.isDark ? AppTheme.orange : AppTheme.purple,
            ),
          ),
        ],
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : Column(
              children: [
                // DIFFICULTY FILTER CHIPS
                _buildFilterChips(),

                Expanded(
                  child: SingleChildScrollView(
                    padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 12),
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        // PROBLEM PICKER DROPDOWN / LIST
                        _buildProblemSelector(),
                        const SizedBox(height: 16),

                        if (_selectedProblem != null) ...[
                          // PROBLEM DETAILS CARD
                          _buildProblemDetailCard(_selectedProblem!),
                          const SizedBox(height: 16),

                          // CODE EDITOR WORKSPACE
                          _buildCodeWorkspace(),
                          const SizedBox(height: 16),

                          // RUN & EXPLAIN ACTION
                          GradientButton(
                            text: _isExplaining ? 'Analyzing with Gemini AI...' : 'Analyze Big-O & Explain Code',
                            gradientColors: const [AppTheme.cyanAccent, AppTheme.primary],
                            icon: Icons.auto_awesome,
                            isLoading: _isExplaining,
                            onPressed: _isExplaining ? null : _explainWithGemini,
                          ),
                          const SizedBox(height: 12),

                          // TOGGLE SOLVED BUTTON
                          OutlinedButton.icon(
                            style: OutlinedButton.styleFrom(
                              minimumSize: const Size.fromHeight(46),
                              side: BorderSide(
                                color: _solvedProblemIds.contains(_selectedProblem!.id)
                                    ? AppTheme.success
                                    : AppTheme.borderDark,
                              ),
                            ),
                            icon: Icon(
                              _solvedProblemIds.contains(_selectedProblem!.id)
                                  ? Icons.check_circle_rounded
                                  : Icons.check_circle_outline_rounded,
                              color: _solvedProblemIds.contains(_selectedProblem!.id)
                                  ? AppTheme.success
                                  : AppTheme.textSecondary,
                            ),
                            label: Text(
                              _solvedProblemIds.contains(_selectedProblem!.id)
                                  ? 'Solved & Mastered'
                                  : 'Mark as Completed',
                              style: TextStyle(
                                color: _solvedProblemIds.contains(_selectedProblem!.id)
                                    ? AppTheme.success
                                    : AppTheme.textSecondary,
                              ),
                            ),
                            onPressed: _toggleSolved,
                          ),

                          // GEMINI AI CODE REVIEW CARD
                          if (_aiExplanation != null) ...[
                            const SizedBox(height: 20),
                            _buildAiExplanationCard(_aiExplanation!),
                          ],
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

  Widget _buildFilterChips() {
    final filters = ['All', 'Easy', 'Medium', 'Hard'];
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      color: AppTheme.surfaceDark,
      child: Row(
        children: filters.map((f) {
          final isSelected = _filterDifficulty == f;
          return Padding(
            padding: const EdgeInsets.only(right: 8),
            child: FilterChip(
              label: Text(f, style: TextStyle(fontSize: 12, color: isSelected ? Colors.white : AppTheme.textSecondary)),
              selected: isSelected,
              selectedColor: AppTheme.primary,
              backgroundColor: AppTheme.surfaceLightDark,
              onSelected: (_) {
                setState(() {
                  _filterDifficulty = f;
                  if (_filteredProblems.isNotEmpty) {
                    _selectedProblem = _filteredProblems.first;
                    _updateCodeForLanguage();
                  }
                });
              },
            ),
          );
        }).toList(),
      ),
    );
  }

  Widget _buildProblemSelector() {
    return Container(
      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 4),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: DropdownButtonHideUnderline(
        child: DropdownButton<DSAProblem>(
          value: _selectedProblem,
          isExpanded: true,
          dropdownColor: AppTheme.surfaceLightDark,
          items: _filteredProblems.map((prob) {
            final isSolved = _solvedProblemIds.contains(prob.id);
            return DropdownMenuItem(
              value: prob,
              child: Row(
                children: [
                  Icon(
                    isSolved ? Icons.check_circle : Icons.circle_outlined,
                    size: 16,
                    color: isSolved ? AppTheme.success : AppTheme.textMuted,
                  ),
                  const SizedBox(width: 8),
                  Expanded(
                    child: Text(
                      '#${prob.id} ${prob.title}',
                      style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w600),
                      overflow: TextOverflow.ellipsis,
                    ),
                  ),
                  Container(
                    padding: const EdgeInsets.symmetric(horizontal: 6, vertical: 2),
                    decoration: BoxDecoration(
                      color: _getDifficultyColor(prob.difficulty).withOpacity(0.15),
                      borderRadius: BorderRadius.circular(6),
                    ),
                    child: Text(
                      prob.difficulty,
                      style: TextStyle(
                        fontSize: 10,
                        fontWeight: FontWeight.bold,
                        color: _getDifficultyColor(prob.difficulty),
                      ),
                    ),
                  ),
                ],
              ),
            );
          }).toList(),
          onChanged: (prob) {
            if (prob != null) {
              setState(() {
                _selectedProblem = prob;
                _updateCodeForLanguage();
              });
            }
          },
        ),
      ),
    );
  }

  Widget _buildProblemDetailCard(DSAProblem p) {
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
              Text(
                p.title,
                style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold, color: AppTheme.textPrimary),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                decoration: BoxDecoration(
                  color: AppTheme.cyanAccent.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Text(
                  p.topic,
                  style: const TextStyle(fontSize: 11, color: AppTheme.cyanAccent, fontWeight: FontWeight.w600),
                ),
              ),
            ],
          ),
          const SizedBox(height: 10),
          Text(
            p.description,
            style: const TextStyle(fontSize: 13.5, color: AppTheme.textSecondary, height: 1.4),
          ),
          if (p.examples.isNotEmpty) ...[
            const SizedBox(height: 12),
            const Text('Example 1:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 12.5)),
            const SizedBox(height: 4),
            Container(
              padding: const EdgeInsets.all(10),
              width: double.infinity,
              decoration: BoxDecoration(
                color: AppTheme.surfaceLightDark,
                borderRadius: BorderRadius.circular(8),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('Input: ${p.examples.first['input']}',
                      style: const TextStyle(fontFamily: 'monospace', fontSize: 12)),
                  Text('Output: ${p.examples.first['output']}',
                      style: const TextStyle(fontFamily: 'monospace', fontSize: 12, color: AppTheme.success)),
                  if (p.examples.first['explanation']?.isNotEmpty ?? false)
                    Text('Explanation: ${p.examples.first['explanation']}',
                        style: const TextStyle(fontSize: 11.5, color: AppTheme.textMuted)),
                ],
              ),
            ),
          ],
        ],
      ),
    );
  }

  Widget _buildCodeWorkspace() {
    return Container(
      decoration: BoxDecoration(
        color: const Color(0xFF0F172A),
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Column(
        children: [
          // EDITOR HEADER: LANGUAGE SELECTOR
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 8),
            decoration: const BoxDecoration(
              color: AppTheme.surfaceLightDark,
              borderRadius: BorderRadius.vertical(top: Radius.circular(15)),
            ),
            child: Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Row(
                  children: [
                    Icon(Icons.code_rounded, size: 16, color: AppTheme.primary),
                    SizedBox(width: 6),
                    Text('Code Sandbox', style: TextStyle(fontSize: 12, fontWeight: FontWeight.w600)),
                  ],
                ),
                DropdownButton<String>(
                  value: _selectedLanguage,
                  dropdownColor: AppTheme.surfaceLightDark,
                  underline: const SizedBox(),
                  isDense: true,
                  items: const [
                    DropdownMenuItem(value: 'python', child: Text('Python', style: TextStyle(fontSize: 12))),
                    DropdownMenuItem(value: 'java', child: Text('Java', style: TextStyle(fontSize: 12))),
                    DropdownMenuItem(value: 'c', child: Text('C', style: TextStyle(fontSize: 12))),
                  ],
                  onChanged: (val) {
                    if (val != null) {
                      setState(() {
                        _selectedLanguage = val;
                        _updateCodeForLanguage();
                      });
                    }
                  },
                ),
              ],
            ),
          ),
          // CODE TEXTFIELD
          Padding(
            padding: const EdgeInsets.all(12),
            child: TextField(
              controller: _codeController,
              maxLines: 9,
              style: const TextStyle(fontFamily: 'monospace', fontSize: 12.5, height: 1.4, color: Color(0xFFE2E8F0)),
              decoration: const InputDecoration(
                border: InputBorder.none,
                filled: false,
                contentPadding: EdgeInsets.zero,
              ),
            ),
          ),
        ],
      ),
    );
  }

  Widget _buildAiExplanationCard(String text) {
    return Container(
      padding: const EdgeInsets.all(18),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.cyanAccent.withOpacity(0.5)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          const Row(
            children: [
              Icon(Icons.psychology_rounded, color: AppTheme.cyanAccent, size: 20),
              SizedBox(width: 8),
              Text(
                'Gemini AI Algorithmic Review',
                style: TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: AppTheme.cyanAccent),
              ),
            ],
          ),
          const Divider(color: AppTheme.borderDark, height: 24),
          Text(
            text,
            style: const TextStyle(fontSize: 13, color: AppTheme.textPrimary, height: 1.45),
          ),
        ],
      ),
    );
  }

  Color _getDifficultyColor(String diff) {
    switch (diff.toLowerCase()) {
      case 'easy':
        return AppTheme.success;
      case 'medium':
        return AppTheme.warning;
      case 'hard':
        return AppTheme.error;
      default:
        return AppTheme.primary;
    }
  }

  List<DSAProblem> _getFallbackProblems() {
    return [
      DSAProblem(
        id: '1',
        title: 'Two Sum',
        difficulty: 'Easy',
        topic: 'Array',
        description: 'Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.',
        examples: [
          {'input': 'nums = [2,7,11,15], target = 9', 'output': '[0,1]', 'explanation': 'nums[0] + nums[1] == 9'}
        ],
        constraints: ['2 <= nums.length <= 10^4', '-10^9 <= nums[i] <= 10^9'],
        testCases: [],
        starterCode: {
          'python': 'class Solution:\n    def twoSum(self, nums: list[int], target: int) -> list[int]:\n        # Use hash map for O(N) lookup\n        pass',
          'java': 'class Solution {\n    public int[] twoSum(int[] nums, int target) {\n        // Use HashMap for O(N)\n        return new int[]{};\n    }\n}',
          'c': 'int* twoSum(int* nums, int numsSize, int target, int* returnSize) {\n    return NULL;\n}',
        },
      ),
      DSAProblem(
        id: '2',
        title: 'Valid Parentheses',
        difficulty: 'Easy',
        topic: 'Stack',
        description: 'Given a string s containing just the characters "(", ")", "{", "}", "[" and "]", determine if the input string is valid.',
        examples: [
          {'input': 's = "()[]{}"', 'output': 'true', 'explanation': 'Brackets are matched in correct order.'}
        ],
        constraints: ['1 <= s.length <= 10^4'],
        testCases: [],
        starterCode: {
          'python': 'class Solution:\n    def isValid(self, s: str) -> bool:\n        stack = []\n        pass',
          'java': 'class Solution {\n    public boolean isValid(String s) {\n        return true;\n    }\n}',
          'c': 'bool isValid(char* s) {\n    return true;\n}',
        },
      ),
    ];
  }
}
