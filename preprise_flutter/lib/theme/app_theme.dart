import 'package:flutter/material.dart';
import 'package:google_fonts/google_fonts.dart';

class AppTheme {
  // Brand & Accent Colors matching style.css
  static const Color orange = Color(0xFFF59E0B);
  static const Color orangeBright = Color(0xFFFF6B00);
  static const Color pink = Color(0xFFEC4899);
  static const Color magenta = Color(0xFFD946EF);
  static const Color purple = Color(0xFFA855F7);
  static const Color purpleLight = Color(0xFFC084FC);
  static const Color blue = Color(0xFF0284C7);
  static const Color blueBright = Color(0xFF38BDF8);
  static const Color red = Color(0xFFF43F5E);
  static const Color success = Color(0xFF10B981);
  static const Color warning = Color(0xFFF59E0B);
  static const Color error = Color(0xFFF43F5E);

  // Dark Canvas & Surface
  static const Color bgDark = Color(0xFF07060B);
  static const Color surfaceDark = Color(0xFF120E1C);
  static const Color surfaceLightDark = Color(0xFF1E1730);
  static const Color borderDark = Color(0x1FFFFFFF); // rgba(255,255,255,0.12)
  static const Color borderSubtleDark = Color(0x14FFFFFF); // rgba(255,255,255,0.08)

  // Light Canvas & Surface
  static const Color bgLight = Color(0xFFF8FAFC);
  static const Color surfaceLight = Color(0xFFFFFFFF);
  static const Color surfaceLightCard = Color(0xFFFFFFFF);
  static const Color borderLight = Color(0xFFCBD5E1);
  static const Color borderSubtleLight = Color(0x1A000000); // rgba(0,0,0,0.10)

  // Text Colors
  static const Color textWhite = Color(0xFFF8FAFC);
  static const Color textMutedDark = Color(0xFF94A3B8);
  static const Color textDimDark = Color(0xFF64748B);

  static const Color textDark = Color(0xFF0F172A);
  static const Color textMutedLight = Color(0xFF475569);
  static const Color textDimLight = Color(0xFF64748B);

  // Common Aliases for screens
  static const Color primary = purple;
  static const Color primaryDark = Color(0xFF7E22CE);
  static const Color accent = pink;
  static const Color cyanAccent = blueBright;
  static const Color cardDark = surfaceDark;
  static const Color textPrimary = textWhite;
  static const Color textSecondary = textMutedDark;
  static const Color textMuted = textDimDark;

  // Gradients matching style.css
  static const LinearGradient ctaGradient = LinearGradient(
    colors: [orangeBright, pink, Color(0xFF9333EA)],
    stops: [0.0, 0.5, 1.0],
    begin: Alignment.centerLeft,
    end: Alignment.centerRight,
  );

  static const LinearGradient textGradient = LinearGradient(
    colors: [orange, pink, purple],
    stops: [0.0, 0.7, 1.0],
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
  );

  static const LinearGradient warmGradient = LinearGradient(
    colors: [orange, pink],
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
  );

  static const LinearGradient darkCardGradient = LinearGradient(
    colors: [Color(0xFF161024), Color(0xFF0F0B1A)],
    begin: Alignment.topLeft,
    end: Alignment.bottomRight,
  );

