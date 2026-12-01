class DSATestCase {
  final int caseNum;
  final String rawInput;
  final String expectedOutput;
  final String? explanation;

  DSATestCase({
    required this.caseNum,
    required this.rawInput,
    required this.expectedOutput,
    this.explanation,
  });

  factory DSATestCase.fromJson(Map<String, dynamic> json) {
    return DSATestCase(
      caseNum: (json['caseNum'] as num?)?.toInt() ?? 1,
      rawInput: json['rawInput'] ?? json['input'] ?? '',
      expectedOutput: json['expectedOutput'] ?? json['output'] ?? '',
      explanation: json['explanation'],
    );
  }
}

class DSAProblem {
  final String id;
  final String title;
  final String difficulty;
  final String topic;
  final String description;
  final List<Map<String, String>> examples;
  final List<String> constraints;
  final List<DSATestCase> testCases;
  final Map<String, String> starterCode;

  DSAProblem({
    required this.id,
    required this.title,
    required this.difficulty,
    required this.topic,
    required this.description,
    required this.examples,
    required this.constraints,
    required this.testCases,
    required this.starterCode,
  });

  factory DSAProblem.fromJson(String id, Map<String, dynamic> json) {
    List<Map<String, String>> exList = [];
    if (json['examples'] is List) {
      for (var item in json['examples']) {
        if (item is Map) {
          exList.add({
            'input': item['input']?.toString() ?? '',
            'output': item['output']?.toString() ?? '',
            'explanation': item['explanation']?.toString() ?? '',
          });
        }
      }
    }

    List<DSATestCase> tcList = [];
    if (json['testCases'] is List) {
      for (var item in json['testCases']) {
        if (item is Map<String, dynamic>) {
          tcList.add(DSATestCase.fromJson(item));
        }
      }
    }

    Map<String, String> starters = {};
    if (json['starterCode'] is Map) {
      (json['starterCode'] as Map).forEach((k, v) {
        starters[k.toString()] = v.toString();
      });
    }

    return DSAProblem(
      id: id,
      title: json['title'] ?? 'DSA Problem #$id',
      difficulty: json['difficulty'] ?? 'Medium',
      topic: json['topic'] ?? 'Algorithms',
      description: (json['description'] ?? '').replaceAll('<br>', '\n').replaceAll(RegExp(r'<[^>]*>'), ''),
      examples: exList,
      constraints: (json['constraints'] as List<dynamic>?)?.map((e) => e.toString()).toList() ?? [],
      testCases: tcList,
      starterCode: starters,
    );
  }
}
