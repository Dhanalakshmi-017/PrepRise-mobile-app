class UserProfile {
  final String email;
  final String name;
  final String college;
  final String degree;
  final String gradYear;
  final String targetRole;

  UserProfile({
    required this.email,
    required this.name,
    this.college = 'NIT Trichy',
    this.degree = 'B.Tech CSE',
    this.gradYear = '2026',
    this.targetRole = 'Software Development Engineer',
  });

  factory UserProfile.fromJson(Map<String, dynamic> json) {
    return UserProfile(
      email: json['email']?.toString() ?? 'student@preprise.edu',
      name: json['name']?.toString() ?? 'Rahul Chandran',
      college: json['college']?.toString() ?? 'NIT Trichy',
      degree: json['degree']?.toString() ?? 'B.Tech CSE',
      gradYear: json['grad_year']?.toString() ?? '2026',
      targetRole: json['target_role']?.toString() ?? 'Software Development Engineer',
    );
  }

  Map<String, dynamic> toJson() {
    return {
      'email': email,
      'name': name,
      'college': college,
      'degree': degree,
      'grad_year': gradYear,
      'target_role': targetRole,
    };
  }
}
