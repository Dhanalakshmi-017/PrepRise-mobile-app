css_content = '''

/* ==========================================================================
   PREPRISE AI TECHNICAL INTERVIEW FLOW STYLING
   ========================================================================== */

/* Track Badge Pill */
.tech-track-badge-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 4px 12px;
  background: rgba(245, 166, 35, 0.12);
  border: 1px solid rgba(245, 166, 35, 0.3);
  border-radius: 999px;
  font-size: 11.5px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.6px;
  color: #f59e0b;
  margin-bottom: 8px;
}

html[data-theme="light"] .tech-track-badge-pill,
body.light-theme .tech-track-badge-pill {
  background: rgba(245, 166, 35, 0.14);
  color: #d97706;
  border-color: rgba(245, 166, 35, 0.35);
}

/* Selection Meta Bar */
.tech-selection-bar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
  padding: 0 4px;
}

.tech-selection-meta {
  display: flex;
  align-items: center;
  gap: 8px;
}

.tech-counter-badge {
  display: inline-flex;
  align-items: center;
  padding: 4px 10px;
  background: linear-gradient(135deg, rgba(245, 166, 35, 0.2), rgba(255, 64, 129, 0.2));
  border: 1px solid rgba(255, 64, 129, 0.35);
  border-radius: 8px;
  font-size: 12px;
  font-weight: 700;
  color: #f43f5e;
}

.tech-counter-hint {
  font-size: 12.5px;
  color: #94a3b8;
}

.tech-quick-select-link {
  background: none;
  border: none;
  font-size: 12.5px;
  font-weight: 600;
  color: #94a3b8;
  cursor: pointer;
  text-decoration: underline;
  transition: color 0.2s;
}
.tech-quick-select-link:hover {
  color: #f43f5e;
}

/* Full Technical Interview Special Banner */
.tech-full-banner-card {
  position: relative;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  padding: 16px 18px;
  margin-bottom: 16px;
  border-radius: 18px;
  background: linear-gradient(135deg, rgba(245, 166, 35, 0.12), rgba(255, 64, 129, 0.12), rgba(123, 31, 162, 0.15));
  border: 1.5px solid rgba(255, 64, 129, 0.35);
  box-shadow: 0 8px 24px rgba(255, 64, 129, 0.12);
  cursor: pointer;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  overflow: hidden;
}

html[data-theme="light"] .tech-full-banner-card,
body.light-theme .tech-full-banner-card {
  background: linear-gradient(135deg, rgba(255, 247, 237, 0.95), rgba(255, 241, 242, 0.95), rgba(250, 245, 255, 0.95));
  border: 1.5px solid rgba(244, 63, 94, 0.35);
  box-shadow: 0 8px 24px rgba(244, 63, 94, 0.1);
}

.tech-full-banner-card:hover {
  transform: translateY(-2px);
  border-color: rgba(255, 64, 129, 0.6);
  box-shadow: 0 12px 30px rgba(255, 64, 129, 0.22);
}

.tech-full-banner-card.tech-full-banner--selected {
  border-color: #ff4081;
  background: linear-gradient(135deg, rgba(245, 166, 35, 0.2), rgba(255, 64, 129, 0.22), rgba(123, 31, 162, 0.25));
  box-shadow: 0 8px 28px rgba(255, 64, 129, 0.28), 0 0 0 1.5px #ff4081;
}

.tech-full-badge {
  display: inline-block;
  font-size: 10px;
  font-weight: 800;
  letter-spacing: 0.6px;
  color: #ff4081;
  margin-bottom: 4px;
}

.tech-full-title {
  font-size: 17px;
  font-weight: 800;
  color: #f8fafc;
  margin: 0 0 4px 0;
  letter-spacing: -0.2px;
}

html[data-theme="light"] .tech-full-title,
body.light-theme .tech-full-title {
  color: #0f172a;
}

.tech-full-desc {
  font-size: 12.5px;
  color: #94a3b8;
  line-height: 1.45;
  margin: 0;
}

html[data-theme="light"] .tech-full-desc,
body.light-theme .tech-full-desc {
  color: #475569;
}

/* Topic Grid (9 Cards) */
.tech-topic-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 12px;
  margin-bottom: 20px;
}

@media (min-width: 640px) {
  .tech-topic-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

.tech-topic-card {
  position: relative;
  display: flex;
  align-items: flex-start;
  gap: 14px;
  padding: 16px;
  background: rgba(22, 19, 43, 0.7);
  border: 1.5px solid rgba(255, 255, 255, 0.08);
  border-radius: 18px;
  cursor: pointer;
  transition: all 0.25s cubic-bezier(0.16, 1, 0.3, 1);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.2);
}

html[data-theme="light"] .tech-topic-card,
body.light-theme .tech-topic-card {
  background: #ffffff;
  border: 1.5px solid rgba(226, 232, 240, 0.9);
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04);
}

.tech-topic-card:hover {
  transform: translateY(-2px);
  border-color: rgba(245, 166, 35, 0.4);
  box-shadow: 0 8px 24px rgba(245, 166, 35, 0.12);
}

.tech-topic-card.tech-topic-card--selected {
  border-color: #f5a623;
  background: linear-gradient(135deg, rgba(245, 166, 35, 0.1), rgba(255, 64, 129, 0.08));
  box-shadow: 0 8px 24px rgba(245, 166, 35, 0.18), 0 0 0 1px #f5a623;
}

html[data-theme="light"] .tech-topic-card.tech-topic-card--selected,
body.light-theme .tech-topic-card.tech-topic-card--selected {
  background: linear-gradient(135deg, #fffbeb, #fff1f2);
  border-color: #f59e0b;
}

.tech-topic-card__icon {
  width: 44px;
  height: 44px;
  min-width: 44px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
  transition: transform 0.2s;
}

.tech-topic-card:hover .tech-topic-card__icon {
  transform: scale(1.05);
}

.tech-topic-card__icon--blue { background: rgba(59, 130, 246, 0.15); color: #3b82f6; }
.tech-topic-card__icon--purple { background: rgba(168, 85, 247, 0.15); color: #a855f7; }
.tech-topic-card__icon--orange { background: rgba(245, 166, 35, 0.15); color: #f59e0b; }
.tech-topic-card__icon--green { background: rgba(16, 185, 129, 0.15); color: #10b981; }
.tech-topic-card__icon--teal { background: rgba(20, 184, 166, 0.15); color: #14b8a6; }
.tech-topic-card__icon--indigo { background: rgba(99, 102, 241, 0.15); color: #6366f1; }
.tech-topic-card__icon--rose { background: rgba(244, 63, 94, 0.15); color: #f43f5e; }
.tech-topic-card__icon--amber { background: rgba(217, 119, 6, 0.15); color: #d97706; }
.tech-topic-card__icon--pink { background: rgba(236, 72, 153, 0.15); color: #ec4899; }

.tech-topic-card__content {
  flex: 1;
  min-width: 0;
}

.tech-topic-card__num {
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.6px;
  color: #94a3b8;
  margin-bottom: 2px;
}

.tech-topic-card__title {
  font-size: 15.5px;
  font-weight: 700;
  color: #f8fafc;
  margin: 0 0 4px 0;
  line-height: 1.3;
}

html[data-theme="light"] .tech-topic-card__title,
body.light-theme .tech-topic-card__title {
  color: #0f172a;
}

.tech-topic-card__desc {
  font-size: 12px;
  color: #94a3b8;
  line-height: 1.45;
  margin: 0;
}

html[data-theme="light"] .tech-topic-card__desc,
body.light-theme .tech-topic-card__desc {
  color: #64748b;
}

.tech-topic-card__check {
  display: flex;
  align-items: center;
  justify-content: center;
  width: 26px;
  height: 26px;
  min-width: 26px;
  margin-top: 4px;
}

.tech-action-container {
  margin-top: 10px;
  margin-bottom: 24px;
}

/* Selected Topic Chips in Config Screen */
.tech-selected-chips-box {
  background: rgba(22, 19, 43, 0.6);
  border: 1px solid rgba(168, 85, 247, 0.2);
  border-radius: 14px;
  padding: 12px 14px;
  margin-bottom: 16px;
}

html[data-theme="light"] .tech-selected-chips-box,
body.light-theme .tech-selected-chips-box {
  background: #f8fafc;
  border-color: rgba(226, 232, 240, 1);
}

.tech-chips-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.tech-chips-label {
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 0.6px;
  color: #f59e0b;
  text-transform: uppercase;
}

.tech-chips-edit-btn {
  background: none;
  border: none;
  color: #ff4081;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  text-decoration: underline;
}

.tech-chips-list {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.tech-chip-pill {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 4px 10px;
  background: rgba(245, 166, 35, 0.12);
  border: 1px solid rgba(245, 166, 35, 0.3);
  border-radius: 20px;
  font-size: 12px;
  font-weight: 600;
  color: #f59e0b;
}

/* Difficulty Cards Grid (4 Cards: Easy, Medium, Hard, Adaptive) */
.tech-diff-cards-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 10px;
}

@media (min-width: 640px) {
  .tech-diff-cards-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

.tech-diff-card {
  padding: 14px;
  background: rgba(26, 22, 51, 0.6);
  border: 1.5px solid rgba(255, 255, 255, 0.08);
  border-radius: 14px;
  cursor: pointer;
  transition: all 0.2s ease;
}

html[data-theme="light"] .tech-diff-card,
body.light-theme .tech-diff-card {
  background: #ffffff;
  border: 1.5px solid rgba(226, 232, 240, 0.9);
}

.tech-diff-card:hover {
  border-color: rgba(245, 166, 35, 0.4);
  transform: translateY(-1px);
}

.tech-diff-card.tech-diff-card--active {
  border-color: #f5a623;
  background: linear-gradient(135deg, rgba(245, 166, 35, 0.12), rgba(255, 64, 129, 0.08));
  box-shadow: 0 4px 16px rgba(245, 166, 35, 0.16);
}

.tech-diff-card__header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.tech-diff-name {
  font-size: 15px;
  font-weight: 700;
  color: #f8fafc;
}

html[data-theme="light"] .tech-diff-name,
body.light-theme .tech-diff-name {
  color: #0f172a;
}

.tech-diff-badge {
  font-size: 10.5px;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 6px;
  text-transform: uppercase;
}

.tech-diff-badge--easy { background: rgba(16, 185, 129, 0.15); color: #10b981; }
.tech-diff-badge--medium { background: rgba(245, 166, 35, 0.15); color: #f59e0b; }
.tech-diff-badge--hard { background: rgba(244, 63, 94, 0.15); color: #f43f5e; }
.tech-diff-badge--adaptive { background: linear-gradient(135deg, rgba(168, 85, 247, 0.2), rgba(255, 64, 129, 0.2)); color: #ff4081; border: 1px solid rgba(255, 64, 129, 0.3); }

.tech-diff-points {
  margin: 0;
  padding-left: 18px;
  font-size: 11.5px;
  color: #94a3b8;
  line-height: 1.5;
}

html[data-theme="light"] .tech-diff-points,
body.light-theme .tech-diff-points {
  color: #64748b;
}

/* Custom Questions Stepper */
.tech-custom-stepper {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 12px;
  background: rgba(22, 19, 43, 0.7);
  border: 1px solid rgba(168, 85, 247, 0.2);
  border-radius: 12px;
  padding: 8px 14px;
}

html[data-theme="light"] .tech-custom-stepper,
body.light-theme .tech-custom-stepper {
  background: #f1f5f9;
  border-color: rgba(226, 232, 240, 1);
}

.tech-stepper-btn {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  background: rgba(255, 255, 255, 0.1);
  border: none;
  font-size: 18px;
  font-weight: 700;
  color: #f8fafc;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
}

html[data-theme="light"] .tech-stepper-btn,
body.light-theme .tech-stepper-btn {
  background: #ffffff;
  color: #0f172a;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.tech-stepper-val {
  font-size: 14px;
  font-weight: 700;
  color: #f8fafc;
  min-width: 90px;
  text-align: center;
}

html[data-theme="light"] .tech-stepper-val,
body.light-theme .tech-stepper-val {
  color: #0f172a;
}

.tech-stepper-duration {
  font-size: 12px;
  color: #94a3b8;
  margin-left: 8px;
}

/* Resume Context Card in Config */
.tech-resume-context-card {
  background: rgba(22, 19, 43, 0.6);
  border: 1.5px solid rgba(168, 85, 247, 0.2);
  border-radius: 16px;
  padding: 14px 16px;
  margin-bottom: 16px;
}

html[data-theme="light"] .tech-resume-context-card,
body.light-theme .tech-resume-context-card {
  background: #ffffff;
  border: 1.5px solid rgba(226, 232, 240, 0.9);
}

.tech-resume-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}

.tech-resume-title-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}

.tech-resume-icon {
  font-size: 20px;
}

.tech-resume-title {
  font-size: 14px;
  font-weight: 700;
  color: #f8fafc;
  margin: 0;
}

html[data-theme="light"] .tech-resume-title,
body.light-theme .tech-resume-title {
  color: #0f172a;
}

.tech-resume-subtitle {
  font-size: 11.5px;
  color: #94a3b8;
  margin: 0;
}

.tech-resume-status-pill {
  font-size: 11px;
  font-weight: 700;
  padding: 3px 8px;
  border-radius: 6px;
  background: rgba(16, 185, 129, 0.15);
  color: #10b981;
}

/* Ready Screen Specs Card */
.tech-ready-card {
  background: rgba(22, 19, 43, 0.8);
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  border-radius: 20px;
  padding: 20px;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.3);
}

html[data-theme="light"] .tech-ready-card,
body.light-theme .tech-ready-card {
  background: #ffffff;
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  box-shadow: 0 12px 32px rgba(168, 85, 247, 0.08);
}

.tech-ready-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 14px;
  padding-bottom: 16px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
  margin-bottom: 16px;
}

html[data-theme="light"] .tech-ready-grid,
body.light-theme .tech-ready-grid {
  border-bottom: 1px solid rgba(226, 232, 240, 1);
}

.tech-ready-item {
  display: flex;
  flex-direction: column;
  gap: 3px;
}

.tech-ready-label {
  font-size: 11px;
  font-weight: 700;
  color: #94a3b8;
  text-transform: uppercase;
  letter-spacing: 0.5px;
}

.tech-ready-value {
  font-size: 14px;
  font-weight: 700;
  color: #f8fafc;
}

html[data-theme="light"] .tech-ready-value,
body.light-theme .tech-ready-value {
  color: #0f172a;
}

.tech-ready-rules {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 20px;
}

.tech-rule-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
}

.tech-rule-icon {
  font-size: 16px;
  margin-top: 1px;
}

.tech-rule-text {
  font-size: 12.5px;
  color: #94a3b8;
  line-height: 1.45;
  margin: 0;
}

html[data-theme="light"] .tech-rule-text,
body.light-theme .tech-rule-text {
  color: #475569;
}

.tech-ready-actions {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.tech-btn-secondary {
  width: 100%;
  padding: 12px;
  background: transparent;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 12px;
  color: #94a3b8;
  font-size: 13.5px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s;
  text-align: center;
}

html[data-theme="light"] .tech-btn-secondary,
body.light-theme .tech-btn-secondary {
  border-color: rgba(203, 213, 225, 1);
  color: #64748b;
}

.tech-btn-secondary:hover {
  color: #f8fafc;
  border-color: rgba(255, 255, 255, 0.3);
}

html[data-theme="light"] .tech-btn-secondary:hover,
body.light-theme .tech-btn-secondary:hover {
  color: #0f172a;
  background: #f8fafc;
}

/* AI Interviewer Presentation Box */
.tech-question-box {
  background: rgba(22, 19, 43, 0.8);
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  border-radius: 20px;
  padding: 18px 18px 16px 18px;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25);
  margin-bottom: 14px;
}

html[data-theme="light"] .tech-question-box,
body.light-theme .tech-question-box {
  background: #ffffff;
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  box-shadow: 0 8px 24px rgba(168, 85, 247, 0.08);
}

.tech-interviewer-header {
  display: flex;
  align-items: center;
  gap: 14px;
  margin-bottom: 12px;
}

.tech-ai-avatar-wrap {
  position: relative;
  width: 48px;
  height: 48px;
}

.tech-ai-avatar {
  width: 48px;
  height: 48px;
  border-radius: 50%;
  background: linear-gradient(135deg, #f5a623, #ff4081, #7b1fa2);
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  font-size: 20px;
  box-shadow: 0 4px 14px rgba(255, 64, 129, 0.4);
  position: relative;
  z-index: 2;
  animation: tech-pulse-glow 3s infinite alternate;
}

@keyframes tech-pulse-glow {
  0% { transform: scale(1); box-shadow: 0 0 0 0 rgba(255, 64, 129, 0.4); }
  100% { transform: scale(1.04); box-shadow: 0 0 0 10px rgba(255, 64, 129, 0); }
}

.tech-ai-sound-ripples {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  border-radius: 50%;
  pointer-events: none;
}

.tech-ai-name {
  font-size: 13.5px;
  font-weight: 700;
  color: #f8fafc;
}

html[data-theme="light"] .tech-ai-name,
body.light-theme .tech-ai-name {
  color: #0f172a;
}

.tech-ai-status {
  font-size: 11px;
  font-weight: 600;
  color: #10b981;
  background: rgba(16, 185, 129, 0.12);
  padding: 2px 7px;
  border-radius: 6px;
}

.tech-question-meta-pills {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 6px;
  margin-top: 4px;
}

.tech-q-pill {
  font-size: 10.5px;
  font-weight: 700;
  letter-spacing: 0.5px;
  text-transform: uppercase;
  padding: 2px 8px;
  border-radius: 6px;
}

.tech-q-pill--topic { background: rgba(245, 166, 35, 0.15); color: #f59e0b; }
.tech-q-pill--subtopic { background: rgba(168, 85, 247, 0.15); color: #c084fc; }
.tech-q-pill--adaptive { background: linear-gradient(135deg, rgba(255, 64, 129, 0.2), rgba(123, 31, 162, 0.2)); color: #ff4081; border: 1px solid rgba(255, 64, 129, 0.35); }

.tech-question-title {
  font-size: 18px;
  font-weight: 700;
  color: #f8fafc;
  line-height: 1.4;
  margin: 0 0 12px 0;
}

html[data-theme="light"] .tech-question-title,
body.light-theme .tech-question-title {
  color: #0f172a;
}

.tech-question-aux-actions {
  display: flex;
  align-items: center;
  gap: 8px;
  padding-top: 8px;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

html[data-theme="light"] .tech-question-aux-actions,
body.light-theme .tech-question-aux-actions {
  border-top-color: rgba(226, 232, 240, 1);
}

.tech-aux-btn {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 8px;
  padding: 5px 10px;
  font-size: 12px;
  font-weight: 600;
  color: #94a3b8;
  cursor: pointer;
  transition: all 0.2s;
}

html[data-theme="light"] .tech-aux-btn,
body.light-theme .tech-aux-btn {
  background: #f1f5f9;
  border-color: rgba(203, 213, 225, 1);
  color: #475569;
}

.tech-aux-btn:hover {
  background: rgba(255, 255, 255, 0.12);
  color: #f8fafc;
}

/* Hint Box */
.tech-hint-box {
  background: rgba(245, 166, 35, 0.1);
  border: 1px solid rgba(245, 166, 35, 0.3);
  border-radius: 12px;
  padding: 10px 14px;
  margin-top: 10px;
}

.tech-hint-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 12px;
  font-weight: 700;
  color: #f59e0b;
  margin-bottom: 4px;
}

.tech-hint-close {
  background: none;
  border: none;
  color: #94a3b8;
  cursor: pointer;
  font-size: 13px;
}

.tech-hint-text {
  font-size: 13px;
  color: #e2e8f0;
  line-height: 1.4;
  margin: 0;
}

html[data-theme="light"] .tech-hint-text,
body.light-theme .tech-hint-text {
  color: #334155;
}

/* Voice & Transcript Panels */
.tech-transcript-box {
  margin-top: 14px;
  text-align: left;
}

.tech-transcript-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}

.tech-transcript-label {
  font-size: 12px;
  font-weight: 700;
  color: #f8fafc;
}

html[data-theme="light"] .tech-transcript-label,
body.light-theme .tech-transcript-label {
  color: #0f172a;
}

.tech-transcript-hint {
  font-size: 11px;
  color: #94a3b8;
}

.tech-transcript-textarea {
  width: 100%;
  min-height: 80px;
  background: rgba(18, 15, 38, 0.7);
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  border-radius: 12px;
  padding: 12px 14px;
  color: #f8fafc;
  font-size: 14px;
  line-height: 1.5;
  font-family: inherit;
  resize: vertical;
  outline: none;
  box-sizing: border-box;
}

html[data-theme="light"] .tech-transcript-textarea,
body.light-theme .tech-transcript-textarea {
  background: #f8fafc;
  border-color: rgba(203, 213, 225, 1);
  color: #0f172a;
}

.tech-transcript-textarea:focus {
  border-color: #ff4081;
}

.tech-voice-footer {
  margin-top: 14px;
}

/* Video Mode Layout */
.tech-video-streams-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 12px;
  margin-bottom: 12px;
}

@media (min-width: 640px) {
  .tech-video-streams-grid {
    grid-template-columns: 1fr 1fr;
  }
}

.tech-stream-box {
  position: relative;
  aspect-ratio: 4 / 3;
  background: #0d0b1a;
  border-radius: 16px;
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
}

.tech-webcam-element {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.tech-webcam-placeholder {
  text-align: center;
  color: #94a3b8;
  padding: 16px;
}

.tech-webcam-placeholder p {
  font-size: 12px;
  margin-top: 8px;
}

.tech-ai-orb-lg {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background: linear-gradient(135deg, #f5a623, #ff4081, #7b1fa2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 28px;
  color: #ffffff;
  box-shadow: 0 0 24px rgba(255, 64, 129, 0.5);
  animation: tech-pulse-glow 2s infinite alternate;
}

.tech-stream-tag {
  position: absolute;
  bottom: 10px;
  left: 10px;
  background: rgba(0, 0, 0, 0.6);
  backdrop-filter: blur(8px);
  padding: 3px 8px;
  border-radius: 6px;
  font-size: 11px;
  font-weight: 600;
  color: #ffffff;
}

.tech-stream-indicators {
  position: absolute;
  top: 10px;
  right: 10px;
  display: flex;
  gap: 6px;
}

.tech-ind-dot {
  font-size: 9px;
  font-weight: 800;
  padding: 2px 6px;
  border-radius: 4px;
  background: rgba(16, 185, 129, 0.25);
  color: #10b981;
  border: 1px solid rgba(16, 185, 129, 0.4);
}

.tech-video-controls-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-top: 10px;
}

/* Coding Questions Layout (Section 10) */
.tech-coding-layout {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.tech-problem-card {
  background: rgba(22, 19, 43, 0.8);
  border: 1.5px solid rgba(168, 85, 247, 0.25);
  border-radius: 16px;
  padding: 16px;
}

html[data-theme="light"] .tech-problem-card,
body.light-theme .tech-problem-card {
  background: #ffffff;
  border: 1.5px solid rgba(226, 232, 240, 1);
}

.tech-problem-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}

.tech-problem-title {
  font-size: 17px;
  font-weight: 800;
  color: #f8fafc;
  margin: 0;
}

html[data-theme="light"] .tech-problem-title,
body.light-theme .tech-problem-title {
  color: #0f172a;
}

.tech-problem-diff {
  font-size: 11px;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 6px;
  background: rgba(16, 185, 129, 0.15);
  color: #10b981;
}

.tech-problem-body {
  font-size: 13.5px;
  line-height: 1.5;
  color: #cbd5e1;
}

html[data-theme="light"] .tech-problem-body,
body.light-theme .tech-problem-body {
  color: #334155;
}

.tech-problem-sec {
  margin-top: 10px;
}

.tech-sec-title {
  display: block;
  font-size: 12px;
  font-weight: 700;
  color: #f59e0b;
  margin-bottom: 2px;
}

.tech-code-snippet {
  background: #0f0d1e;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 8px;
  padding: 10px 12px;
  font-family: 'JetBrains Mono', Consolas, monospace;
  font-size: 12.5px;
  color: #38bdf8;
  margin: 4px 0;
  white-space: pre-wrap;
}

html[data-theme="light"] .tech-code-snippet,
body.light-theme .tech-code-snippet {
  background: #f1f5f9;
  border-color: #cbd5e1;
  color: #0369a1;
}

/* Code Editor & Test Runner */
.tech-editor-card {
  background: #141226;
  border: 1.5px solid rgba(168, 85, 247, 0.3);
  border-radius: 16px;
  overflow: hidden;
}

html[data-theme="light"] .tech-editor-card,
body.light-theme .tech-editor-card {
  background: #1e1e24;
}

.tech-editor-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 14px;
  background: rgba(0, 0, 0, 0.3);
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.tech-editor-lang-wrap {
  display: flex;
  align-items: center;
  gap: 8px;
}

.tech-lang-label {
  font-size: 12px;
  font-weight: 700;
  color: #94a3b8;
}

.tech-lang-select {
  background: #25223d;
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 6px;
  padding: 4px 10px;
  font-size: 12px;
  font-weight: 600;
  outline: none;
}

.tech-editor-reset-btn {
  background: none;
  border: none;
  color: #94a3b8;
  font-size: 11.5px;
  cursor: pointer;
  transition: color 0.2s;
}
.tech-editor-reset-btn:hover {
  color: #ff4081;
}

.tech-editor-wrap {
  display: flex;
  position: relative;
  background: #0f0d1e;
  min-height: 220px;
}

.tech-editor-gutter {
  width: 36px;
  padding: 12px 6px;
  background: #0a0815;
  color: #64748b;
  font-family: 'JetBrains Mono', Consolas, monospace;
  font-size: 12.5px;
  line-height: 20px;
  text-align: right;
  user-select: none;
  border-right: 1px solid rgba(255, 255, 255, 0.06);
}

.tech-code-textarea {
  flex: 1;
  padding: 12px 14px;
  background: transparent;
  border: none;
  color: #f8fafc;
  font-family: 'JetBrains Mono', Consolas, monospace;
  font-size: 13px;
  line-height: 20px;
  outline: none;
  resize: vertical;
  white-space: pre;
  tab-size: 4;
}

.tech-test-drawer {
  background: #0d0b1a;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
  padding: 12px 14px;
}

.tech-test-tabs {
  display: flex;
  gap: 8px;
  margin-bottom: 10px;
}

.tech-test-tab {
  padding: 4px 10px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 6px;
  font-size: 11.5px;
  font-weight: 600;
  color: #94a3b8;
  cursor: pointer;
}

.tech-test-tab.tech-test-tab--active {
  background: rgba(16, 185, 129, 0.2);
  border-color: #10b981;
  color: #10b981;
}

.tech-editor-actions {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 10px;
  padding: 12px 14px;
  background: #141226;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

.tech-btn-run {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: #25223d;
  color: #ffffff;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 10px;
  padding: 10px 16px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s;
}

.tech-btn-run:hover {
  background: #322d52;
  border-color: #10b981;
  color: #10b981;
}

/* Immediate Feedback Card (Section 13) */
.tech-feedback-card {
  margin-top: 16px;
  background: rgba(22, 19, 43, 0.95);
  border: 1.5px solid rgba(255, 64, 129, 0.35);
  border-radius: 18px;
  padding: 16px;
  box-shadow: 0 8px 30px rgba(0, 0, 0, 0.35);
  animation: tech-slide-up 0.3s cubic-bezier(0.16, 1, 0.3, 1);
}

html[data-theme="light"] .tech-feedback-card,
body.light-theme .tech-feedback-card {
  background: #ffffff;
  border: 1.5px solid rgba(255, 64, 129, 0.35);
  box-shadow: 0 8px 30px rgba(255, 64, 129, 0.12);
}

@keyframes tech-slide-up {
  from { opacity: 0; transform: translateY(12px); }
  to { opacity: 1; transform: translateY(0); }
}

.tech-feedback-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 12px;
}

.tech-feedback-score-pill {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(16, 185, 129, 0.15);
  border: 1px solid rgba(16, 185, 129, 0.35);
  padding: 4px 12px;
  border-radius: 20px;
}

.tech-fb-score-label {
  font-size: 12px;
  color: #94a3b8;
}

.tech-fb-score-val {
  font-size: 14px;
  font-weight: 800;
  color: #10b981;
}

.tech-fb-auto-advance {
  font-size: 12px;
  color: #ff4081;
  font-weight: 600;
}

.tech-fb-sections {
  display: flex;
  flex-direction: column;
  gap: 10px;
  margin-bottom: 14px;
}

.tech-fb-sec-title {
  font-size: 12px;
  font-weight: 700;
  margin-bottom: 4px;
  display: block;
}

.tech-fb-sec--well .tech-fb-sec-title { color: #10b981; }
.tech-fb-sec--improve .tech-fb-sec-title { color: #f59e0b; }
.tech-fb-sec--approach .tech-fb-sec-title { color: #ff4081; }

.tech-fb-list {
  margin: 0;
  padding-left: 18px;
  font-size: 12.5px;
  color: #cbd5e1;
  line-height: 1.45;
}

html[data-theme="light"] .tech-fb-list,
body.light-theme .tech-fb-list {
  color: #334155;
}

.tech-fb-approach-text {
  margin: 0;
  font-size: 12.5px;
  color: #e2e8f0;
  font-style: italic;
  line-height: 1.45;
}

html[data-theme="light"] .tech-fb-approach-text,
body.light-theme .tech-fb-approach-text {
  color: #1e293b;
}

/* Topic-Wise Performance Grid in Report (Section 15) */
.tech-topic-metrics-grid {
  display: grid;
  grid-template-columns: 1fr;
  gap: 10px;
}

@media (min-width: 640px) {
  .tech-topic-metrics-grid {
    grid-template-columns: 1fr 1fr;
  }
}

.tech-topic-rep-item {
  display: flex;
  flex-direction: column;
  gap: 6px;
  padding: 12px 14px;
  background: rgba(18, 15, 38, 0.6);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
}

html[data-theme="light"] .tech-topic-rep-item,
body.light-theme .tech-topic-rep-item {
  background: #f8fafc;
  border-color: rgba(226, 232, 240, 1);
}

.tech-topic-rep-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
}

.tech-topic-rep-name {
  font-size: 13.5px;
  font-weight: 700;
  color: #f8fafc;
}

html[data-theme="light"] .tech-topic-rep-name,
body.light-theme .tech-topic-rep-name {
  color: #0f172a;
}

.tech-topic-rep-val {
  font-size: 13.5px;
  font-weight: 800;
  color: #f59e0b;
}

.tech-topic-rep-status {
  font-size: 10.5px;
  font-weight: 700;
  padding: 2px 6px;
  border-radius: 4px;
}
.tech-topic-rep-status--proficient { background: rgba(16, 185, 129, 0.15); color: #10b981; }
.tech-topic-rep-status--competent { background: rgba(245, 166, 35, 0.15); color: #f59e0b; }
.tech-topic-rep-status--needs { background: rgba(244, 63, 94, 0.15); color: #f43f5e; }
.tech-topic-rep-status--sparse { background: rgba(148, 163, 184, 0.15); color: #94a3b8; }

.tech-rec-topics-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.tech-rec-pill {
  padding: 6px 12px;
  background: rgba(168, 85, 247, 0.12);
  border: 1px solid rgba(168, 85, 247, 0.3);
  border-radius: 20px;
  font-size: 12.5px;
  font-weight: 600;
  color: #c084fc;
}

.tech-tips-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.tech-tip-card {
  padding: 10px 14px;
  background: rgba(245, 166, 35, 0.08);
  border-left: 3px solid #f5a623;
  border-radius: 0 10px 10px 0;
  font-size: 13px;
  color: #f1f5f9;
  line-height: 1.45;
}

html[data-theme="light"] .tech-tip-card,
body.light-theme .tech-tip-card {
  background: #fffbeb;
  color: #334155;
}

/* Question Review Accordion in Report */
.tech-questions-accordion {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.tech-q-review-item {
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 12px;
  overflow: hidden;
  background: rgba(18, 15, 38, 0.5);
}

html[data-theme="light"] .tech-q-review-item,
body.light-theme .tech-q-review-item {
  background: #f8fafc;
  border-color: rgba(226, 232, 240, 1);
}

.tech-q-review-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 12px 14px;
  cursor: pointer;
}

.tech-q-review-title {
  font-size: 13.5px;
  font-weight: 700;
  color: #f8fafc;
  display: flex;
  align-items: center;
  gap: 8px;
}

html[data-theme="light"] .tech-q-review-title,
body.light-theme .tech-q-review-title {
  color: #0f172a;
}

.tech-q-review-score {
  font-size: 12.5px;
  font-weight: 800;
  color: #10b981;
}

.tech-q-review-body {
  padding: 12px 14px;
  border-top: 1px solid rgba(255, 255, 255, 0.06);
  font-size: 13px;
  line-height: 1.5;
  color: #cbd5e1;
}

html[data-theme="light"] .tech-q-review-body,
body.light-theme .tech-q-review-body {
  border-top-color: rgba(226, 232, 240, 1);
  color: #475569;
}
'''

with open("style.css", "a", encoding="utf-8") as f:
    f.write(css_content)

print("Appended technical interview styling to style.css!")
