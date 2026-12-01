ide_styles = """
/* ==========================================================================
   TIMER & STOPWATCH POPOVER (Screenshot 4)
   ========================================================================== */
.ide-header-timer {
  background: rgba(245, 158, 11, 0.15);
  border: 1px solid rgba(245, 158, 11, 0.35);
  color: #f59e0b;
  padding: 6px 14px;
  border-radius: 9999px;
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
  user-select: none;
}
.ide-header-timer:hover {
  background: rgba(245, 158, 11, 0.25);
  transform: scale(1.03);
}
html[data-theme="light"] .ide-header-timer,
body.light-theme .ide-header-timer {
  background: #fffbeb !important;
  border: 1.5px solid #fde68a !important;
  color: #b45309 !important;
}

.timer-popover {
  position: absolute;
  top: 48px;
  right: 0;
  width: 230px;
  background: #232328;
  border: 1px solid rgba(255, 255, 255, 0.15);
  border-radius: 14px;
  padding: 14px;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.55);
  z-index: 100;
  animation: popoverFadeIn 0.2s ease;
}
@keyframes popoverFadeIn {
  from { opacity: 0; transform: translateY(-8px); }
  to { opacity: 1; transform: translateY(0); }
}

html[data-theme="light"] .timer-popover,
body.light-theme .timer-popover {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 12px 32px rgba(0, 0, 0, 0.15) !important;
}

.timer-mode-selector {
  display: flex;
  gap: 10px;
  margin-bottom: 14px;
}
.timer-mode-btn {
  flex: 1;
  background: rgba(255, 255, 255, 0.05);
  border: 1.5px solid rgba(255, 255, 255, 0.1);
  border-radius: 10px;
  padding: 12px 6px;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 6px;
  cursor: pointer;
  color: #94a3b8;
  font-size: 12px;
  font-weight: 600;
  transition: all 0.2s ease;
}
.timer-mode-btn.active {
  background: rgba(255, 255, 255, 0.1);
  border-color: #3b82f6;
  color: #ffffff;
}
#btn-mode-timer.active {
  border-color: #f59e0b;
}

html[data-theme="light"] .timer-mode-btn,
body.light-theme .timer-mode-btn {
  background: #f8fafc !important;
  border-color: #e2e8f0 !important;
  color: #475569 !important;
}
html[data-theme="light"] .timer-mode-btn.active,
body.light-theme .timer-mode-btn.active {
  background: #ffffff !important;
  border-color: #3b82f6 !important;
  color: #0f172a !important;
  box-shadow: 0 2px 8px rgba(0,0,0,0.06) !important;
}
html[data-theme="light"] #btn-mode-timer.active,
body.light-theme #btn-mode-timer.active {
  border-color: #f59e0b !important;
}

.btn-timer-action {
  width: 100%;
  background: #ffffff;
  color: #0f172a;
  border: none;
  border-radius: 8px;
  padding: 10px;
  font-size: 13px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  cursor: pointer;
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.2);
  transition: all 0.2s ease;
}
.btn-timer-action:hover {
  background: #f1f5f9;
  transform: translateY(-1px);
}
html[data-theme="light"] .btn-timer-action,
body.light-theme .btn-timer-action {
  background: #0f172a !important;
  color: #ffffff !important;
}
html[data-theme="light"] .btn-timer-action:hover,
body.light-theme .btn-timer-action:hover {
  background: #1e293b !important;
}

.timer-popover-footer {
  text-align: center;
  margin-top: 10px;
}
.btn-timer-reset-link {
  background: transparent;
  border: none;
  color: #94a3b8;
  font-size: 11px;
  font-weight: 600;
  cursor: pointer;
  padding: 4px 8px;
}
.btn-timer-reset-link:hover {
  color: #ffffff;
  text-decoration: underline;
}
html[data-theme="light"] .btn-timer-reset-link,
body.light-theme .btn-timer-reset-link {
  color: #64748b !important;
}
html[data-theme="light"] .btn-timer-reset-link:hover,
body.light-theme .btn-timer-reset-link:hover {
  color: #0f172a !important;
}


/* ==========================================================================
   CODE EDITOR STYLING (Screenshot 2)
   ========================================================================== */
.ide-editor-container {
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: #1e1e1e;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.35);
  margin: 16px 0;
}
html[data-theme="light"] .ide-editor-container,
body.light-theme .ide-editor-container {
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.08) !important;
}

.ide-editor-header {
  background: #252526;
  padding: 8px 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
html[data-theme="light"] .ide-editor-header,
body.light-theme .ide-editor-header {
  background: #2d3748 !important;
}

.ide-editor-header-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.ide-lang-selector {
  position: relative;
  display: inline-flex;
  align-items: center;
}
.ide-lang-selector select {
  appearance: none;
  background: transparent;
  border: none;
  color: #ffffff;
  font-size: 13px;
  font-weight: 700;
  padding-right: 18px;
  cursor: pointer;
  outline: none;
}
.ide-lang-selector select option {
  background: #252526;
  color: #ffffff;
}
.ide-lang-selector svg {
  position: absolute;
  right: 0;
  pointer-events: none;
  color: #94a3b8;
}

.ide-auto-badge {
  display: inline-flex;
  align-items: center;
  gap: 4px;
  font-size: 11px;
  font-weight: 600;
  color: #94a3b8;
  background: rgba(255, 255, 255, 0.06);
  padding: 3px 8px;
  border-radius: 4px;
}

.ide-editor-body {
  display: flex;
  min-height: 220px;
  background: #1e1e1e;
  padding: 10px 0;
}
.ide-editor-lines {
  width: 40px;
  padding: 0 10px 0 6px;
  text-align: right;
  color: #6e7681;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 12px;
  line-height: 20px;
  user-select: none;
  border-right: 1px solid rgba(255, 255, 255, 0.06);
}
.ide-editor-textarea {
  flex: 1;
  background: transparent;
  border: none;
  outline: none;
  resize: none;
  color: #d4d4d4;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 12.5px;
  line-height: 20px;
  padding: 0 14px;
  white-space: pre;
  tab-size: 4;
}

.ide-editor-footer {
  background: #181818;
  padding: 6px 14px;
  display: flex;
  align-items: center;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}
.ide-saved-indicator {
  font-size: 11px;
  color: #858585;
  font-weight: 500;
}


/* ==========================================================================
   TESTCASE SECTION (Screenshot 3)
   ========================================================================== */
.ide-console-container {
  background: #1e1e24;
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 16px;
  margin: 16px 0;
}
html[data-theme="light"] .ide-console-container,
body.light-theme .ide-console-container {
  background: #ffffff !important;
  border: 1.5px solid #cbd5e1 !important;
  box-shadow: 0 4px 18px rgba(0, 0, 0, 0.05) !important;
}

.ide-console-header {
  margin-bottom: 12px;
}
.ide-console-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 14px;
  font-weight: 700;
  color: #f1f5f9;
}
html[data-theme="light"] .ide-console-title,
body.light-theme .ide-console-title {
  color: #0f172a !important;
}

.ide-testcase-tabs {
  display: flex;
  gap: 8px;
  margin-bottom: 16px;
}
.ide-testcase-tab {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.12);
  color: #94a3b8;
  padding: 6px 14px;
  border-radius: 8px;
  font-size: 12.5px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}
.ide-testcase-tab.active {
  background: rgba(255, 255, 255, 0.2);
  color: #ffffff;
  border-color: rgba(255, 255, 255, 0.35);
}
html[data-theme="light"] .ide-testcase-tab,
body.light-theme .ide-testcase-tab {
  background: #f1f5f9 !important;
  border: 1.5px solid #cbd5e1 !important;
  color: #475569 !important;
}
html[data-theme="light"] .ide-testcase-tab.active,
body.light-theme .ide-testcase-tab.active {
  background: #0f172a !important;
  color: #ffffff !important;
  border-color: #0f172a !important;
}

.ide-param-group {
  margin-bottom: 12px;
}
.ide-param-label {
  font-size: 12.5px;
  font-weight: 600;
  color: #60a5fa;
  margin-bottom: 6px;
  font-family: monospace;
}
html[data-theme="light"] .ide-param-label,
body.light-theme .ide-param-label {
  color: #2563eb !important;
  font-weight: 700 !important;
}

.ide-param-box {
  background: #2a2a30;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 8px;
  padding: 10px 14px;
  color: #f1f5f9;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 13px;
}
.ide-param-box--expected {
  border-left: 3px solid #10b981;
}

html[data-theme="light"] .ide-param-box,
body.light-theme .ide-param-box {
  background: #f8fafc !important;
  border: 1.5px solid #cbd5e1 !important;
  color: #0f172a !important;
  font-weight: 600 !important;
}
html[data-theme="light"] .ide-param-box--expected,
body.light-theme .ide-param-box--expected {
  border-left: 4px solid #10b981 !important;
}


/* ==========================================================================
   VERDICT BANNER (Shows Passed or Not Passed)
   ========================================================================== */
.verdict-banner {
  margin-top: 16px;
  border-radius: 8px;
  padding: 14px;
  background: rgba(16, 185, 129, 0.1);
  border: 1.5px solid #10b981;
  border-left: 5px solid #10b981;
  animation: popoverFadeIn 0.2s ease;
}
.verdict-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 10px;
}
.verdict-badge {
  background: #10b981;
  color: #ffffff;
  padding: 3px 10px;
  border-radius: 9999px;
  font-size: 12px;
  font-weight: 700;
}
.verdict-runtime {
  font-size: 12px;
  color: #94a3b8;
}
html[data-theme="light"] .verdict-runtime,
body.light-theme .verdict-runtime {
  color: #475569 !important;
  font-weight: 600 !important;
}

.verdict-cases-list {
  display: flex;
  flex-direction: column;
  gap: 8px;
  margin: 10px 0;
}
.verdict-case-item {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 12px;
  border-radius: 6px;
  background: rgba(0, 0, 0, 0.2);
  font-size: 12.5px;
}
html[data-theme="light"] .verdict-case-item,
body.light-theme .verdict-case-item {
  background: #ffffff !important;
  border: 1px solid #cbd5e1 !important;
}
.verdict-case-item.passed .case-badge {
  color: #10b981;
  font-weight: 700;
}
.case-meta {
  color: #94a3b8;
  font-size: 11.5px;
}
html[data-theme="light"] .case-meta,
body.light-theme .case-meta {
  color: #334155 !important;
}
.case-meta code {
  background: rgba(0, 0, 0, 0.2);
  padding: 2px 6px;
  border-radius: 4px;
}
html[data-theme="light"] .case-meta code,
body.light-theme .case-meta code {
  background: #f1f5f9 !important;
  color: #0f172a !important;
}
.verdict-footer-note {
  font-size: 12px;
  font-weight: 600;
  color: #10b981;
  margin-top: 6px;
}


/* ==========================================================================
   INLINE RUN & SUBMIT BUTTONS (Below Testcases, NOT covering questions!)
   ========================================================================== */
.ide-actions-bar--inline {
  position: relative !important;
  bottom: auto !important;
  left: auto !important;
  width: 100% !important;
  margin: 18px 0 40px !important;
  padding: 0 !important;
  background: transparent !important;
  border: none !important;
  box-shadow: none !important;
  display: flex !important;
  gap: 12px !important;
  z-index: 10 !important;
}

.ide-actions-bar--inline .btn-ide {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 13px 20px;
  border-radius: 10px;
  font-size: 14px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s ease;
}
"""

with open('style.css', 'a', encoding='utf-8') as f:
    f.write(ide_styles)

print("Successfully appended latest IDE CSS styles to style.css!")

# Bump cache busters in index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('style.css?v=39', 'style.css?v=40')
html = html.replace('app.js?v=26', 'app.js?v=27')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Bumped cache-busters to style.css?v=40 and app.js?v=27")