  static ThemeData get darkTheme {
    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.dark,
      scaffoldBackgroundColor: bgDark,
      primaryColor: purple,
      colorScheme: const ColorScheme.dark(
        primary: purple,
        secondary: pink,
        surface: surfaceDark,
        error: red,
        onPrimary: Colors.white,
        onSecondary: Colors.white,
        onSurface: textWhite,
      ),
      textTheme: GoogleFonts.interTextTheme(
        ThemeData.dark().textTheme.copyWith(
          displayLarge: GoogleFonts.plusJakartaSans(
            fontSize: 32,
            fontWeight: FontWeight.bold,
            color: textWhite,
            letterSpacing: -0.5,
          ),
          displayMedium: GoogleFonts.plusJakartaSans(
            fontSize: 24,
            fontWeight: FontWeight.bold,
            color: textWhite,
            letterSpacing: -0.3,
          ),
          titleLarge: GoogleFonts.plusJakartaSans(
            fontSize: 20,
            fontWeight: FontWeight.w600,
            color: textWhite,
          ),
          titleMedium: GoogleFonts.inter(
            fontSize: 16,
            fontWeight: FontWeight.w600,
            color: textWhite,
          ),
          bodyLarge: GoogleFonts.inter(
            fontSize: 15,
            color: textWhite,
            height: 1.5,
          ),
          bodyMedium: GoogleFonts.inter(
            fontSize: 14,
            color: textMutedDark,
            height: 1.4,
          ),
          labelLarge: GoogleFonts.inter(
            fontSize: 14,
            fontWeight: FontWeight.w600,
            color: Colors.white,
          ),
        ),
      ),
      appBarTheme: AppBarTheme(
        backgroundColor: bgDark,
        elevation: 0,
        centerTitle: false,
        titleTextStyle: GoogleFonts.plusJakartaSans(
          fontSize: 20,
          fontWeight: FontWeight.bold,
          color: textWhite,
        ),
        iconTheme: const IconThemeData(color: textWhite),
      ),
      cardTheme: const CardThemeData(
        color: surfaceDark,
        elevation: 0,
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.all(Radius.circular(16)),
          side: BorderSide(color: borderDark, width: 1),
        ),
      ),
    );
  }

  static ThemeData get lightTheme {
    return ThemeData(
      useMaterial3: true,
      brightness: Brightness.light,
      scaffoldBackgroundColor: bgLight,
      primaryColor: purple,
      colorScheme: const ColorScheme.light(
        primary: purple,
        secondary: pink,
        surface: surfaceLight,
        error: red,
        onPrimary: Colors.white,
        onSecondary: Colors.white,
        onSurface: textDark,
      ),
      textTheme: GoogleFonts.interTextTheme(
        ThemeData.light().textTheme.copyWith(
          displayLarge: GoogleFonts.plusJakartaSans(
            fontSize: 32,
            fontWeight: FontWeight.bold,
            color: textDark,
            letterSpacing: -0.5,
          ),
          displayMedium: GoogleFonts.plusJakartaSans(
            fontSize: 24,
            fontWeight: FontWeight.bold,
            color: textDark,
            letterSpacing: -0.3,
          ),
          titleLarge: GoogleFonts.plusJakartaSans(
            fontSize: 20,
            fontWeight: FontWeight.w600,
            color: textDark,
          ),
          titleMedium: GoogleFonts.inter(
            fontSize: 16,
            fontWeight: FontWeight.w600,
            color: textDark,
          ),
          bodyLarge: GoogleFonts.inter(
            fontSize: 15,
            color: textDark,
            height: 1.5,
          ),
          bodyMedium: GoogleFonts.inter(
            fontSize: 14,
            color: textMutedLight,
            height: 1.4,
          ),
          labelLarge: GoogleFonts.inter(
            fontSize: 14,
            fontWeight: FontWeight.w600,
            color: textDark,
          ),
        ),
      ),
      appBarTheme: AppBarTheme(
        backgroundColor: bgLight,
        elevation: 0,
        centerTitle: false,
        titleTextStyle: GoogleFonts.plusJakartaSans(
          fontSize: 20,
          fontWeight: FontWeight.bold,
          color: textDark,
        ),
        iconTheme: const IconThemeData(color: textDark),
      ),
      cardTheme: const CardThemeData(
        color: surfaceLight,
        elevation: 2,
        shadowColor: Color(0x1464748B),
        shape: RoundedRectangleBorder(
          borderRadius: BorderRadius.all(Radius.circular(16)),
          side: BorderSide(color: borderLight, width: 1),
        ),
      ),
    );
  }
}
