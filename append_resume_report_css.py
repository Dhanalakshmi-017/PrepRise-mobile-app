import sys

css_rules = """
/* ==========================================================================
   PREPRISE AI RESUME ANALYSIS REPORT STYLES
   ========================================================================== */

.resume-report-wrapper {
  display: flex;
  flex-direction: column;
  gap: 24px;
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
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  padding-bottom: 18px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.report-badge {
  display: inline-block;
  font-size: 11px;
  font-weight: 800;
  letter-spacing: 1px;
  text-transform: uppercase;
  color: #ff4081;
  background: rgba(255, 64, 129, 0.12);
  border: 1px solid rgba(255, 64, 129, 0.3);
  padding: 4px 10px;
  border-radius: 999px;
  margin-bottom: 8px;
}

.report-title {
  font-size: 22px;
  font-weight: 800;
  color: #ffffff;
  margin: 0 0 10px 0;
  letter-spacing: -0.02em;
}

.report-meta-tags {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 10px;
}

.report-meta-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 12.5px;
  color: #94a3b8;
  background: rgba(255, 255, 255, 0.05);
  border: 1px solid rgba(255, 255, 255, 0.08);
  padding: 4px 12px;
  border-radius: 8px;
}

.report-meta-chip.role-chip {
  background: rgba(56, 189, 248, 0.1);
  border-color: rgba(56, 189, 248, 0.25);
  color: #38bdf8;
}

.btn-reupload-ghost {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.15);
  color: #cbd5e1;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-reupload-ghost:hover {
  background: rgba(255, 255, 255, 0.12);
  color: #ffffff;
  transform: translateY(-1px);
}

/* Hero Score Card */
.resume-report-hero-card {
  display: grid;
  grid-template-columns: 200px 1fr;
  gap: 24px;
  background: linear-gradient(145deg, rgba(30, 41, 59, 0.7) 0%, rgba(15, 23, 42, 0.85) 100%);
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-radius: 18px;
  padding: 24px;
  box-shadow: 0 10px 30px rgba(0, 0, 0, 0.25);
}

@media (max-width: 640px) {
  .resume-report-hero-card {
    grid-template-columns: 1fr;
    text-align: center;
  }
}

.hero-gauge-col {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  border-right: 1px solid rgba(255, 255, 255, 0.08);
  padding-right: 20px;
}

@media (max-width: 640px) {
  .hero-gauge-col {
    border-right: none;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
    padding-right: 0;
    padding-bottom: 20px;
  }
}

.hero-circular-gauge {
  width: 125px;
  height: 125px;
  position: relative;
  margin-bottom: 12px;
}

.gauge-center-content {
  position: absolute;
  top: 50%;
  left: 50%;
  transform: translate(-50%, -50%);
  display: flex;
  flex-direction: column;
  align-items: center;
  line-height: 1;
}

.gauge-score-num {
  font-size: 34px;
  font-weight: 800;
  letter-spacing: -0.02em;
}

.gauge-score-sub {
  font-size: 11px;
  color: #94a3b8;
  font-weight: 600;
  margin-top: 2px;
}

.report-grade-pill {
  font-size: 12px;
  font-weight: 700;
  padding: 4px 12px;
  border-radius: 999px;
  border: 1px solid transparent;
  margin-bottom: 6px;
}

.gauge-caption {
  font-size: 12px;
  color: #94a3b8;
  font-weight: 500;
}

/* Hero Details */
.hero-details-col {
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 16px;
}

.role-match-meter-wrap {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.meter-labels {
  display: flex;
  justify-content: space-between;
  align-items: center;
  font-size: 13.5px;
}

.meter-title {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  color: #cbd5e1;
}

.meter-val {
  font-weight: 700;
}

.report-meter-track {
  width: 100%;
  height: 8px;
  background: rgba(255, 255, 255, 0.08);
  border-radius: 999px;
  overflow: hidden;
}

.report-meter-bar {
  height: 100%;
  background: linear-gradient(90deg, #ff5722 0%, #ff4081 50%, #9c27b0 100%);
  border-radius: 999px;
  transition: width 0.6s cubic-bezier(0.16, 1, 0.3, 1);
}

.contact-signals-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.contact-signal {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 6px;
}

.contact-signal.signal--valid {
  background: rgba(16, 185, 129, 0.12);
  color: #10b981;
  border: 1px solid rgba(16, 185, 129, 0.25);
}

.contact-signal.signal--missing {
  background: rgba(239, 68, 68, 0.1);
  color: #f87171;
  border: 1px solid rgba(239, 68, 68, 0.2);
}

.report-verdict-box {
  display: flex;
  align-items: flex-start;
  gap: 12px;
  background: rgba(255, 255, 255, 0.03);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-left: 3px solid #ff4081;
  border-radius: 10px;
  padding: 12px 16px;
}

.verdict-icon {
  color: #ff4081;
  font-size: 18px;
  line-height: 1;
  margin-top: 2px;
}

.verdict-heading {
  font-size: 12px;
  font-weight: 700;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  color: #ff4081;
  margin-bottom: 4px;
}

.verdict-text {
  font-size: 13px;
  color: #cbd5e1;
  line-height: 1.55;
  margin: 0;
}

/* 4 Pillars Grid */
.pillars-section-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 15px;
  font-weight: 700;
  color: #ffffff;
}

.pillars-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
}

.pillar-card {
  background: rgba(30, 41, 59, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 14px;
  padding: 18px;
  display: flex;
  flex-direction: column;
  transition: transform 0.2s ease, border-color 0.2s ease;
}

.pillar-card:hover {
  transform: translateY(-2px);
  border-color: rgba(255, 255, 255, 0.18);
}

.pillar-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.pillar-icon {
  font-size: 22px;
}

.pillar-score-badge {
  font-size: 13px;
  font-weight: 800;
  padding: 3px 8px;
  border-radius: 6px;
}

.pillar-name {
  font-size: 14.5px;
  font-weight: 700;
  color: #ffffff;
  margin: 0 0 4px 0;
}

.pillar-rating {
  font-size: 12.5px;
  font-weight: 600;
  color: #38bdf8;
  margin: 0 0 8px 0;
}

.pillar-detail {
  font-size: 12px;
  color: #94a3b8;
  line-height: 1.45;
  margin-top: auto;
}

/* Role Keywords Card */
.role-keywords-card,
.skills-cloud-card,
.projects-showcase-card {
  background: rgba(30, 41, 59, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 16px;
  padding: 20px;
}

.card-section-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 16px;
}

.card-section-header h4 {
  font-size: 15px;
  font-weight: 700;
  color: #ffffff;
  margin: 0;
}

.keywords-columns {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

@media (max-width: 600px) {
  .keywords-columns {
    grid-template-columns: 1fr;
  }
}

.kw-col {
  background: rgba(15, 23, 42, 0.4);
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: 12px;
  padding: 14px;
}

.kw-col-label {
  font-size: 12.5px;
  font-weight: 700;
  margin-bottom: 10px;
}

.kw-label--matched {
  color: #10b981;
}

.kw-label--missing {
  color: #f59e0b;
}

.kw-chips-wrap {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}

.kw-chip {
  font-size: 11.5px;
  font-weight: 600;
  padding: 3px 9px;
  border-radius: 6px;
}

.kw-chip--matched {
  background: rgba(16, 185, 129, 0.12);
  color: #10b981;
  border: 1px solid rgba(16, 185, 129, 0.25);
}

.kw-chip--missing {
  background: rgba(245, 158, 11, 0.12);
  color: #f59e0b;
  border: 1px solid rgba(245, 158, 11, 0.25);
}

.kw-empty-msg {
  font-size: 12px;
  color: #94a3b8;
  font-style: italic;
}

/* Skills Category Groups */
.skills-category-groups {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.skill-cat-row {
  display: flex;
  align-items: center;
  gap: 12px;
  flex-wrap: wrap;
}

.skill-cat-label {
  font-size: 12.5px;
  font-weight: 700;
  color: #cbd5e1;
  min-width: 90px;
}

.skill-chips-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
  flex: 1;
}

.tech-chip {
  font-size: 12px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 6px;
  background: rgba(255, 255, 255, 0.06);
  border: 1px solid rgba(255, 255, 255, 0.1);
  color: #ffffff;
}

.tech-chip--lang {
  background: rgba(56, 189, 248, 0.12);
  color: #38bdf8;
  border-color: rgba(56, 189, 248, 0.25);
}

.tech-chip--fw {
  background: rgba(168, 85, 247, 0.12);
  color: #c084fc;
  border-color: rgba(168, 85, 247, 0.25);
}

.tech-chip--db {
  background: rgba(245, 158, 11, 0.12);
  color: #fbbf24;
  border-color: rgba(245, 158, 11, 0.25);
}

.tech-chip--tool {
  background: rgba(16, 185, 129, 0.12);
  color: #34d399;
  border-color: rgba(16, 185, 129, 0.25);
}

/* Projects Showcase */
.projects-list-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(260px, 1fr));
  gap: 12px;
}

.project-mini-card {
  background: rgba(15, 23, 42, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.06);
  border-radius: 10px;
  padding: 14px;
}

.project-mini-name {
  font-size: 13.5px;
  font-weight: 700;
  color: #ffffff;
  margin-bottom: 6px;
}

.project-mini-desc {
  font-size: 12px;
  color: #94a3b8;
  line-height: 1.45;
  margin: 0 0 8px 0;
}

.project-mini-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 4px;
}

.mini-tag {
  font-size: 10.5px;
  font-weight: 600;
  padding: 2px 6px;
  border-radius: 4px;
  background: rgba(255, 255, 255, 0.05);
  color: #cbd5e1;
}

/* Strengths & Fixes */
.insights-dual-grid {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}

@media (max-width: 680px) {
  .insights-dual-grid {
    grid-template-columns: 1fr;
  }
}

.insights-card {
  background: rgba(30, 41, 59, 0.5);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 16px;
  padding: 18px;
}

.strengths-card {
  border-top: 3px solid #10b981;
}

.fixes-card {
  border-top: 3px solid #f59e0b;
}

.insights-card-header {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 14px;
}

.insights-card-header h4 {
  font-size: 15px;
  font-weight: 700;
  color: #ffffff;
  margin: 0;
}

.insights-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.insight-item {
  display: flex;
  align-items: flex-start;
  gap: 10px;
  font-size: 13px;
  line-height: 1.5;
  color: #cbd5e1;
}

.insight-dot {
  font-weight: 800;
  font-size: 12px;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  display: inline-flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  margin-top: 2px;
}

.insight-dot.green {
  background: rgba(16, 185, 129, 0.15);
  color: #10b981;
}

.insight-dot.amber {
  background: rgba(245, 158, 11, 0.15);
  color: #f59e0b;
}

/* Action Footer */
.report-actions-footer {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 14px;
  flex-wrap: wrap;
  padding-top: 10px;
}

.btn-report-reset {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.18);
  color: #ffffff;
  padding: 12px 20px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-report-reset:hover {
  background: rgba(255, 255, 255, 0.14);
  transform: translateY(-1px);
}

.btn-report-interview {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  background: linear-gradient(135deg, #ff5722 0%, #ff4081 50%, #9c27b0 100%);
  border: none;
  color: #ffffff;
  padding: 12px 24px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 0 4px 18px rgba(255, 64, 129, 0.35);
  transition: all 0.25s ease;
}

.btn-report-interview:hover {
  opacity: 0.95;
  transform: translateY(-2px);
  box-shadow: 0 6px 24px rgba(255, 64, 129, 0.5);
}

/* ==========================================================================
   LIGHT MODE OVERRIDES FOR RESUME REPORT
   ========================================================================== */

html[data-theme="light"] .resume-report-header,
body.light-theme .resume-report-header {
  border-bottom-color: rgba(226, 232, 240, 1);
}

html[data-theme="light"] .report-title,
body.light-theme .report-title {
  color: #0f172a;
}

html[data-theme="light"] .report-meta-chip,
body.light-theme .report-meta-chip {
  background: #f1f5f9;
  border-color: #e2e8f0;
  color: #475569;
}

html[data-theme="light"] .btn-reupload-ghost,
body.light-theme .btn-reupload-ghost {
  background: #f1f5f9;
  border-color: #cbd5e1;
  color: #334155;
}

html[data-theme="light"] .btn-reupload-ghost:hover,
body.light-theme .btn-reupload-ghost:hover {
  background: #e2e8f0;
  color: #0f172a;
}

html[data-theme="light"] .resume-report-hero-card,
body.light-theme .resume-report-hero-card {
  background: #ffffff;
  border-color: #e2e8f0;
  box-shadow: 0 10px 25px rgba(0, 0, 0, 0.05);
}

html[data-theme="light"] .hero-gauge-col,
body.light-theme .hero-gauge-col {
  border-right-color: #f1f5f9;
}

html[data-theme="light"] .meter-title,
body.light-theme .meter-title {
  color: #334155;
}

html[data-theme="light"] .report-meter-track,
body.light-theme .report-meter-track {
  background: #e2e8f0;
}

html[data-theme="light"] .report-verdict-box,
body.light-theme .report-verdict-box {
  background: #f8fafc;
  border-color: #e2e8f0;
  border-left-color: #ff4081;
}

html[data-theme="light"] .verdict-text,
body.light-theme .verdict-text {
  color: #334155;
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
  color: #0f172a;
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
  background: #ffffff;
  border-color: #e2e8f0;
  box-shadow: 0 4px 15px rgba(0, 0, 0, 0.03);
}

html[data-theme="light"] .pillar-detail,
body.light-theme .pillar-detail,
html[data-theme="light"] .project-mini-desc,
body.light-theme .project-mini-desc,
html[data-theme="light"] .insight-item,
body.light-theme .insight-item,
html[data-theme="light"] .skill-cat-label,
body.light-theme .skill-cat-label {
  color: #475569;
}

html[data-theme="light"] .kw-col,
body.light-theme .kw-col,
html[data-theme="light"] .project-mini-card,
body.light-theme .project-mini-card {
  background: #f8fafc;
  border-color: #e2e8f0;
}

html[data-theme="light"] .tech-chip,
body.light-theme .tech-chip {
  background: #f1f5f9;
  border-color: #cbd5e1;
  color: #1e293b;
}

html[data-theme="light"] .mini-tag,
body.light-theme .mini-tag {
  background: #e2e8f0;
  color: #475569;
}

html[data-theme="light"] .btn-report-reset,
body.light-theme .btn-report-reset {
  background: #f1f5f9;
  border-color: #cbd5e1;
  color: #1e293b;
}

html[data-theme="light"] .btn-report-reset:hover,
body.light-theme .btn-report-reset:hover {
  background: #e2e8f0;
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write(css_rules)

print("SUCCESS: Appended resume report CSS!")
