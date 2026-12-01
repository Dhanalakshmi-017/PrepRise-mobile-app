dsa_css = """
/* ==========================================================================
   DSA TRACKER & HEATMAP LIGHT MODE & ATTRACTIVE BOX OUTLINES
   ========================================================================== */

/* Stat Cards in Light Mode */
html[data-theme="light"] .dsa-stat-card,
body.light-theme .dsa-stat-card {
  background: #ffffff !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.05) !important;
}

html[data-theme="light"] .dsa-stat-card--blue,
body.light-theme .dsa-stat-card--blue {
  border: 1.5px solid #3b82f6 !important;
  background: linear-gradient(145deg, #f0f7ff 0%, #ffffff 100%) !important;
}

html[data-theme="light"] .dsa-stat-card--purple,
body.light-theme .dsa-stat-card--purple {
  border: 1.5px solid #8b5cf6 !important;
  background: linear-gradient(145deg, #f5f3ff 0%, #ffffff 100%) !important;
}

html[data-theme="light"] .dsa-stat-card--orange,
body.light-theme .dsa-stat-card--orange {
  border: 1.5px solid #f59e0b !important;
  background: linear-gradient(145deg, #fffbeb 0%, #ffffff 100%) !important;
}

html[data-theme="light"] .dsa-stat-card--green,
body.light-theme .dsa-stat-card--green {
  border: 1.5px solid #10b981 !important;
  background: linear-gradient(145deg, #ecfdf5 0%, #ffffff 100%) !important;
}

html[data-theme="light"] .dsa-stat-value,
body.light-theme .dsa-stat-value {
  color: #0f172a !important;
  font-weight: 800 !important;
  font-size: 30px !important;
}

html[data-theme="light"] .dsa-stat-title,
body.light-theme .dsa-stat-title {
  color: #1e293b !important;
  font-weight: 700 !important;
  font-size: 13px !important;
}

html[data-theme="light"] .dsa-stat-subtitle,
body.light-theme .dsa-stat-subtitle {
  color: #475569 !important;
  font-weight: 600 !important;
  font-size: 12px !important;
}

/* Topic Mastery Heatmap in Light Mode */
html[data-theme="light"] .dsa-heatmap-container,
body.light-theme .dsa-heatmap-container {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 4px 20px rgba(0, 0, 0, 0.04) !important;
}

html[data-theme="light"] .dsa-heatmap-title h3,
body.light-theme .dsa-heatmap-title h3 {
  color: #0f172a !important;
  font-weight: 800 !important;
}

html[data-theme="light"] .dsa-heatmap-count,
body.light-theme .dsa-heatmap-count {
  color: #475569 !important;
  font-weight: 600 !important;
}

html[data-theme="light"] .dsa-topic-card,
body.light-theme .dsa-topic-card {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.04) !important;
  transition: transform 0.2s ease, border-color 0.2s ease, box-shadow 0.2s ease;
}

html[data-theme="light"] .dsa-topic-card:hover,
body.light-theme .dsa-topic-card:hover {
  border-color: #3b82f6 !important;
  transform: translateY(-2px);
  box-shadow: 0 6px 16px rgba(59, 130, 246, 0.12) !important;
}

html[data-theme="light"] .dsa-topic-name,
body.light-theme .dsa-topic-name {
  color: #0f172a !important;
  font-weight: 800 !important;
  font-size: 14px !important;
}

html[data-theme="light"] .dsa-topic-percent,
body.light-theme .dsa-topic-percent {
  color: #0f172a !important;
  font-weight: 800 !important;
  font-size: 14px !important;
}

html[data-theme="light"] .dsa-topic-progress-text,
body.light-theme .dsa-topic-progress-text {
  color: #475569 !important;
  font-weight: 600 !important;
  font-size: 12px !important;
}

html[data-theme="light"] .dsa-progress-bar-bg,
body.light-theme .dsa-progress-bar-bg {
  background: #e2e8f0 !important;
}

/* Filter container in Light Mode */
html[data-theme="light"] .dsa-filter-container,
body.light-theme .dsa-filter-container {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 4px 16px rgba(0, 0, 0, 0.04) !important;
}

html[data-theme="light"] .dsa-filter-title h3,
body.light-theme .dsa-filter-title h3 {
  color: #0f172a !important;
  font-weight: 800 !important;
}

html[data-theme="light"] .dsa-dropdown-group label,
body.light-theme .dsa-dropdown-group label {
  color: #0f172a !important;
  font-weight: 700 !important;
}

html[data-theme="light"] .dsa-search-bar input,
body.light-theme .dsa-search-bar input,
html[data-theme="light"] .dsa-dropdown-wrapper select,
body.light-theme .dsa-dropdown-wrapper select {
  color: #0f172a !important;
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  font-weight: 600 !important;
}

/* ==========================================================================
   DSA IDE SCREEN - LEETCODE STYLE, HIGH CONTRAST & SMOOTH SCROLLING
   ========================================================================== */

#screen-dsa-solve {
  scroll-behavior: smooth !important;
  -webkit-overflow-scrolling: touch;
  overflow-y: auto !important;
}

.screen__content--ide {
  padding: 16px 16px 130px !important;
  overflow-y: auto !important;
}

/* IDE Nav Header */
.ide-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0 12px;
  margin-bottom: 4px;
}

html[data-theme="light"] .ide-header-timer,
body.light-theme .ide-header-timer {
  background: #fffbeb !important;
  border: 1.5px solid #fde68a !important;
  color: #b45309 !important;
  font-weight: 700 !important;
}

/* Problem Context Card */
.ide-problem-context {
  border-radius: 12px;
  padding: 16px;
  border: 1.5px solid rgba(255, 255, 255, 0.1);
  background: var(--bg-card);
}

html[data-theme="light"] .ide-problem-context,
body.light-theme .ide-problem-context {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.05) !important;
  color: #0f172a !important;
}

.ide-problem-title {
  font-size: 20px;
  font-weight: 800;
  margin: 10px 0 8px;
  letter-spacing: -0.01em;
}

html[data-theme="light"] .ide-problem-title,
body.light-theme .ide-problem-title {
  color: #0f172a !important;
}

.ide-problem-tags {
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 8px;
}

.ide-pill-tag {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  padding: 3px 9px;
  border-radius: 9999px;
  font-size: 11px;
  font-weight: 600;
  background: rgba(255, 255, 255, 0.08);
  color: #94a3b8;
  border: 1px solid rgba(255, 255, 255, 0.15);
}

html[data-theme="light"] .ide-pill-tag,
body.light-theme .ide-pill-tag {
  background: #f1f5f9 !important;
  color: #334155 !important;
  border: 1px solid #cbd5e1 !important;
}

/* Problem Description & LeetCode Examples */
.ide-statement-text {
  font-size: 14px;
  line-height: 1.65;
  margin-bottom: 16px;
  color: #e2e8f0;
}

html[data-theme="light"] .ide-statement-text,
body.light-theme .ide-statement-text {
  color: #0f172a !important;
}

.ide-statement-text code,
.ide-constraints-list code {
  background: rgba(255, 255, 255, 0.08);
  color: #f59e0b;
  padding: 2px 6px;
  border-radius: 4px;
  font-family: 'Fira Code', Consolas, monospace;
  font-size: 12.5px;
}

html[data-theme="light"] .ide-statement-text code,
html[data-theme="light"] .ide-constraints-list code,
body.light-theme .ide-statement-text code,
body.light-theme .ide-constraints-list code {
  background: #f1f5f9 !important;
  color: #0f172a !important;
  border: 1px solid #cbd5e1 !important;
  font-weight: 600 !important;
}

.ide-example-group {
  margin: 14px 0;
}

.ide-example-label {
  font-size: 13.5px;
  font-weight: 700;
  margin-bottom: 6px;
  color: #f1f5f9;
}

html[data-theme="light"] .ide-example-label,
body.light-theme .ide-example-label {
  color: #0f172a !important;
}

.ide-example-card {
  background: #181820;
  border: 1px solid rgba(255, 255, 255, 0.12);
  border-left: 4px solid #3b82f6;
  border-radius: 8px;
  padding: 12px 14px;
  font-family: 'Fira Code', Consolas, monospace;
  font-size: 13px;
  line-height: 1.6;
  color: #e2e8f0;
}

html[data-theme="light"] .ide-example-card,
body.light-theme .ide-example-card {
  background: #f8fafc !important;
  border: 1.5px solid #cbd5e1 !important;
  border-left: 4px solid #3b82f6 !important;
  color: #0f172a !important;
}

.ide-ex-row {
  margin: 2px 0;
}

.ide-ex-row strong {
  color: #93c5fd;
}

html[data-theme="light"] .ide-ex-row strong,
body.light-theme .ide-ex-row strong {
  color: #0f172a !important;
  font-weight: 700 !important;
}

.ide-ex-explanation {
  margin-top: 6px;
  font-size: 12px;
  color: #94a3b8;
}

html[data-theme="light"] .ide-ex-explanation,
body.light-theme .ide-ex-explanation {
  color: #334155 !important;
}

.ide-constraints-block {
  margin-top: 18px;
  padding-top: 14px;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

html[data-theme="light"] .ide-constraints-block,
body.light-theme .ide-constraints-block {
  border-top: 1px solid #e2e8f0 !important;
}

.ide-constraints-title {
  font-size: 14px;
  font-weight: 700;
  margin-bottom: 8px;
  color: #f1f5f9;
}

html[data-theme="light"] .ide-constraints-title,
body.light-theme .ide-constraints-title {
  color: #0f172a !important;
}

.ide-constraints-list {
  padding-left: 18px;
  margin: 0;
  color: #94a3b8;
  font-size: 13px;
  line-height: 1.7;
}

html[data-theme="light"] .ide-constraints-list,
body.light-theme .ide-constraints-list {
  color: #1e293b !important;
}

/* Testcase & Console Section */
html[data-theme="light"] .ide-console-container,
body.light-theme .ide-console-container {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.04) !important;
}

html[data-theme="light"] .ide-console-title,
body.light-theme .ide-console-title {
  color: #0f172a !important;
  font-weight: 700 !important;
}

html[data-theme="light"] .ide-testcase-tab,
body.light-theme .ide-testcase-tab {
  background: #f1f5f9 !important;
  color: #475569 !important;
  border: 1.5px solid #cbd5e1 !important;
  font-weight: 700 !important;
  cursor: pointer;
  transition: all 0.2s ease;
}

html[data-theme="light"] .ide-testcase-tab.active,
body.light-theme .ide-testcase-tab.active {
  background: #0f172a !important;
  color: #ffffff !important;
  border-color: #0f172a !important;
}

html[data-theme="light"] .ide-testcase-label,
body.light-theme .ide-testcase-label {
  color: #0f172a !important;
  font-weight: 700 !important;
}

html[data-theme="light"] .ide-testcase-box,
body.light-theme .ide-testcase-box {
  background: #f8fafc !important;
  color: #0f172a !important;
  border: 1.5px solid #cbd5e1 !important;
  font-weight: 600 !important;
  font-family: 'Fira Code', Consolas, monospace !important;
  font-size: 13.5px !important;
}

/* Bottom Action Bar & Run/Submit Buttons */
.ide-actions-bar {
  position: sticky !important;
  bottom: 0 !important;
  left: 0 !important;
  width: 100% !important;
  margin-top: auto !important;
  padding: 12px 16px !important;
  background: rgba(15, 15, 22, 0.9) !important;
  backdrop-filter: blur(12px) !important;
  border-top: 1px solid rgba(255, 255, 255, 0.1) !important;
  z-index: 50 !important;
  display: flex !important;
  gap: 12px !important;
}

html[data-theme="light"] .ide-actions-bar,
body.light-theme .ide-actions-bar {
  background: #ffffff !important;
  border-top: 1.5px solid #e2e8f0 !important;
  box-shadow: 0 -4px 18px rgba(0, 0, 0, 0.08) !important;
}

/* Run button in light mode: Solid dark charcoal/black with white text and green icon */
html[data-theme="light"] .btn-ide--run,
body.light-theme .btn-ide--run {
  background: #0f172a !important;
  color: #ffffff !important;
  border: none !important;
  box-shadow: 0 3px 12px rgba(15, 23, 42, 0.25) !important;
  font-weight: 700 !important;
}

html[data-theme="light"] .btn-ide--run svg,
body.light-theme .btn-ide--run svg {
  fill: #22c55e !important;
}

html[data-theme="light"] .btn-ide--run:hover,
body.light-theme .btn-ide--run:hover {
  background: #1e293b !important;
  transform: translateY(-1px);
  box-shadow: 0 5px 16px rgba(15, 23, 42, 0.35) !important;
}

/* Submit button in light mode */
html[data-theme="light"] .btn-ide--submit,
body.light-theme .btn-ide--submit {
  background: linear-gradient(135deg, #9333ea, #7c3aed) !important;
  color: #ffffff !important;
  border: none !important;
  box-shadow: 0 3px 12px rgba(147, 51, 234, 0.35) !important;
  font-weight: 700 !important;
}

html[data-theme="light"] .btn-ide--submit:hover,
body.light-theme .btn-ide--submit:hover {
  background: linear-gradient(135deg, #7e22ce, #6d28d9) !important;
  transform: translateY(-1px);
  box-shadow: 0 5px 18px rgba(147, 51, 234, 0.5) !important;
}
"""

with open('style.css', 'a', encoding='utf-8') as f:
    f.write(dsa_css)

print("Appended DSA enhanced CSS to style.css")

# Bump style.css and app.js versions in index.html to force cache refresh
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('style.css?v=38', 'style.css?v=39')
html = html.replace('app.js?v=25', 'app.js?v=26')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Bumped cache-busters to style.css?v=39 and app.js?v=26")
