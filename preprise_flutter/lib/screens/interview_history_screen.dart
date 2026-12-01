import 'package:flutter/material.dart';
import '../theme/app_theme.dart';
import '../models/interview_history_item.dart';
import '../services/history_service.dart';

class InterviewHistoryScreen extends StatefulWidget {
  const InterviewHistoryScreen({super.key});

  @override
  State<InterviewHistoryScreen> createState() => _InterviewHistoryScreenState();
}

class _InterviewHistoryScreenState extends State<InterviewHistoryScreen> {
  List<InterviewHistoryItem> _history = [];
  bool _isLoading = true;

  @override
  void initState() {
    super.initState();
    _loadHistory();
  }

  Future<void> _loadHistory() async {
    final list = await HistoryService.getHistory();
    if (mounted) {
      setState(() {
        _history = list;
        _isLoading = false;
      });
    }
  }

  @override
  Widget build(BuildContext context) {
    return Scaffold(
      appBar: AppBar(
        title: const Text('Interview History & Reports'),
        actions: [
          IconButton(
            icon: const Icon(Icons.refresh_rounded),
            onPressed: _loadHistory,
          ),
        ],
      ),
      body: _isLoading
          ? const Center(child: CircularProgressIndicator())
          : _history.isEmpty
              ? const Center(
                  child: Text('No previous interview records found.',
                      style: TextStyle(color: AppTheme.textSecondary)),
                )
              : ListView.builder(
                  padding: const EdgeInsets.symmetric(horizontal: 16, vertical: 14),
                  itemCount: _history.length,
                  itemBuilder: (ctx, idx) {
                    final item = _history[idx];
                    return _buildHistoryCard(item);
                  },
                ),
    );
  }

  Widget _buildHistoryCard(InterviewHistoryItem item) {
    final score = item.overallScore;
    final color = score >= 80 ? AppTheme.success : score >= 60 ? AppTheme.warning : AppTheme.error;

    return Container(
      margin: const EdgeInsets.only(bottom: 14),
      decoration: BoxDecoration(
        color: AppTheme.surfaceDark,
        borderRadius: BorderRadius.circular(16),
        border: Border.all(color: AppTheme.borderDark),
      ),
      child: Theme(
        data: Theme.of(context).copyWith(dividerColor: Colors.transparent),
        child: ExpansionTile(
          tilePadding: const EdgeInsets.symmetric(horizontal: 16, vertical: 8),
          title: Row(
            mainAxisAlignment: MainAxisAlignment.spaceBetween,
            children: [
              Text(
                item.type,
                style: const TextStyle(fontSize: 15, fontWeight: FontWeight.bold, color: AppTheme.textPrimary),
              ),
              Container(
                padding: const EdgeInsets.symmetric(horizontal: 8, vertical: 3),
                decoration: BoxDecoration(
                  color: color.withOpacity(0.15),
                  borderRadius: BorderRadius.circular(6),
                ),
                child: Text(
                  '${item.overallScore}% • ${item.grade}',
                  style: TextStyle(fontSize: 11, fontWeight: FontWeight.bold, color: color),
                ),
              ),
            ],
          ),
          subtitle: Column(
            crossAxisAlignment: CrossAxisAlignment.start,
            children: [
              const SizedBox(height: 4),
              Text(
                '${item.dateStr} • ${item.difficulty}',
                style: const TextStyle(fontSize: 12, color: AppTheme.textMuted),
              ),
              const SizedBox(height: 4),
              Text(
                item.verdict,
                style: const TextStyle(fontSize: 12, color: AppTheme.cyanAccent, fontWeight: FontWeight.w500),
              ),
            ],
          ),
          children: [
            Padding(
              padding: const EdgeInsets.only(left: 16, right: 16, bottom: 16),
              child: Column(
                crossAxisAlignment: CrossAxisAlignment.start,
                children: [
                  const Divider(color: AppTheme.borderDark, height: 16),
                  const Text('Domain Breakdown:',
                      style: TextStyle(fontSize: 13, fontWeight: FontWeight.bold, color: AppTheme.textPrimary)),
                  const SizedBox(height: 8),
                  ...item.domainBreakdown.entries.map((e) {
                    final label = e.key.replaceAll('_', ' ').toUpperCase();
                    final val = e.value;
                    return Padding(
                      padding: const EdgeInsets.only(bottom: 6),
                      child: Row(
                        children: [
                          Expanded(
                            flex: 3,
                            child: Text(label, style: const TextStyle(fontSize: 11, color: AppTheme.textSecondary)),
                          ),
                          Expanded(
                            flex: 4,
                            child: LinearProgressIndicator(
                              value: val / 100.0,
                              backgroundColor: AppTheme.surfaceLightDark,
                              valueColor: AlwaysStoppedAnimation<Color>(
                                val >= 70 ? AppTheme.success : AppTheme.warning,
                              ),
                              minHeight: 5,
                            ),
                          ),
                          const SizedBox(width: 8),
                          Text('$val%', style: const TextStyle(fontSize: 11, fontWeight: FontWeight.bold)),
                        ],
                      ),
                    );
                  }),
                  if (item.strengths.isNotEmpty) ...[
                    const SizedBox(height: 10),
                    const Text('Strengths:',
                        style: TextStyle(fontSize: 13, fontWeight: FontWeight.bold, color: AppTheme.success)),
                    const SizedBox(height: 4),
                    ...item.strengths.map((s) => Text('• $s',
                        style: const TextStyle(fontSize: 12, color: AppTheme.textSecondary))),
                  ],
                  if (item.improvements.isNotEmpty) ...[
                    const SizedBox(height: 8),
                    const Text('Improvements:',
                        style: TextStyle(fontSize: 13, fontWeight: FontWeight.bold, color: AppTheme.warning)),
                    const SizedBox(height: 4),
                    ...item.improvements.map((imp) => Text('• $imp',
                        style: const TextStyle(fontSize: 12, color: AppTheme.textSecondary))),
                  ],
                ],
              ),
            ),
          ],
        ),
      ),
    );
  }
}
