class EvaluationResult {
  final int overallScore; // 0 - 100
  final String rating; // Exceptional, Strong, Adequate, Needs Improvement
  final List<String> keyStrengths;
  final List<String> areasForImprovement;
  final String detailedFeedback;
  final String modelAnswer;
  final int confidenceScore;
  final int technicalAccuracyScore;

  EvaluationResult({
    required this.overallScore,
    required this.rating,
    required this.keyStrengths,
    required this.areasForImprovement,
    required this.detailedFeedback,
    required this.modelAnswer,
    this.confidenceScore = 80,
    this.technicalAccuracyScore = 80,
  });

  factory EvaluationResult.fromJson(Map<String, dynamic> json) {
    int score = 75;
    if (json['score'] != null) {
      score = (json['score'] as num).toInt();
    } else if (json['overallScore'] != null) {
      score = (json['overallScore'] as num).toInt();
    }

    return EvaluationResult(
      overallScore: score.clamp(0, 100),
      rating: json['rating'] ?? _deriveRating(score),
      keyStrengths: (json['strengths'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          (json['keyStrengths'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          ['Clear communication', 'Relevant project example cited'],
      areasForImprovement: (json['improvements'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          (json['areasForImprovement'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          ['Incorporate the STAR methodology (Situation, Task, Action, Result)'],
      detailedFeedback: json['feedback'] ??
          json['detailedFeedback'] ??
          'Good overall answer. Provide more quantified metrics to support your achievements.',
      modelAnswer: json['modelAnswer'] ??
          json['idealAnswer'] ??
          'A strong candidate answer highlights structured problem-solving, teamwork, and quantifiable outcomes.',
      confidenceScore: (json['confidenceScore'] as num?)?.toInt() ?? 80,
      technicalAccuracyScore: (json['technicalAccuracyScore'] as num?)?.toInt() ?? score,
    );
  }

  static String _deriveRating(int score) {
    if (score >= 88) return 'Exceptional';
    if (score >= 75) return 'Strong Candidate';
    if (score >= 60) return 'Adequate / Promising';
    return 'Needs Improvement';
  }

  Map<String, dynamic> toJson() {
    return {
      'overallScore': overallScore,
      'rating': rating,
      'keyStrengths': keyStrengths,
      'areasForImprovement': areasForImprovement,
      'detailedFeedback': detailedFeedback,
      'modelAnswer': modelAnswer,
      'confidenceScore': confidenceScore,
      'technicalAccuracyScore': technicalAccuracyScore,
    };
  }
}
