import os
import sys

with open("style.css", "r", encoding="utf-8") as f:
    css_content = f.read()

target_marker = "/* ==========================================================================\n   PREPRISE AI RESUME ANALYSIS REPORT STYLES"
idx = css_content.find("PREPRISE AI RESUME ANALYSIS REPORT STYLES")

if idx == -1:
    print("ERROR: Marker not found in style.css!")
    sys.exit(1)

# Find start of comment
comment_start = css_content.rfind("/*", 0, idx)
base_css = css_content[:comment_start].rstrip()

new_styles = """
/* ==========================================================================
   PREPRISE AI RESUME ANALYSIS REPORT STYLES (MOBILE PHONE OPTIMIZED)
   ========================================================================== */

/* Universal Mobile Constraints for Resume Container */
.resume-container {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  padding: 0 12px !important;
  overflow-x: hidden !important;
}

.basic-score-card,
#view-basic-score .resume-card {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  padding: 16px 12px !important;
  overflow-x: hidden !important;
}

#basic-analysis-results {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  overflow-x: hidden !important;
}

.resume-report-wrapper {
  display: flex !important;
  flex-direction: column !important;
  gap: 16px !important;
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  overflow-x: hidden !important;
  animation: fadeInReport 0.4s ease forwards;
}

@keyframes fadeInReport {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}

.resume-dropzone--dragover {
  border-color: #ff2a6d !important;
  background: rgba(255, 42, 109, 0.08) !important;
  transform: scale(1.01);
}

/* Header */
.resume-report-header {
  display: flex !important;
  flex-direction: column !important;
  align-items: stretch !important;
  gap: 12px !important;
  width: 100% !important;
  box-sizing: border-box !important;
  padding-bottom: 14px !important;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
}

.report-header-left {
  width: 100% !important;
  box-sizing: border-box !important;
}

.report-badge {
  display: inline-block;
  font-size: 10.5px;
  font-weight: 800;
  letter-spacing: 0.8px;
  text-transform: uppercase;
  color: #ff4081;
  background: rgba(255, 64, 129, 0.12);
  border: 1px solid rgba(255, 64, 129, 0.3);
  padding: 3px 9px;
  border-radius: 999px;
  margin-bottom: 6px;
}

.report-title {
  font-size: 19px !important;
  font-weight: 800 !important;
  color: #ffffff !important;
  margin: 0 0 8px 0 !important;
  letter-spacing: -0.02em;
  line-height: 1.3 !important;
}

.report-meta-tags {
  display: flex !important;
  flex-wrap: wrap !important;
  gap: 6px !important;
  width: 100% !important;
}

.report-meta-chip {
  display: inline-flex !important;
  align-items: center !important;
  gap: 5px !important;
  font-size: 11.5px !important;
  color: #94a3b8 !important;
  background: rgba(255, 255, 255, 0.05) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  padding: 4px 8px !important;
  border-radius: 6px !important;
  box-sizing: border-box !important;
  max-width: 100% !important;
  word-break: break-all !important;
}

.report-meta-chip.role-chip {
  background: rgba(56, 189, 248, 0.1) !important;
  border-color: rgba(56, 189, 248, 0.25) !important;
  color: #38bdf8 !important;
}

.report-header-right {
  width: 100% !important;
}

.btn-reupload-ghost {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 6px !important;
  width: 100% !important;
  background: rgba(255, 255, 255, 0.06) !important;
  border: 1px solid rgba(255, 255, 255, 0.15) !important;
  color: #cbd5e1 !important;
  padding: 8px 14px !important;
  border-radius: 8px !important;
  font-size: 12.5px !important;
  font-weight: 600 !important;
  cursor: pointer;
  transition: all 0.2s ease;
  box-sizing: border-box !important;
}

.btn-reupload-ghost:hover {
  background: rgba(255, 255, 255, 0.12) !important;
  color: #ffffff !important;
}

/* ==========================================================================
   SCREENSHOT 1 FIX: HERO SCORE & AI SUMMARY (STACKED VERTICALLY WITHIN PHONE)
   ========================================================================== */
.resume-report-hero-card {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  padding: 18px 14px !important;
  gap: 16px !important;
  background: linear-gradient(145deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.85) 100%) !important;
  border: 1px solid rgba(255, 255, 255, 0.12) !important;
  border-radius: 16px !important;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.25) !important;
  overflow: hidden !important;
}

.hero-gauge-col {
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  justify-content: center !important;
  width: 100% !important;
  box-sizing: border-box !important;
  border-right: none !important;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08) !important;
  padding-right: 0 !important;
  padding-bottom: 14px !important;
}

.hero-circular-gauge {
  width: 110px !important;
  height: 110px !important;
  position: relative !important;
  margin-bottom: 8px !important;
}

.gauge-center-content {
  position: absolute !important;
  top: 50% !important;
  left: 50% !important;
  transform: translate(-50%, -50%) !important;
  display: flex !important;
  flex-direction: column !important;
  align-items: center !important;
  line-height: 1 !important;
}

.gauge-score-num {
  font-size: 30px !important;
  font-weight: 800 !important;
  letter-spacing: -0.02em;
}

.gauge-score-sub {
  font-size: 10.5px !important;
  color: #94a3b8 !important;
  font-weight: 600 !important;
  margin-top: 2px !important;
}

.report-grade-pill {
  font-size: 11.5px !important;
  font-weight: 700 !important;
  padding: 3px 12px !important;
  border-radius: 999px !important;
  border: 1px solid transparent !important;
  margin-bottom: 4px !important;
}

.gauge-caption {
  font-size: 11.5px !important;
  color: #94a3b8 !important;
  font-weight: 500 !important;
}

/* Hero Details */
.hero-details-col {
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.role-match-meter-wrap {
  display: flex !important;
  flex-direction: column !important;
  gap: 5px !important;
  width: 100% !important;
}

.meter-labels {
  display: flex !important;
  justify-content: space-between !important;
  align-items: center !important;
  font-size: 12.5px !important;
  width: 100% !important;
}

.meter-title {
  display: inline-flex !important;
  align-items: center !important;
  gap: 5px !important;
  color: #cbd5e1 !important;
}

.meter-val {
  font-weight: 700 !important;
}

.report-meter-track {
  width: 100% !important;
  height: 7px !important;
  background: rgba(255, 255, 255, 0.08) !important;
  border-radius: 999px !important;
  overflow: hidden !important;
}

.report-meter-bar {
  height: 100% !important;
  background: linear-gradient(90deg, #ff5722 0%, #ff4081 50%, #9c27b0 100%) !important;
  border-radius: 999px !important;
  transition: width 0.6s cubic-bezier(0.16, 1, 0.3, 1) !important;
}

.contact-signals-row {
  display: grid !important;
  grid-template-columns: 1fr 1fr !important;
  gap: 6px !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.contact-signal {
  display: flex !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 4px !important;
  font-size: 11px !important;
  font-weight: 600 !important;
  padding: 5px 6px !important;
  border-radius: 6px !important;
  box-sizing: border-box !important;
  width: 100% !important;
  white-space: nowrap !important;
  text-overflow: ellipsis !important;
  overflow: hidden !important;
}

.contact-signal.signal--valid {
  background: rgba(16, 185, 129, 0.12) !important;
  color: #10b981 !important;
  border: 1px solid rgba(16, 185, 129, 0.25) !important;
}

.contact-signal.signal--missing {
  background: rgba(239, 68, 68, 0.1) !important;
  color: #f87171 !important;
  border: 1px solid rgba(239, 68, 68, 0.2) !important;
}

.report-verdict-box {
  display: flex !important;
  align-items: flex-start !important;
  gap: 10px !important;
  background: rgba(255, 255, 255, 0.03) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-left: 3px solid #ff4081 !important;
  border-radius: 10px !important;
  padding: 10px 12px !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.verdict-icon {
  color: #ff4081 !important;
  font-size: 16px !important;
  line-height: 1 !important;
  margin-top: 1px !important;
  flex-shrink: 0 !important;
}

.verdict-body {
  width: 100% !important;
  box-sizing: border-box !important;
}

.verdict-heading {
  font-size: 11px !important;
  font-weight: 700 !important;
  text-transform: uppercase !important;
  letter-spacing: 0.5px !important;
  color: #ff4081 !important;
  margin-bottom: 3px !important;
}

.verdict-text {
  font-size: 12px !important;
  color: #cbd5e1 !important;
  line-height: 1.5 !important;
  margin: 0 !important;
  word-break: break-word !important;
}

/* 4 Pillars Grid (2x2 Compact Mobile Grid) */
.pillars-section-title {
  display: flex !important;
  align-items: center !important;
  gap: 7px !important;
  font-size: 13.5px !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  width: 100% !important;
}

.pillars-grid {
  display: grid !important;
  grid-template-columns: 1fr 1fr !important;
  gap: 8px !important;
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
}

.pillar-card {
  background: rgba(30, 41, 59, 0.5) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-radius: 12px !important;
  padding: 12px 10px !important;
  display: flex !important;
  flex-direction: column !important;
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  overflow: hidden !important;
}

.pillar-header {
  display: flex !important;
  justify-content: space-between !important;
  align-items: center !important;
  margin-bottom: 8px !important;
  width: 100% !important;
}

.pillar-icon {
  font-size: 18px !important;
}

.pillar-score-badge {
  font-size: 11.5px !important;
  font-weight: 800 !important;
  padding: 2px 6px !important;
  border-radius: 5px !important;
}

.pillar-name {
  font-size: 12.5px !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  margin: 0 0 3px 0 !important;
  line-height: 1.25 !important;
}

.pillar-rating {
  font-size: 11px !important;
  font-weight: 600 !important;
  color: #38bdf8 !important;
  margin: 0 0 5px 0 !important;
}

.pillar-detail {
  font-size: 10.5px !important;
  color: #94a3b8 !important;
  line-height: 1.35 !important;
  margin-top: auto !important;
}

/* ==========================================================================
   SCREENSHOT 2 FIX: KEYWORDS CARD (STACKED SECTIONS, ZERO HORIZONTAL OVERFLOW)
   ========================================================================== */
.role-keywords-card {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  padding: 16px 14px !important;
  background: rgba(30, 41, 59, 0.5) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-radius: 14px !important;
  overflow: hidden !important;
}

.card-section-header {
  display: flex !important;
  align-items: center !important;
  gap: 8px !important;
  margin-bottom: 12px !important;
  width: 100% !important;
}

.card-section-header h4 {
  font-size: 14px !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  margin: 0 !important;
  line-height: 1.3 !important;
}

.keywords-columns {
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.kw-col {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  background: rgba(15, 23, 42, 0.4) !important;
  border: 1px solid rgba(255, 255, 255, 0.06) !important;
  border-radius: 10px !important;
  padding: 12px !important;
}

.kw-col-label {
  font-size: 12px !important;
  font-weight: 700 !important;
  margin-bottom: 8px !important;
}

.kw-label--matched {
  color: #10b981 !important;
}

.kw-label--missing {
  color: #f59e0b !important;
}

.kw-chips-wrap {
  display: flex !important;
  flex-wrap: wrap !important;
  gap: 6px !important;
  width: 100% !important;
}

.kw-chip {
  font-size: 11px !important;
  font-weight: 600 !important;
  padding: 4px 8px !important;
  border-radius: 6px !important;
  box-sizing: border-box !important;
  max-width: 100% !important;
  word-break: break-word !important;
}

.kw-chip--matched {
  background: rgba(16, 185, 129, 0.12) !important;
  color: #10b981 !important;
  border: 1px solid rgba(16, 185, 129, 0.25) !important;
}

.kw-chip--missing {
  background: rgba(245, 158, 11, 0.12) !important;
  color: #f59e0b !important;
  border: 1px solid rgba(245, 158, 11, 0.25) !important;
}

.kw-empty-msg {
  font-size: 11.5px !important;
  color: #94a3b8 !important;
  font-style: italic !important;
}

/* Skills Cloud Card */
.skills-cloud-card {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  padding: 16px 14px !important;
  background: rgba(30, 41, 59, 0.5) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-radius: 14px !important;
  overflow: hidden !important;
}

.skills-category-groups {
  display: flex !important;
  flex-direction: column !important;
  gap: 10px !important;
  width: 100% !important;
}

.skill-cat-row {
  display: flex !important;
  flex-direction: column !important;
  align-items: flex-start !important;
  gap: 6px !important;
  width: 100% !important;
}

.skill-cat-label {
  font-size: 11.5px !important;
  font-weight: 700 !important;
  color: #94a3b8 !important;
}

.skill-chips-row {
  display: flex !important;
  flex-wrap: wrap !important;
  gap: 5px !important;
  width: 100% !important;
}

.tech-chip {
  font-size: 11px !important;
  font-weight: 600 !important;
  padding: 3px 8px !important;
  border-radius: 6px !important;
  background: rgba(255, 255, 255, 0.06) !important;
  border: 1px solid rgba(255, 255, 255, 0.1) !important;
  color: #ffffff !important;
  box-sizing: border-box !important;
  max-width: 100% !important;
  word-break: break-word !important;
}

.tech-chip--lang {
  background: rgba(56, 189, 248, 0.12) !important;
  color: #38bdf8 !important;
  border-color: rgba(56, 189, 248, 0.25) !important;
}

.tech-chip--fw {
  background: rgba(168, 85, 247, 0.12) !important;
  color: #c084fc !important;
  border-color: rgba(168, 85, 247, 0.25) !important;
}

.tech-chip--db {
  background: rgba(245, 158, 11, 0.12) !important;
  color: #fbbf24 !important;
  border-color: rgba(245, 158, 11, 0.25) !important;
}

.tech-chip--tool {
  background: rgba(16, 185, 129, 0.12) !important;
  color: #34d399 !important;
  border-color: rgba(16, 185, 129, 0.25) !important;
}

/* ==========================================================================
   SCREENSHOT 3 FIX: DETECTED ENGINEERING PROJECTS (CLEAN WRAPPING WITHIN PHONE)
   ========================================================================== */
.projects-showcase-card {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  padding: 16px 14px !important;
  background: rgba(30, 41, 59, 0.5) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-radius: 14px !important;
  overflow: hidden !important;
}

.projects-list-grid {
  display: flex !important;
  flex-direction: column !important;
  gap: 10px !important;
  width: 100% !important;
  box-sizing: border-box !important;
}

.project-mini-card {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  background: rgba(15, 23, 42, 0.5) !important;
  border: 1px solid rgba(255, 255, 255, 0.06) !important;
  border-radius: 10px !important;
  padding: 12px 10px !important;
  word-break: break-word !important;
  overflow: hidden !important;
}

.project-mini-name {
  font-size: 13px !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  margin-bottom: 5px !important;
  line-height: 1.3 !important;
  word-break: break-word !important;
}

.project-mini-desc {
  font-size: 11.5px !important;
  color: #94a3b8 !important;
  line-height: 1.45 !important;
  margin: 0 0 8px 0 !important;
  word-break: break-word !important;
}

.project-mini-tags {
  display: flex !important;
  flex-wrap: wrap !important;
  gap: 4px !important;
  width: 100% !important;
}

.mini-tag {
  font-size: 10.5px !important;
  font-weight: 600 !important;
  padding: 2px 6px !important;
  border-radius: 4px !important;
  background: rgba(255, 255, 255, 0.05) !important;
  color: #cbd5e1 !important;
}

/* ==========================================================================
   SCREENSHOT 4 FIX: KEY STRENGTHS & ACTIONABLE FIXES (STACKED 100% WIDTH)
   ========================================================================== */
.insights-dual-grid {
  display: flex !important;
  flex-direction: column !important;
  gap: 12px !important;
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
}

.insights-card {
  width: 100% !important;
  max-width: 100% !important;
  box-sizing: border-box !important;
  background: rgba(30, 41, 59, 0.5) !important;
  border: 1px solid rgba(255, 255, 255, 0.08) !important;
  border-radius: 14px !important;
  padding: 16px 14px !important;
  overflow: hidden !important;
}

.strengths-card {
  border-top: 3px solid #10b981 !important;
}

.fixes-card {
  border-top: 3px solid #f59e0b !important;
}

.insights-card-header {
  display: flex !important;
  align-items: center !important;
  gap: 8px !important;
  margin-bottom: 12px !important;
  width: 100% !important;
}

.insights-card-header h4 {
  font-size: 14px !important;
  font-weight: 700 !important;
  color: #ffffff !important;
  margin: 0 !important;
}

.insights-list {
  list-style: none !important;
  padding: 0 !important;
  margin: 0 !important;
  display: flex !important;
  flex-direction: column !important;
  gap: 9px !important;
  width: 100% !important;
}

.insight-item {
  display: flex !important;
  align-items: flex-start !important;
  gap: 8px !important;
  font-size: 12px !important;
  line-height: 1.45 !important;
  color: #cbd5e1 !important;
  word-break: break-word !important;
}

.insight-dot {
  font-weight: 800 !important;
  font-size: 11px !important;
  width: 17px !important;
  height: 17px !important;
  border-radius: 50% !important;
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  flex-shrink: 0 !important;
  margin-top: 2px !important;
}

.insight-dot.green {
  background: rgba(16, 185, 129, 0.15) !important;
  color: #10b981 !important;
}

.insight-dot.amber {
  background: rgba(245, 158, 11, 0.15) !important;
  color: #f59e0b !important;
}

/* Action Footer */
.report-actions-footer {
  display: flex !important;
  flex-direction: column !important;
  gap: 10px !important;
  width: 100% !important;
  box-sizing: border-box !important;
  padding-top: 6px !important;
}

.btn-report-reset {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 8px !important;
  background: rgba(255, 255, 255, 0.08) !important;
  border: 1px solid rgba(255, 255, 255, 0.18) !important;
  color: #ffffff !important;
  padding: 12px 16px !important;
  border-radius: 10px !important;
  font-size: 13.5px !important;
  font-weight: 600 !important;
  cursor: pointer;
  transition: all 0.2s ease;
  width: 100% !important;
  box-sizing: border-box !important;
  text-align: center !important;
}

.btn-report-reset:hover {
  background: rgba(255, 255, 255, 0.14) !important;
}

.btn-report-interview {
  display: inline-flex !important;
  align-items: center !important;
  justify-content: center !important;
  gap: 8px !important;
  background: linear-gradient(135deg, #ff5722 0%, #ff4081 50%, #9c27b0 100%) !important;
  border: none !important;
  color: #ffffff !important;
  padding: 12px 16px !important;
  border-radius: 10px !important;
  font-size: 13.5px !important;
  font-weight: 700 !important;
  cursor: pointer;
  box-shadow: 0 4px 18px rgba(255, 64, 129, 0.35) !important;
  transition: all 0.25s ease;
  width: 100% !important;
  box-sizing: border-box !important;
  text-align: center !important;
}

.btn-report-interview:hover {
  opacity: 0.95;
  transform: translateY(-2px);
  box-shadow: 0 6px 24px rgba(255, 64, 129, 0.5);
}

/* ==========================================================================
   LIGHT MODE OVERRIDES FOR PHONE ALIGNMENT
   ========================================================================== */

html[data-theme="light"] .resume-report-header,
body.light-theme .resume-report-header {
  border-bottom-color: rgba(226, 232, 240, 1) !important;
}

html[data-theme="light"] .report-title,
body.light-theme .report-title {
  color: #0f172a !important;
}

html[data-theme="light"] .report-meta-chip,
body.light-theme .report-meta-chip {
  background: #f1f5f9 !important;
  border-color: #e2e8f0 !important;
  color: #475569 !important;
}

html[data-theme="light"] .btn-reupload-ghost,
body.light-theme .btn-reupload-ghost {
  background: #f1f5f9 !important;
  border-color: #cbd5e1 !important;
  color: #334155 !important;
}

html[data-theme="light"] .btn-reupload-ghost:hover,
body.light-theme .btn-reupload-ghost:hover {
  background: #e2e8f0 !important;
  color: #0f172a !important;
}

html[data-theme="light"] .resume-report-hero-card,
body.light-theme .resume-report-hero-card {
  background: #ffffff !important;
  border-color: #e2e8f0 !important;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.05) !important;
}

html[data-theme="light"] .hero-gauge-col,
body.light-theme .hero-gauge-col {
  border-bottom-color: #f1f5f9 !important;
}

html[data-theme="light"] .meter-title,
body.light-theme .meter-title {
  color: #334155 !important;
}

html[data-theme="light"] .report-meter-track,
body.light-theme .report-meter-track {
  background: #e2e8f0 !important;
}

html[data-theme="light"] .report-verdict-box,
body.light-theme .report-verdict-box {
  background: #f8fafc !important;
  border-color: #e2e8f0 !important;
  border-left-color: #ff4081 !important;
}

html[data-theme="light"] .verdict-text,
body.light-theme .verdict-text {
  color: #334155 !important;
}

html[data-theme="light"] .pillars-section-title,
body.light-theme .pillars-section-title,
html[data-theme="light"] .pillar-name,
body.light-theme .pillar-name,
html[data-theme="light"] .card-section-header h4,
body.light-theme .card-section-header h4,
html[data-theme="light"] .project-mini-name,
body.light-theme .project-mini-name,
html[data-theme="light"] .insights-card-header h4,
body.light-theme .insights-card-header h4 {
  color: #0f172a !important;
}

html[data-theme="light"] .pillar-card,
body.light-theme .pillar-card,
html[data-theme="light"] .role-keywords-card,
body.light-theme .role-keywords-card,
html[data-theme="light"] .skills-cloud-card,
body.light-theme .skills-cloud-card,
html[data-theme="light"] .projects-showcase-card,
body.light-theme .projects-showcase-card,
html[data-theme="light"] .insights-card,
body.light-theme .insights-card {
  background: #ffffff !important;
  border-color: #e2e8f0 !important;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03) !important;
}

html[data-theme="light"] .pillar-detail,
body.light-theme .pillar-detail,
html[data-theme="light"] .project-mini-desc,
body.light-theme .project-mini-desc,
html[data-theme="light"] .insight-item,
body.light-theme .insight-item,
html[data-theme="light"] .skill-cat-label,
body.light-theme .skill-cat-label {
  color: #475569 !important;
}

html[data-theme="light"] .kw-col,
body.light-theme .kw-col,
html[data-theme="light"] .project-mini-card,
body.light-theme .project-mini-card {
  background: #f8fafc !important;
  border-color: #e2e8f0 !important;
}

html[data-theme="light"] .tech-chip,
body.light-theme .tech-chip {
  background: #f1f5f9 !important;
  border-color: #cbd5e1 !important;
  color: #1e293b !important;
}

html[data-theme="light"] .mini-tag,
body.light-theme .mini-tag {
  background: #e2e8f0 !important;
  color: #475569 !important;
}

html[data-theme="light"] .btn-report-reset,
body.light-theme .btn-report-reset {
  background: #f1f5f9 !important;
  border-color: #cbd5e1 !important;
  color: #1e293b !important;
}

html[data-theme="light"] .btn-report-reset:hover,
body.light-theme .btn-report-reset:hover {
  background: #e2e8f0 !important;
}
"""

with open("style.css", "w", encoding="utf-8") as f:
    f.write(base_css + "\n\n" + new_styles)

print("SUCCESS: style.css updated with phone-optimized mobile layout!")
