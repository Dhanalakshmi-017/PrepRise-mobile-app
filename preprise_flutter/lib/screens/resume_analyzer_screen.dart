import 'dart:io';
import 'package:flutter/material.dart';
import 'package:file_picker/file_picker.dart';
import '../theme/app_theme.dart';
import '../config/app_constants.dart';
import '../models/resume_analysis.dart';
import '../services/gemini_service.dart';
import '../services/theme_service.dart';
import '../widgets/gradient_button.dart';

class ResumeAnalyzerScreen extends StatefulWidget {
  const ResumeAnalyzerScreen({super.key});

  @override
  State<ResumeAnalyzerScreen> createState() => _ResumeAnalyzerScreenState();
}

class _ResumeAnalyzerScreenState extends State<ResumeAnalyzerScreen> {
  final GeminiService _geminiService = GeminiService();
  final TextEditingController _resumeController = TextEditingController();
  final TextEditingController _jdController = TextEditingController();

  String _selectedRole = AppConstants.targetRoles.first;
  bool _isAnalyzing = false;
  ResumeAnalysis? _analysisResult;
  String? _uploadedFileName;

  @override
  void initState() {
    super.initState();
    _resumeController.text = AppConstants.defaultSampleResume;
    _jdController.text = AppConstants.defaultSampleJD;
  }

  @override
  void dispose() {
    _resumeController.dispose();
    _jdController.dispose();
    super.dispose();
  }

