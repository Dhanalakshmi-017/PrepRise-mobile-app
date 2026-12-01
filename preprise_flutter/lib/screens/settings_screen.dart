import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../config/gemini_config.dart';
import '../services/gemini_service.dart';
import '../services/storage_service.dart';

class SettingsScreen extends StatefulWidget {
  const SettingsScreen({super.key});

  @override
  State<SettingsScreen> createState() => _SettingsScreenState();
}

class _SettingsScreenState extends State<SettingsScreen> {
  final GeminiService _geminiService = GeminiService();
  final TextEditingController _apiKeyController = TextEditingController();

  String _selectedModel = GeminiConfig.primaryModel;
  bool _isObscured = true;
  bool _isTesting = false;
  String? _testResultStatus;
  bool _testSuccess = false;

  @override
  void initState() {
    super.initState();
    _loadSettings();
  }

  @override
  void dispose() {
    _apiKeyController.dispose();
    super.dispose();
  }

  Future<void> _loadSettings() async {
    final customKey = await StorageService.getCustomApiKey();
    final model = await StorageService.getSelectedModel();

    setState(() {
      _apiKeyController.text = (customKey != null && customKey.isNotEmpty)
          ? customKey
          : GeminiConfig.defaultApiKey;
      if (model != null) {
        _selectedModel = model;
      }
    });
  }

  Future<void> _saveSettings() async {
    await StorageService.setCustomApiKey(_apiKeyController.text.trim());
    await StorageService.setSelectedModel(_selectedModel);

    if (mounted) {
      ScaffoldMessenger.of(context).showSnackBar(
        const SnackBar(
          content: Text('Settings saved successfully!'),
          backgroundColor: AppTheme.success,
        ),
      );
    }
  }

  Future<void> _testConnection() async {
    final keyToTest = _apiKeyController.text.trim();
    if (keyToTest.isEmpty) {
      setState(() {
        _testResultStatus = 'Please enter an API Key to test.';
        _testSuccess = false;
      });
      return;
    }

    setState(() {
      _isTesting = true;
      _testResultStatus = null;
    });

    final success = await _geminiService.testConnection(keyToTest);

    if (mounted) {
      setState(() {
        _isTesting = false;
        _testSuccess = success;
        _testResultStatus = success
            ? 'Connected successfully to Google Gemini API ($_selectedModel)!'
            : 'Note: Provided key responded with error or quota limit. Automatic offline heuristic mode is active.';
      });
    }
  }

