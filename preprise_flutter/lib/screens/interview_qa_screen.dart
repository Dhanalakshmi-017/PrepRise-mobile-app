import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../models/interview_qa.dart';
import '../services/question_data_service.dart';
import '../services/theme_service.dart';

class InterviewQAScreen extends StatefulWidget {
  final String initialLanguage;
  const InterviewQAScreen({super.key, this.initialLanguage = 'python'});

  @override
  State<InterviewQAScreen> createState() => _InterviewQAScreenState();
}

class _InterviewQAScreenState extends State<InterviewQAScreen> {
  final QuestionDataService _dataService = QuestionDataService();

  late String _currentLanguage;
  List<InterviewQA> _qaList = [];
  bool _isLoading = true;
  String _searchQuery = '';

  @override
  void initState() {
    super.initState();
    _currentLanguage = widget.initialLanguage;
    _loadQAs();
  }

  Future<void> _loadQAs() async {
    setState(() => _isLoading = true);
    final list = await _dataService.getInterviewQAs(_currentLanguage);
    if (mounted) {
      setState(() {
        _qaList = list;
        _isLoading = false;
      });
    }
  }

  List<InterviewQA> get _filteredList {
    if (_searchQuery.trim().isEmpty) return _qaList;
    final q = _searchQuery.toLowerCase();
    return _qaList
        .where((item) => item.question.toLowerCase().contains(q) || item.answer.toLowerCase().contains(q))
        .toList();
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: Text('${_currentLanguage.toUpperCase()} Technical Q&A Bank'),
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
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : Column(
              children: [
                // LANGUAGE SELECTOR
                _buildLanguageTabBar(),

                // SEARCH BAR
                Padding(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                  child: TextField(
                    decoration: InputDecoration(
                      hintText: 'Search concepts, keywords, questions...',
                      prefixIcon: const Icon(Icons.search, size: 18),
                      suffixIcon: _searchQuery.isNotEmpty
                          ? IconButton(
                              icon: const Icon(Icons.clear, size: 16),
                              onPressed: () => setState(() => _searchQuery = ''),
                            )
                          : null,
                      contentPadding: const EdgeInsets.symmetric(vertical: 10),
                    ),
                    onChanged: (val) => setState(() => _searchQuery = val),
                  ),
                ),

                // Q&A LIST
                Expanded(
                  child: _filteredList.isEmpty
                      ? const Center(
                          child: Text('No questions found matching search.',
                              style: TextStyle(color: AppTheme.textSecondary)),
                        )
                      : ListView.builder(
                          padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
                          itemCount: _filteredList.length,
                          itemBuilder: (ctx, idx) {
                            final item = _filteredList[idx];
                            return Container(
                              margin: const EdgeInsets.only(bottom: 12),
                              decoration: BoxDecoration(
                                color: AppTheme.surfaceDark,
                                borderRadius: BorderRadius.circular(14),
                                border: Border.all(color: AppTheme.borderDark),
                              ),
                              child: Theme(
                                data: Theme.of(context).copyWith(dividerColor: Colors.transparent),
                                child: ExpansionTile(
                                  title: Text(
                                    '#${idx + 1} ${item.question}',
                                    style: const TextStyle(
                                      fontSize: 14.5,
                                      fontWeight: FontWeight.w600,
                                      color: AppTheme.textPrimary,
                                    ),
                                  ),
                                  subtitle: Text(
                                    item.category,
                                    style: const TextStyle(fontSize: 11.5, color: AppTheme.accent),
                                  ),
                                  children: [
                                    Padding(
                                      padding: const EdgeInsets.only(left: 16, right: 16, bottom: 16),
                                      child: Container(
                                        padding: const EdgeInsets.all(12),
                                        width: double.infinity,
                                        decoration: BoxDecoration(
                                          color: AppTheme.surfaceLightDark,
                                          borderRadius: BorderRadius.circular(10),
                                        ),
                                        child: Text(
                                          item.answer,
                                          style: const TextStyle(
                                            fontSize: 13,
                                            color: AppTheme.textSecondary,
                                            height: 1.45,
                                          ),
                                        ),
                                      ),
                                    ),
                                  ],
                                ),
                              ),
                            );
                          },
                        ),
                ),
              ],
            ),
    );
  }

  Widget _buildLanguageTabBar() {
    final langs = ['python', 'java', 'c'];
    return Container(
      color: AppTheme.surfaceDark,
      padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
      child: Row(
        children: langs.map((lang) {
          final isSelected = _currentLanguage == lang;
          return Padding(
            padding: const EdgeInsets.only(right: 8),
            child: ChoiceChip(
              label: Text(
                lang.toUpperCase(),
                style: TextStyle(
                  fontSize: 12,
                  fontWeight: FontWeight.bold,
                  color: isSelected ? Colors.white : AppTheme.textSecondary,
                ),
              ),
              selected: isSelected,
              selectedColor: AppTheme.primary,
              backgroundColor: AppTheme.surfaceLightDark,
              onSelected: (val) {
                if (val && _currentLanguage != lang) {
                  setState(() => _currentLanguage = lang);
                  _loadQAs();
                }
              },
            ),
          );
        }).toList(),
      ),
    );
  }
}
