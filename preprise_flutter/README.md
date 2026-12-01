# PrepRise Mobile - Flutter & Android Suite

PrepRise is an AI-powered placement preparation mobile application built with Flutter, designed to help university students and software engineering candidates ace technical interviews, HR screenings, algorithmic coding challenges, and resume ATS scans.

---

## 🚀 How to Open in Android Studio

1. Launch **Android Studio**.
2. Click **Open** (or `File -> Open`).
3. Select this folder:
   ```
   C:\Users\dhivy\OneDrive\Desktop\PrepRise\preprise_flutter
   ```
4. Allow Android Studio and the Flutter plugin to index the project and sync Gradle dependencies automatically.
5. In the top device dropdown, select your connected Android device or Android Emulator.
6. Click **Run (`Shift + F10`)** or press the green **Play** button.

---

## 📦 How to Build the Android APK

### Option 1: Terminal Command
Inside `preprise_flutter`, run:
```bash
# Debug APK
flutter build apk --debug

# Release APK (Optimized)
flutter build apk --release
```
The output APK file will be generated at:
```
build/app/outputs/flutter-apk/app-release.apk
```

### Option 2: Android Studio Menu
1. Go to `Build -> Flutter -> Build APK`
2. Once complete, click the **"locate"** link in the event log to find `app-release.apk`.

---

## 🌟 Key Features & Architecture

- **AI HR Mock Interview Simulator** (`lib/screens/hr_interview_screen.dart`):
  Dynamic role-based behavioral questions evaluated in real time by Google Gemini AI with STAR methodology scoring, strengths, and areas for improvement.
- **Technical Coding Arena** (`lib/screens/tech_interview_screen.dart`):
  Domain-specific architecture, system design, and coding questions with rubric evaluation.
- **DSA Problem Lab** (`lib/screens/dsa_practice_screen.dart`):
  Curated algorithmic questions with starter templates in Python, Java, and C, with Gemini Big-O time and space complexity explanations.
- **Resume ATS & JD Matcher** (`lib/screens/resume_analyzer_screen.dart`):
  Automated ATS compatibility scanner that highlights matched keywords, missing competencies, and recruiter recommendations.
- **Gemini AI Engine & Settings** (`lib/services/gemini_service.dart`, `lib/screens/settings_screen.dart`):
  Direct Google Generative AI REST integration with automatic multi-model fallback (`gemini-1.5-flash`, `gemini-2.0-flash`, `gemini-1.5-pro`) and in-app API key tester.

---

## 🔧 Project Structure

```
preprise_flutter/
├── android/
│   ├── app/
│   │   ├── build.gradle.kts
│   │   └── src/main/AndroidManifest.xml (Internet permissions & cleartext config)
│   └── local.properties
├── assets/
│   └── data/
│       └── dsa_questions.json (Full question bank with test cases & code starters)
├── lib/
│   ├── config/
│   │   ├── app_constants.dart
│   │   └── gemini_config.dart
│   ├── models/
│   │   ├── dsa_problem.dart
│   │   ├── evaluation_result.dart
│   │   ├── interview_question.dart
│   │   └── resume_analysis.dart
│   ├── screens/
│   │   ├── dsa_practice_screen.dart
│   │   ├── home_screen.dart
│   │   ├── hr_interview_screen.dart
│   │   ├── resume_analyzer_screen.dart
│   │   ├── settings_screen.dart
│   │   └── tech_interview_screen.dart
│   ├── services/
│   │   ├── gemini_service.dart
│   │   └── storage_service.dart
│   ├── theme/
│   │   └── app_theme.dart
│   ├── widgets/
│   │   ├── gradient_button.dart
│   │   ├── score_meter.dart
│   │   └── stat_card.dart
│   └── main.dart
└── pubspec.yaml
```
