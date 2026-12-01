import 'package:shared_preferences/shared_preferences.dart';
import '../config/gemini_config.dart';

class StorageService {
  static const String _keyInterviewCount = 'preprise_interview_count';
  static const String _keyScoreSum = 'preprise_score_sum';
  static const String _keyScoreCount = 'preprise_score_count';
  static const String _keyCompletedDsa = 'preprise_completed_dsa';

  static Future<String?> getCustomApiKey() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(GeminiConfig.storageKeyApiKey);
  }

  static Future<void> setCustomApiKey(String key) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(GeminiConfig.storageKeyApiKey, key.trim());
  }

  static Future<String?> getSelectedModel() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getString(GeminiConfig.storageKeyModel);
  }

  static Future<void> setSelectedModel(String model) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(GeminiConfig.storageKeyModel, model);
  }

  static Future<int> getInterviewCount() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getInt(_keyInterviewCount) ?? 4;
  }

  static Future<void> recordInterviewScore(int score) async {
    final prefs = await SharedPreferences.getInstance();
    final count = (prefs.getInt(_keyScoreCount) ?? 4) + 1;
    final sum = (prefs.getInt(_keyScoreSum) ?? (4 * 78)) + score;
    await prefs.setInt(_keyScoreCount, count);
    await prefs.setInt(_keyScoreSum, sum);
    await prefs.setInt(_keyInterviewCount, count);
  }

  static Future<int> getAverageScore() async {
    final prefs = await SharedPreferences.getInstance();
    final count = prefs.getInt(_keyScoreCount) ?? 4;
    final sum = prefs.getInt(_keyScoreSum) ?? (4 * 78);
    if (count == 0) return 78;
    return (sum / count).round().clamp(0, 100);
  }

  static Future<List<String>> getCompletedDsaList() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getStringList(_keyCompletedDsa) ?? ['1', '3'];
  }

  static Future<void> toggleDsaCompleted(String id) async {
    final prefs = await SharedPreferences.getInstance();
    final list = prefs.getStringList(_keyCompletedDsa) ?? ['1', '3'];
    if (list.contains(id)) {
      list.remove(id);
    } else {
      list.add(id);
    }
    await prefs.setStringList(_keyCompletedDsa, list);
  }

  static Future<void> resetAllStats() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.remove(_keyInterviewCount);
    await prefs.remove(_keyScoreSum);
    await prefs.remove(_keyScoreCount);
    await prefs.remove(_keyCompletedDsa);
  }
}
