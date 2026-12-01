import 'package:flutter/material.dart';
import '../theme/app_theme.dart';

class ScoreMeter extends StatelessWidget {
  final int score;
  final String label;
  final double size;

  const ScoreMeter({
    super.key,
    required this.score,
    this.label = 'Readiness Score',
    this.size = 130,
  });

  Color _getScoreColor(int val) {
    if (val >= 80) return AppTheme.success;
    if (val >= 60) return AppTheme.warning;
    return AppTheme.error;
  }

  @override
  Widget build(BuildContext context) {
    final color = _getScoreColor(score);
    final percent = (score / 100).clamp(0.0, 1.0);

    return Column(
      mainAxisSize: MainAxisSize.min,
      children: [
        SizedBox(
          width: size,
          height: size,
          child: Stack(
            alignment: Alignment.center,
            children: [
              // Track
              SizedBox(
                width: size,
                height: size,
                child: CircularProgressIndicator(
                  value: 1.0,
                  strokeWidth: 9,
                  valueColor: AlwaysStoppedAnimation<Color>(
                    AppTheme.borderDark.withOpacity(0.5),
                  ),
                ),
              ),
              // Value Arc
              SizedBox(
                width: size,
                height: size,
                child: CircularProgressIndicator(
                  value: percent,
                  strokeWidth: 9,
                  strokeCap: StrokeCap.round,
                  valueColor: AlwaysStoppedAnimation<Color>(color),
                ),
              ),
              // Center Label
              Column(
                mainAxisSize: MainAxisSize.min,
                children: [
                  Text(
                    '$score%',
                    style: TextStyle(
                      color: AppTheme.textPrimary,
                      fontSize: size * 0.22,
                      fontWeight: FontWeight.bold,
                    ),
                  ),
                  Text(
                    score >= 80 ? 'JOB READY' : 'IN PROGRESS',
                    style: TextStyle(
                      color: color,
                      fontSize: size * 0.08,
                      fontWeight: FontWeight.w700,
                      letterSpacing: 0.5,
                    ),
                  ),
                ],
              ),
            ],
          ),
        ),
        const SizedBox(height: 10),
        Text(
          label,
          style: const TextStyle(
            color: AppTheme.textSecondary,
            fontSize: 13,
            fontWeight: FontWeight.w500,
          ),
        ),
      ],
    );
  }
}