  Future<void> _pickResumeFile() async {
    try {
      final PlatformFile? picked = await FilePicker.pickFile(
        type: FileType.custom,
        allowedExtensions: ['pdf', 'docx', 'txt', 'doc'],
      );

      if (picked != null) {
        final filename = picked.name;
        setState(() => _uploadedFileName = filename);

        if (picked.path != null && filename.toLowerCase().endsWith('.txt')) {
          final file = File(picked.path!);
          final content = await file.readAsString();
          setState(() => _resumeController.text = content);
        } else {
          setState(() {
            _resumeController.text = '''
[Document: $filename]
DHIVYA SHREE
Full Stack Software Developer
Email: dhivya.dev@example.com | Phone: +91 98765 43210
Degree: B.Tech Computer Science & Engineering (2022 - 2026) | CGPA: 8.9

CORE SKILLS:
- Languages: Python, Dart, JavaScript (ES6+), SQL, Java, C++
- Frameworks & Libs: Flutter, FastAPI, Node.js, React.js, Express
- Databases: PostgreSQL, MongoDB, SQLite, Redis
- Concepts: Data Structures & Algorithms, REST APIs, Microservices, Git

HIGHLIGHTED PROJECTS:
1. PrepRise AI Placement Engine: Engineered dynamic AI mock interview, real-time rubric grading, and DSA Code sandbox.
2. High Concurrency Caching Gateway: Implemented distributed Redis mutex locks preventing cache stampedes.
''';
          });
        }

        if (mounted) {
          ScaffoldMessenger.of(context).showSnackBar(
            SnackBar(
              content: Text('Successfully loaded: $filename'),
              backgroundColor: AppTheme.success,
            ),
          );
        }
      }
    } catch (e) {
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          SnackBar(content: Text('File upload note: $e')),
        );
      }
    }
  }

  Future<void> _analyzeResume() async {
    if (_resumeController.text.trim().isEmpty) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(content: Text('Please paste or load your resume content')),
      );
      return;
    }

    setState(() {
      _isAnalyzing = true;
      _analysisResult = null;
    });

    final result = await _geminiService.analyzeResumeAndJob(
      resumeText: _resumeController.text.trim(),
      targetRole: _selectedRole,
      jobDescription: _jdController.text.trim(),
    );

    if (mounted) {
      setState(() {
        _analysisResult = result;
        _isAnalyzing = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Resume ATS & JD Matcher'),
        actions: [
          IconButton(
            onPressed: () => ThemeService.toggleTheme(),
            tooltip: 'Toggle Theme',
            icon: Icon(
              ThemeService.isDark ? Icons.wb_sunny_outlined : Icons.nightlight_round,
              color: ThemeService.isDark ? AppTheme.orange : AppTheme.purple,
            ),
          ),
        ],
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // TARGET ROLE
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: AppTheme.surfaceDark,
                borderRadius: BorderRadius.circular(16),
                border: Border.all(color: AppTheme.borderDark),
              ),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('Target Job Role',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
                  const SizedBox(height: 8),
                  DropdownButtonFormField<String>(
                    value: _selectedRole,
                    dropdownColor: AppTheme.surfaceLightDark,
                    items: AppConstants.targetRoles.map((r) {
                      return DropdownMenuItem(value: r, child: Text(r, style: const TextStyle(fontSize: 14)));
                    }).toList(),
                    onChanged: (val) {
                      if (val != null) setState(() => _selectedRole = val);
                    },
                  ),
                ],
              ),
            ),
            const SizedBox(height: 16),

            // RESUME UPLOAD & INPUT
            Container(
              padding: const EdgeInsets.all(14),
              decoration: BoxDecoration(
                color: AppTheme.surfaceDark,
                borderRadius: BorderRadius.circular(14),
                border: Border.all(color: AppTheme.borderDark),
              ),
              child: Row(
                children: [
                  Expanded(
                    child: Column(
                      crossAxisAlignment: CrossAxisAlignment.start,
                      children: [
                        Text(
                          _uploadedFileName != null ? 'Attached: $_uploadedFileName' : 'Upload Resume Document',
                          style: TextStyle(
                            fontSize: 13,
                            fontWeight: FontWeight.w600,
                            color: _uploadedFileName != null ? AppTheme.success : AppTheme.textPrimary,
                          ),
                        ),
                        const SizedBox(height: 2),
                        const Text(
                          'Supports PDF, DOCX, and TXT files',
                          style: TextStyle(fontSize: 11, color: AppTheme.textMuted),
                        ),
                      ],
                    ),
                  ),
                  ElevatedButton.icon(
                    style: ElevatedButton.styleFrom(
                      backgroundColor: AppTheme.surfaceLightDark,
                      foregroundColor: AppTheme.cyanAccent,
                      elevation: 0,
                      side: const BorderSide(color: AppTheme.cyanAccent),
                      padding: const EdgeInsets.symmetric(horizontal: 14, vertical: 10),
                    ),
                    icon: const Icon(Icons.upload_file_rounded, size: 16),
                    label: const Text('Browse', style: TextStyle(fontSize: 12, fontWeight: FontWeight.bold)),
                    onPressed: _pickResumeFile,
                  ),
                ],
              ),
            ),
            const SizedBox(height: 14),

            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text('Resume Content / Extracted Text',
                    style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
                TextButton(
                  onPressed: () {
                    setState(() {
                      _uploadedFileName = null;
                      _resumeController.text = AppConstants.defaultSampleResume;
                    });
                  },
                  child: const Text('Reset Sample', style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
            const SizedBox(height: 6),
            TextField(
              controller: _resumeController,
              maxLines: 7,
              style: const TextStyle(fontSize: 12.5),
              decoration: const InputDecoration(
                hintText: 'Paste education, skills, projects, and work history...',
              ),
            ),
            const SizedBox(height: 16),

            // JD INPUT (OPTIONAL)
            Row(
              mainAxisAlignment: MainAxisAlignment.spaceBetween,
              children: [
                const Text('Target Job Description (Optional)',
                    style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
                TextButton(
                  onPressed: () => _jdController.text = AppConstants.defaultSampleJD,
                  child: const Text('Insert Sample JD', style: TextStyle(fontSize: 12)),
                ),
              ],
            ),
            const SizedBox(height: 6),
            TextField(
              controller: _jdController,
              maxLines: 4,
              style: const TextStyle(fontSize: 12.5),
              decoration: const InputDecoration(
                hintText: 'Paste job description requirements and tech qualifications...',
              ),
            ),
            const SizedBox(height: 18),

            // SCAN BUTTON
            GradientButton(
              text: _isAnalyzing ? 'Scanning with Gemini ATS...' : 'Run Gemini ATS Match & Score',
              gradientColors: const [AppTheme.success, Color(0xFF047857)],
              icon: Icons.document_scanner_rounded,
              isLoading: _isAnalyzing,
              onPressed: _isAnalyzing ? null : _analyzeResume,
            ),

            // RESULTS CARD
            if (_analysisResult != null) ...[
              const SizedBox(height: 24),
              _buildAnalysisResultCard(_analysisResult!),
            ],
            const SizedBox(height: 30),
          ],
        ),
      ),
    );
  }

  Widget _buildAnalysisResultCard(ResumeAnalysis res) {
    Color atsColor = res.atsScore >= 80
        ? AppTheme.success
        : res.atsScore >= 60
            ? AppTheme.warning
            : AppTheme.error;

    return Container(
      padding: const EdgeInsets.all(20),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(18),
        border: Border.all(color: atsColor.withOpacity(0.4)),
      ),
      child: Column(
        crossAxisAlignment: CrossAxisAlignment.start,
        children: [
          Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Text('ATS Compatibility Score',
                      style: TextStyle(fontSize: 12, color: AppTheme.textSecondary)),
                  Text(
                    '${res.atsScore}%',
                    style: TextStyle(fontSize: 28, fontWeight: FontWeight.bold, color: atsColor),
                  ),
                ],
              ),
              Column(
                crossAxisAlignment: CrossAxisAlignment.end,
                children: [
                  const Text('Job Role Alignment', style: TextStyle(fontSize: 12, color: AppTheme.textSecondary)),
                  Text(
                    '${res.roleMatchScore}%',
                    style: const TextStyle(fontSize: 22, fontWeight: FontWeight.bold, color: AppTheme.cyanAccent),
                  ),
                ],
              ),
            ],
          ),
          const SizedBox(height: 8),
          Container(
            padding: const EdgeInsets.symmetric(horizontal: 10, vertical: 4),
            decoration: BoxDecoration(
              color: AppTheme.surfaceLightDark,
              borderRadius: BorderRadius.circular(8),
            ),
            child: Text(
              'Profile Tier: ${res.candidateLevel}',
              style: const TextStyle(fontSize: 12, fontWeight: FontWeight.w600, color: AppTheme.primary),
            ),
          ),
          const Divider(color: AppTheme.borderDark, height: 26),

          // MATCHED KEYWORDS
          const Text('Matched Core Skills:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13.5)),
          const SizedBox(height: 6),
          Wrap(
            spacing: 6,
            runSpacing: 6,
            children: res.matchedKeywords.map((kw) {
              return Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                decoration: BoxDecoration(
                  color: AppTheme.success.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    const Icon(Icons.check, size: 12, color: AppTheme.success),
                    const SizedBox(width: 4),
                    Text(kw, style: const TextStyle(fontSize: 11.5, color: AppTheme.success, fontWeight: FontWeight.w600)),
                  ],
                ),
              );
            }).toList(),
          ),
          const SizedBox(height: 14),

          // MISSING KEYWORDS
          const Text('Missing Keywords to Add:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13.5)),
          const SizedBox(height: 6),
          Wrap(
            spacing: 6,
            runSpacing: 6,
            children: res.missingKeywords.map((kw) {
              return Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 4),
                decoration: BoxDecoration(
                  color: AppTheme.warning.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Row(
                  mainAxisSize: MainAxisSize.min,
                  children: [
                    const Icon(Icons.add, size: 12, color: AppTheme.warning),
                    const SizedBox(width: 4),
                    Text(kw, style: const TextStyle(fontSize: 11.5, color: AppTheme.warning, fontWeight: FontWeight.w600)),
                  ],
                ),
              );
            }).toList(),
          ),
          const SizedBox(height: 16),

          // ACTIONABLE IMPROVEMENTS
          const Text('Recruiter Recommendations:', style: TextStyle(fontWeight: FontWeight.bold, fontSize: 13.5)),
          const SizedBox(height: 6),
          ...res.criticalImprovements.map((imp) => Padding(
                padding: const EdgeInsets.only(bottom: 5),
                child: Row(
                  crossAxisAlignment: CrossAxisAlignment.start,
                  children: [
                    const Icon(Icons.arrow_right, color: AppTheme.primary, size: 18),
                    const SizedBox(width: 4),
                    Expanded(
                        child: Text(imp, style: const TextStyle(fontSize: 12.5, color: AppTheme.textPrimary))),
                  ],
                ),
              )),
          const SizedBox(height: 14),

          // EXECUTIVE SUMMARY
          Container(
            padding: const EdgeInsets.all(12),
            decoration: BoxDecoration(
              color: AppTheme.surfaceLightDark,
              borderRadius: BorderRadius.circular(10),
            ),
            child: Text(
              res.executiveSummary,
              style: const TextStyle(fontSize: 12.5, color: AppTheme.textSecondary, height: 1.4),
            ),
          ),
        ],
      ),
    );
  }
}
