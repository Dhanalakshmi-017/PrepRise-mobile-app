class CodingProblem {
  final int id;
  final String title;
  final String difficulty;
  final String description;
  final List<Map<String, String>> examples;
  final List<Map<String, dynamic>> testCases;
  final String starterCode;
  final String solution;
  final String language;

  CodingProblem({
    required this.id,
    required this.title,
    required this.difficulty,
    required this.description,
    required this.examples,
    required this.testCases,
    required this.starterCode,
    required this.solution,
    required this.language,
  });

  factory CodingProblem.fromJson(Map<String, dynamic> json, String language) {
    List<Map<String, String>> exList = [];
    if (json['examples'] is List) {
      for (var ex in json['examples']) {
        if (ex is Map) {
          exList.add({
            'input': ex['input']?.toString() ?? '',
            'output': ex['output']?.toString() ?? '',
            'explanation': ex['explanation']?.toString() ?? '',
          });
        }
      }
    }

    List<Map<String, dynamic>> tcList = [];
    if (json['testCases'] is List) {
      for (var tc in json['testCases']) {
        if (tc is Map) {
          tcList.add(Map<String, dynamic>.from(tc));
        }
      }
    }

    return CodingProblem(
      id: (json['id'] as num?)?.toInt() ?? 1,
      title: json['title']?.toString() ?? 'Coding Problem',
      difficulty: json['difficulty']?.toString() ?? 'Medium',
      description: json['description']?.toString() ?? '',
      examples: exList,
      testCases: tcList,
      starterCode: json['starterCode']?.toString() ?? '// Write solution here\n',
      solution: json['solution']?.toString() ?? '',
      language: language,
    );
  }
}
