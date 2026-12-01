import 'dart:convert';
import 'package:flutter/services.dart';
import '../models/mcq_question.dart';
import '../models/coding_problem.dart';
import '../models/interview_qa.dart';
import '../models/dsa_problem.dart';

class QuestionDataService {
  static final QuestionDataService _instance = QuestionDataService._internal();
  factory QuestionDataService() => _instance;
  QuestionDataService._internal();

  Map<String, dynamic>? _cachedData;

  Future<void> _ensureLoaded() async {
    if (_cachedData != null) return;
    try {
      final jsonStr = await rootBundle.loadString('assets/data/all_preprise_data.json');
      _cachedData = jsonDecode(jsonStr);
    } catch (e) {
      _cachedData = {};
    }
  }

  /// Get MCQs for language ('python', 'java', 'c')
  Future<List<MCQQuestion>> getMCQs(String language) async {
    await _ensureLoaded();
    String key = '${language.toLowerCase()}Questions';
    final list = _cachedData?[key] as List<dynamic>?;
    if (list != null && list.isNotEmpty) {
      return list.map((item) => MCQQuestion.fromJson(item, language.toLowerCase())).toList();
    }
    return _getFallbackMCQs(language);
  }

  /// Get Coding problems for language ('python', 'java', 'c')
  Future<List<CodingProblem>> getCodingProblems(String language) async {
    await _ensureLoaded();
    String key = '${language.toLowerCase()}CodingQuestions';
    final list = _cachedData?[key] as List<dynamic>?;
    if (list != null && list.isNotEmpty) {
      return list.map((item) => CodingProblem.fromJson(item, language.toLowerCase())).toList();
    }
    return _getFallbackCodingProblems(language);
  }

  /// Get Interview Q&As for language ('python', 'java', 'c')
  Future<List<InterviewQA>> getInterviewQAs(String language) async {
    await _ensureLoaded();
    String key = '${language.toLowerCase()}InterviewQuestions';
    final list = _cachedData?[key] as List<dynamic>?;
    if (list != null && list.isNotEmpty) {
      return list.map((item) => InterviewQA.fromJson(item, language.toLowerCase())).toList();
    }
    return _getFallbackInterviewQAs(language);
  }

  /// Get all DSA problems
  Future<List<DSAProblem>> getDsaProblems() async {
    await _ensureLoaded();
    final list = _cachedData?['dsaProblems'] as List<dynamic>?;
    if (list != null && list.isNotEmpty) {
      return list.map((item) {
        final id = item['id']?.toString() ?? '1';
        return DSAProblem.fromJson(id, item);
      }).toList();
    }

    // Secondary load from dsa_questions.json if needed
    try {
      final jsonStr = await rootBundle.loadString('assets/data/dsa_questions.json');
      final Map<String, dynamic> data = jsonDecode(jsonStr);
      List<DSAProblem> dsaList = [];
      data.forEach((k, v) {
        if (v is Map<String, dynamic>) {
          dsaList.add(DSAProblem.fromJson(k, v));
        }
      });
      if (dsaList.isNotEmpty) return dsaList;
    } catch (_) {}

    return [];
  }

  List<MCQQuestion> _getFallbackMCQs(String lang) {
    return [
      MCQQuestion(
        id: 1,
        question: 'What is the primary difference between a stack and a queue in $lang?',
        options: ['LIFO vs FIFO', 'FIFO vs LIFO', 'Dynamic vs Static', 'Contiguous vs Dispersed'],
        answer: 0,
        explanation: 'A stack operates on Last-In-First-Out (LIFO), while a queue operates on First-In-First-Out (FIFO).',
        language: lang,
      ),
      MCQQuestion(
        id: 2,
        question: 'Which time complexity represents binary search on a sorted array?',
        options: ['O(N)', 'O(log N)', 'O(N^2)', 'O(1)'],
        answer: 1,
        explanation: 'Binary search divides the search space by half each iteration, yielding O(log N).',
        language: lang,
      ),
    ];
  }

  List<CodingProblem> _getFallbackCodingProblems(String lang) {
    return [
      CodingProblem(
        id: 1,
        title: 'Reverse a String',
        difficulty: 'Easy',
        description: 'Given a string, return the reversed string.',
        examples: [
          {'input': '"hello"', 'output': '"olleh"', 'explanation': 'Characters in reverse order.'}
        ],
        testCases: [
          {'input': '"hello"', 'expectedOutput': '"olleh"'}
        ],
        starterCode: lang == 'python'
            ? 'def reverseString(s: str) -> str:\n    return s[::-1]\n'
            : lang == 'java'
                ? 'public String reverseString(String s) {\n    return new StringBuilder(s).reverse().toString();\n}\n'
                : 'void reverseString(char* s) {\n    // In-place reverse\n}\n',
        solution: 'Use two pointers or built-in reversed iterators.',
        language: lang,
      ),
    ];
  }

  List<InterviewQA> _getFallbackInterviewQAs(String lang) {
    return [
      InterviewQA(
        id: 1,
        question: 'How is memory managed in $lang?',
        answer: 'Memory is allocated dynamically on the heap and stack, with automatic garbage collection or manual reference tracking depending on the runtime.',
        category: 'Memory Management',
        language: lang,
      ),
    ];
  }
}
