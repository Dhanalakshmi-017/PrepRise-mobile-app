class ResumeAnalysis {
  final int atsScore; // 0 - 100
  final int roleMatchScore; // 0 - 100
  final String candidateLevel; // Entry, Intermediate, Senior
  final List<String> matchedKeywords;
  final List<String> missingKeywords;
  final List<String> keyStrengths;
  final List<String> criticalImprovements;
  final String executiveSummary;

  ResumeAnalysis({
    required this.atsScore,
    required this.roleMatchScore,
    required this.candidateLevel,
    required this.matchedKeywords,
    required this.missingKeywords,
    required this.keyStrengths,
    required this.criticalImprovements,
    required this.executiveSummary,
  });

  factory ResumeAnalysis.fromJson(Map<String, dynamic> json) {
    int ats = 75;
    if (json['atsScore'] != null) {
      ats = (json['atsScore'] as num).toInt();
    } else if (json['score'] != null) {
      ats = (json['score'] as num).toInt();
    }

    int match = 70;
    if (json['roleMatchScore'] != null) {
      match = (json['roleMatchScore'] as num).toInt();
    } else if (json['matchScore'] != null) {
      match = (json['matchScore'] as num).toInt();
    }

    return ResumeAnalysis(
      atsScore: ats.clamp(0, 100),
      roleMatchScore: match.clamp(0, 100),
      candidateLevel: json['candidateLevel'] ?? 'Intermediate Developer',
      matchedKeywords: (json['matchedKeywords'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          ['Python', 'REST APIs', 'Git', 'Agile', 'SQL'],
      missingKeywords: (json['missingKeywords'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          ['CI/CD Pipelines', 'Docker Containerization', 'Kubernetes'],
      keyStrengths: (json['keyStrengths'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          ['Solid technical project portfolio', 'Clear educational background'],
      criticalImprovements: (json['criticalImprovements'] as List<dynamic>?)
              ?.map((e) => e.toString())
              .toList() ??
          ['Quantify accomplishments with business outcomes and metrics', 'Add cloud deployment experience'],
      executiveSummary: json['executiveSummary'] ??
          json['summary'] ??
          'Strong foundational resume with proven software projects. Bolster your ATS keyword density by highlighting automated testing and cloud tools.',
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'atsScore': atsScore,
      'roleMatchScore': roleMatchScore,
      'candidateLevel': candidateLevel,
      'matchedKeywords': matchedKeywords,
      'missingKeywords': missingKeywords,
      'keyStrengths': keyStrengths,
      'criticalImprovements': criticalImprovements,
      'executiveSummary': executiveSummary,
    };
  }
}
