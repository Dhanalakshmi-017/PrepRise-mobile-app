import 'dart:convert';
import 'package:flutter/services.dart';
import 'package:shared_preferences/shared_preferences.dart';
import '../models/user_profile.dart';

class AuthService {
  static const String _keyProfile = 'preprise_user_profile';
  static const String _keyIsLoggedIn = 'preprise_user_logged_in';

  static Future<UserProfile> getCurrentUser() async {
    final prefs = await SharedPreferences.getInstance();
    final profileStr = prefs.getString(_keyProfile);
    if (profileStr != null) {
      return UserProfile.fromJson(jsonDecode(profileStr));
    }

    // Default seed from users.json
    try {
      final jsonStr = await rootBundle.loadString('assets/data/users.json');
      final Map<String, dynamic> users = jsonDecode(jsonStr);
      if (users.containsKey('rahul.chandran@college.edu')) {
        final profile = UserProfile.fromJson(users['rahul.chandran@college.edu']);
        await saveCurrentUser(profile);
        return profile;
      }
    } catch (_) {}

    return UserProfile(
      email: 'rahul.chandran@college.edu',
      name: 'Rahul Chandran',
      college: 'NIT Trichy',
      degree: 'B.Tech CSE',
      gradYear: '2026',
      targetRole: 'Software Development Engineer',
    );
  }

  static Future<void> saveCurrentUser(UserProfile profile) async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setString(_keyProfile, jsonEncode(profile.toJson()));
    await prefs.setBool(_keyIsLoggedIn, true);
  }

  static Future<bool> isLoggedIn() async {
    final prefs = await SharedPreferences.getInstance();
    return prefs.getBool(_keyIsLoggedIn) ?? true;
  }

  static Future<void> logout() async {
    final prefs = await SharedPreferences.getInstance();
    await prefs.setBool(_keyIsLoggedIn, false);
  }
}
