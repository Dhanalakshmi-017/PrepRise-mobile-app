import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../models/user_profile.dart';
import '../services/auth_service.dart';
import '../widgets/gradient_button.dart';

class AuthScreen extends StatefulWidget {
  const AuthScreen({super.key});

  @override
  State<AuthScreen> createState() => _AuthScreenState();
}

class _AuthScreenState extends State<AuthScreen> {
  final TextEditingController _nameController = TextEditingController();
  final TextEditingController _emailController = TextEditingController();
  final TextEditingController _collegeController = TextEditingController();
  final TextEditingController _degreeController = TextEditingController();
  final TextEditingController _roleController = TextEditingController();

  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadProfile();
  }

  @override
  void dispose() {
    _nameController.dispose();
    _emailController.dispose();
    _collegeController.dispose();
    _degreeController.dispose();
    _roleController.dispose();
    super.dispose();
  }

  Future<void> _loadProfile() async {
    final user = await AuthService.getCurrentUser();
    setState(() {
      _nameController.text = user.name;
      _emailController.text = user.email;
      _collegeController.text = user.college;
      _degreeController.text = user.degree;
      _roleController.text = user.targetRole;
      _isLoading = false;
    });
  }

  Future<void> _saveProfile() async {
    final updated = UserProfile(
      name: _nameController.text.trim(),
      email: _emailController.text.trim(),
      college: _collegeController.text.trim(),
      degree: _degreeController.text.trim(),
      targetRole: _roleController.text.trim(),
    );
    await AuthService.saveCurrentUser(updated);

    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Profile updated successfully!'),
          backgroundColor: AppTheme.success,
        ),
      );
      Navigator.pop(context, true);
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Candidate Profile & Auth'),
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : SingleChildScrollView(
              padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Center(
                    child: Column(
                      children: [
                        Container(
                          width: 72,
                          height: 72,
                          decoration: BoxDecoration(
                            gradient: const LinearGradient(
                              colors: [AppTheme.primary, AppTheme.accent],
                            ),
                            shape: BoxShape.circle,
                          ),
                          child: const Icon(Icons.person_rounded, size: 36, color: Colors.white),
                        ),
                        const SizedBox(height: 10),
                        Text(
                          _nameController.text.isNotEmpty ? _nameController.text : 'Student Candidate',
                          style: const TextStyle(fontSize: 18, fontWeight: FontWeight.bold),
                        ),
                        Text(
                          _roleController.text.isNotEmpty ? _roleController.text : 'Placement Aspirant',
                          style: const TextStyle(fontSize: 13, color: AppTheme.cyanAccent),
                        ),
                      ],
                    ),
                  ),
                  const SizedBox(height: 24),

                  _buildTextField('Full Name', _nameController, Icons.badge_outlined),
                  const SizedBox(height: 14),
                  _buildTextField('Email Address', _emailController, Icons.email_outlined),
                  const SizedBox(height: 14),
                  _buildTextField('College / University', _collegeController, Icons.school_outlined),
                  const SizedBox(height: 14),
                  _buildTextField('Degree & Branch', _degreeController, Icons.workspace_premium_outlined),
                  const SizedBox(height: 14),
                  _buildTextField('Target Dream Role', _roleController, Icons.work_outline_rounded),
                  const SizedBox(height: 24),

                  GradientButton(
                    text: 'Save Candidate Profile',
                    icon: Icons.save_rounded,
                    onPressed: _saveProfile,
                  ),
                  const SizedBox(height: 30),
                ],
              ),
            ),
    );
  }

  Widget _buildTextField(String label, TextEditingController controller, IconData icon) {
    return Container(
      padding: const EdgeInsets.all(14),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(14),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            children: [
              Icon(icon, size: 16, color: AppTheme.primary),
              const SizedBox(width: 8),
              Text(label, style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
            ],
          ),
          const SizedBox(height: 6),
          TextField(
            controller: controller,
            style: const TextStyle(fontSize: 14, fontWeight: FontWeight.w500),
            decoration: const InputDecoration(border: InputBorder.none, filled: false, contentPadding: EdgeInsets.zero),
          ),
        ],
      ),
    );
  }
}
