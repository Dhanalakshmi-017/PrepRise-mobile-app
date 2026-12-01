class InterviewQuestion {
  final String id;
  final String questionText;
  final String category;
  final String difficulty;
  final String? contextTip;
  final List<String> expectedKeywords;

  InterviewQuestion({
    required this.id,
    required this.questionText,
    required this.category,
    required this.difficulty,
    this.contextTip,
    this.expectedKeywords = const [],
  });

  factory InterviewQuestion.fromJson(Map<String, dynamic> json) {
    return InterviewQuestion(
      id: json['id']?.toString() ?? DateTime.now().millisecondsSinceEpoch.toString(),
      questionText: json['question'] ?? json['questionText'] ?? '',
      category: json['category'] ?? 'General',
      difficulty: json['difficulty'] ?? 'Medium',
      contextTip: json['contextTip'] ?? json['tip'],
      expectedKeywords: (json['expectedKeywords'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          [],
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'id': id,
      'questionText': questionText,
      'category': category,
      'difficulty': difficulty,
      'contextTip': contextTip,
      'expectedKeywords': expectedKeywords,
    };
  }
}
