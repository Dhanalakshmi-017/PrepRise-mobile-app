class InterviewQA {
  final int id;
  final String question;
  final String answer;
  final String category;
  final String language;

  InterviewQA({
    required this.id,
    required this.question,
    required this.answer,
    required this.category,
    required this.language,
  });

  factory InterviewQA.fromJson(Map<String, dynamic> json, String language) {
    return InterviewQA(
      id: (json['id'] as num?)?.toInt() ?? 1,
      question: json['question']?.toString() ?? '',
      answer: json['answer']?.toString() ?? '',
      category: json['category']?.toString() ?? 'Core Concepts',
      language: language,
    );
  }
}
