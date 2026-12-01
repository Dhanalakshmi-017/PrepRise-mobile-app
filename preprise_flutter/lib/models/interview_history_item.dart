class InterviewHistoryItem {
  final String type; // Technical Interview, HR Behavioral
  final List<String> track;
  final String dateStr;
  final int questionsCount;
  final String difficulty;
  final int overallScore;
  final String grade;
  final String verdict;
  final List<String> strengths;
  final List<String> improvements;
  final Map<String, int> domainBreakdown;
  final List<Map<String, dynamic>> topicPerformance;
  final double timestamp;

  InterviewHistoryItem({
    required this.type,
    required this.track,
    required this.dateStr,
    required this.questionsCount,
    required this.difficulty,
    required this.overallScore,
    required this.grade,
    required this.verdict,
    required this.strengths,
    required this.improvements,
    required this.domainBreakdown,
    required this.topicPerformance,
    required this.timestamp,
  });

  factory InterviewHistoryItem.fromJson(Map<String, dynamic> json) {
    final report = json['report'] is Map ? Map<String, dynamic>.from(json['report']) : <String, dynamic>{};

    Map<String, int> domains = {};
    if (report['domain_breakdown'] is Map) {
      (report['domain_breakdown'] as Map).forEach((k, v) {
        if (v is num) domains[k.toString()] = v.toInt();
      });
    }

    List<Map<String, dynamic>> topics = [];
    if (report['topic_performance'] is List) {
      for (var t in report['topic_performance']) {
        if (t is Map) topics.add(Map<String, dynamic>.from(t));
      }
    }

    int score = (json['overall_score'] as num?)?.toInt() ?? 75;

    return InterviewHistoryItem(
      type: json['type']?.toString() ?? 'Technical Interview',
      track: (json['track'] as List<dynamic>?)?.map((e) => e.toString()).toList() ?? ['General'],
      dateStr: json['date_str']?.toString() ?? '24 Sep 2026',
      questionsCount: (json['questions_count'] as num?)?.toInt() ?? 5,
      difficulty: json['difficulty']?.toString() ?? 'Medium',
      overallScore: score,
      grade: report['grade']?.toString() ?? (score >= 80 ? 'GRADE A' : score >= 60 ? 'GRADE B' : 'GRADE C'),
      verdict: report['verdict']?.toString() ??
          (score >= 80 ? 'Job Ready • Strong Foundation' : 'Foundational Knowledge • Practice Recommended'),
      strengths: (report['strengths'] as List<dynamic>?)?.map((e) => e.toString()).toList() ??
          ['Clear conceptual understanding', 'Relevant technical examples'],
      improvements: (report['improvements'] as List<dynamic>?)?.map((e) => e.toString()).toList() ??
          ['Deepen architectural and Big-O complexity explanations'],
      domainBreakdown: domains.isNotEmpty
          ? domains
          : {
              'technical_knowledge': score,
              'problem_solving': (score - 5).clamp(20, 100),
              'communication': (score + 5).clamp(20, 100),
              'coding_ability': score,
            },
      topicPerformance: topics,
      timestamp: (json['timestamp'] as num?)?.toDouble() ?? DateTime.now().millisecondsSinceEpoch / 1000.0,
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'type': type,
      'track': track,
      'date_str': dateStr,
      'questions_count': questionsCount,
      'difficulty': difficulty,
      'overall_score': overallScore,
      'report': {
        'grade': grade,
        'verdict': verdict,
        'strengths': strengths,
        'improvements': improvements,
        'domain_breakdown': domainBreakdown,
        'topic_performance': topicPerformance,
      },
      'timestamp': timestamp,
    };
  }
}
