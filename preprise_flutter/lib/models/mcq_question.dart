class MCQQuestion {
  final int id;
  final String question;
  final List<String> options;
  final int answer;
  final String explanation;
  final String language;

  MCQQuestion({
    required this.id,
    required this.question,
    required this.options,
    required this.answer,
    required this.explanation,
    required this.language,
  });

  factory MCQQuestion.fromJson(Map<String, dynamic> json, String language) {
    return MCQQuestion(
      id: (json['id'] as num?)?.toInt() ?? 1,
      question: json['question']?.toString() ?? '',
      options: (json['options'] as List<dynamic>?)?.map((e) => e.toString()).toList() ?? [],
      answer: (json['answer'] as num?)?.toInt() ?? 0,
      explanation: json['explanation']?.toString() ?? 'Correct answer based on standard language specifications.',
      language: language,
    );
  }
}
