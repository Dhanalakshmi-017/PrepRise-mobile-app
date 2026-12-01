import 'dart:convert';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../models/interview_history_item.dart';

class HistoryService {
  static const String _keyHistory = 'preprise_interview_history_list';

  static Future<List<InterviewHistoryItem>> getHistory() async {
    final prefs = await SharedPreferences.getInstance();
    final jsonListStr = prefs.getStringList(_keyHistory);

    if (jsonListStr != null && jsonListStr.isNotEmpty) {
      return jsonListStr.map((s) => InterviewHistoryItem.fromJson(jsonDecode(s))).toList();
    }

    // Seed from bundled assets/data/interview_history.json
    try {
      final jsonStr = await rootBundle.loadString('assets/data/interview_history.json');
      final List<dynamic> data = jsonDecode(jsonStr);
      final seeded = data.map((item) => InterviewHistoryItem.fromJson(item)).toList();
      await saveAll(seeded);
      return seeded;
    } catch (_) {
      return [];
    }
  }

  static Future<void> addHistoryItem(InterviewHistoryItem item) async {
    final current = await getHistory();
    current.insert(0, item);
    await saveAll(current);
  }

  static Future<void> saveAll(List<InterviewHistoryItem> items) async {
    final prefs = await SharedPreferences.getInstance();
    final list = items.map((i) => jsonEncode(i.toJson())).toList();
    await prefs.setStringList(_keyHistory, list);
  }

  static Future<void> clearHistory() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_keyHistory);
  }
}