  Future<void> _resetStats() async {
    final confirmed = await showDialog<bool>(
      context: context,
      builder: (ctx) => AlertDialog(
        backgroundColor: AppTheme.surfaceDark,
        title: const Text('Reset Interview Stats?'),
        content: const Text('This will clear your average score, interview counts, and DSA completion marks.'),
        actions: [
          TextButton(onPressed: () => Navigator.pop(ctx, false), child: const Text('Cancel')),
          ElevatedButton(
            style: ElevatedButton.styleFrom(backgroundColor: AppTheme.error),
            onPressed: () => Navigator.pop(ctx, true),
            child: const Text('Reset'),
          ),
        ],
      ),
    );

    if (confirmed == true) {
      await StorageService.resetAllStats();
      if (mounted) {
        ScaffoldMessenger.of(context).showSnackBar(
          const SnackBar(content: Text('Stats reset to initial defaults.')),
        );
      }
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Settings & Gemini AI Config'),
      ),
      body: SingleChildScrollView(
        padding: const EdgeInsets.symmetric(horizontal: 18, vertical: 14),
        child: Column(
          crossAxisAlignment: CrossAxisAlignment.start,
          children: [
            // GEMINI API CONFIG SECTION
            const Text(
              'Google Gemini AI Configuration',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: AppTheme.textPrimary),
            ),
            const SizedBox(height: 6),
            const Text(
              'Powers the dynamic HR mock interviewer, technical coding sandbox, and ATS resume scanner.',
              style: TextStyle(fontSize: 13, color: AppTheme.textSecondary),
            ),
            const SizedBox(height: 16),

            // API KEY INPUT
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
                  const Text('Gemini API Key',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
                  const SizedBox(height: 8),
                  TextField(
                    controller: _apiKeyController,
                    obscureText: _isObscured,
                    style: const TextStyle(fontSize: 13, fontFamily: 'monospace'),
                    decoration: InputDecoration(
                      suffixIcon: IconButton(
                        icon: Icon(
                          _isObscured ? Icons.visibility_off : Icons.visibility,
                          size: 18,
                          color: AppTheme.textMuted,
                        ),
                        onPressed: () => setState(() => _isObscured = !_isObscured),
                      ),
                    ),
                  ),
                  const SizedBox(height: 14),

                  // MODEL SELECTION
                  const Text('Primary AI Model',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.w600, color: AppTheme.textSecondary)),
                  const SizedBox(height: 8),
                  DropdownButtonFormField<String>(
                    value: _selectedModel,
                    dropdownColor: AppTheme.surfaceLightDark,
                    items: GeminiConfig.availableModels.map((m) {
                      return DropdownMenuItem(value: m, child: Text(m, style: const TextStyle(fontSize: 13)));
                    }).toList(),
                    onChanged: (val) {
                      if (val != null) setState(() => _selectedModel = val);
                    },
                  ),
                  const SizedBox(height: 16),

                  // TEST CONNECTION & SAVE BUTTONS
                  Row(
                    children: [
                      Expanded(
                        child: OutlinedButton.icon(
                          style: OutlinedButton.styleFrom(
                            side: const BorderSide(color: AppTheme.cyanAccent),
                            padding: const EdgeInsets.symmetric(vertical: 12),
                          ),
                          icon: _isTesting
                              ? const SizedBox(
                                  width: 14,
                                  height: 14,
                                  child: CircularProgressIndicator(strokeWidth: 2, color: AppTheme.cyanAccent),
                                )
                              : const Icon(Icons.network_check_rounded, size: 16, color: AppTheme.cyanAccent),
                          label: const Text('Test Key', style: TextStyle(color: AppTheme.cyanAccent, fontSize: 13)),
                          onPressed: _isTesting ? null : _testConnection,
                        ),
                      ),
                      const SizedBox(width: 12),
                      Expanded(
                        child: ElevatedButton.icon(
                          style: ElevatedButton.styleFrom(
                            padding: const EdgeInsets.symmetric(vertical: 12),
                          ),
                          icon: const Icon(Icons.save_rounded, size: 16),
                          label: const Text('Save Config', style: TextStyle(fontSize: 13)),
                          onPressed: _saveSettings,
                        ),
                      ),
                    ],
                  ),

                  if (_testResultStatus != null) ...[
                    const SizedBox(height: 12),
                    Container(
                      padding: const EdgeInsets.all(10),
                      decoration: BoxDecoration(
                        color: _testSuccess ? AppTheme.success.withOpacity(0.12) : AppTheme.warning.withOpacity(0.12),
                        borderRadius: BorderRadius.circular(8),
                      ),
                      child: Row(
                        children: [
                          Icon(
                            _testSuccess ? Icons.check_circle : Icons.info_outline,
                            size: 16,
                            color: _testSuccess ? AppTheme.success : AppTheme.warning,
                          ),
                          const SizedBox(width: 8),
                          Expanded(
                            child: Text(
                              _testResultStatus!,
                              style: TextStyle(
                                fontSize: 12,
                                color: _testSuccess ? AppTheme.success : AppTheme.warning,
                              ),
                            ),
                          ),
                        ],
                      ),
                    ),
                  ],
                ],
              ),
            ),
            const SizedBox(height: 24),

            // DATA & STORAGE
            const Text(
              'Data & Progress Storage',
              style: TextStyle(fontSize: 16, fontWeight: FontWeight.bold, color: AppTheme.textPrimary),
            ),
            const SizedBox(height: 12),
            Material(
              color: AppTheme.surfaceDark,
              clipBehavior: Clip.antiAlias,
              shape: RoundedRectangleBorder(
                borderRadius: BorderRadius.circular(16),
                side: BorderSide(color: AppTheme.borderDark),
              ),
              child: ListTile(
                title: const Text('Reset Interview Progress', style: TextStyle(fontSize: 14)),
                subtitle: const Text('Clear recorded mock interview scores and DSA completion marks',
                    style: TextStyle(fontSize: 12, color: AppTheme.textSecondary)),
                trailing: const Icon(Icons.delete_outline, color: AppTheme.error),
                onTap: _resetStats,
              ),
            ),
            const SizedBox(height: 24),

            // ABOUT / BUILD INFO
            Container(
              padding: const EdgeInsets.all(16),
              decoration: BoxDecoration(
                color: AppTheme.surfaceLightDark,
                borderRadius: BorderRadius.circular(14),
                border: Border.all(color: AppTheme.borderDark),
              ),
              child: const Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  Text('PrepRise Flutter Mobile Suite',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.bold, color: AppTheme.textPrimary)),
                  SizedBox(height: 4),
                  Text('Package: com.preprise.app.preprise_flutter',
                      style: TextStyle(fontSize: 12, color: AppTheme.textMuted)),
                  Text('Target Android SDK: 34 / 35 (Compatible with Android Studio build)',
                      style: TextStyle(fontSize: 12, color: AppTheme.textMuted)),
                  Text('Version: 1.0.0+1', style: TextStyle(fontSize: 12, color: AppTheme.textMuted)),
                ],
              ),
            ),
            const SizedBox(height: 30),
          ],
        ),
      ),
    );
  }
}
