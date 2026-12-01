# Append CSS for Hint, Solution, Run Prompt, and Compiled Output in style.css

with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

python_coding_styles = """
/* ==========================================================================
   PYTHON CODING MCQS & IDE EXTENSIONS (HINT, SOLUTION, COMPILED OUTPUT)
   ========================================================================== */

/* Hint & Solution Buttons in Editor Header */
.btn-ide-hint,
.btn-ide-solution {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 5px 11px;
  font-size: 11.5px;
  font-weight: 600;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.2s ease;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: rgba(255, 255, 255, 0.05);
  color: #e2e8f0;
}

.btn-ide-hint:hover {
  background: rgba(245, 158, 11, 0.15);
  border-color: #f59e0b;
  color: #fbbf24;
}

.btn-ide-solution:hover {
  background: rgba(139, 92, 246, 0.15);
  border-color: #8b5cf6;
  color: #a78bfa;
}

/* Hint Box */
.ide-hint-box {
  margin: 10px 14px;
  padding: 12px 14px;
  background: rgba(245, 158, 11, 0.08);
  border: 1px solid rgba(245, 158, 11, 0.3);
  border-radius: 8px;
  animation: fadeIn 0.2s ease;
}

.ide-hint-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}

.ide-hint-title {
  font-size: 12px;
  font-weight: 700;
  color: #f59e0b;
}

.btn-close-hint {
  background: none;
  border: none;
  color: #94a3b8;
  font-size: 14px;
  cursor: pointer;
  padding: 2px 6px;
}

.btn-close-hint:hover {
  color: #ffffff;
}

.ide-hint-body {
  font-size: 12.5px;
  line-height: 1.5;
  color: #fef3c7;
}

/* Solution Modal */
.ide-solution-modal {
  position: fixed;
  top: 0;
  left: 0;
  right: 0;
  bottom: 0;
  background: rgba(0, 0, 0, 0.7);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 10000;
  padding: 20px;
}

.ide-solution-dialog {
  background: #1e1e2e;
  border: 1px solid rgba(139, 92, 246, 0.3);
  border-radius: 12px;
  width: 100%;
  max-width: 580px;
  max-height: 85vh;
  display: flex;
  flex-direction: column;
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.5);
  animation: modalScaleIn 0.25s ease;
}

@keyframes modalScaleIn {
  from { opacity: 0; transform: scale(0.95); }
  to { opacity: 1; transform: scale(1); }
}

.ide-solution-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 14px 18px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.ide-solution-title {
  font-size: 14px;
  font-weight: 700;
  color: #f1f5f9;
}

.ide-solution-body {
  padding: 16px 18px;
  overflow-y: auto;
  flex: 1;
}

.ide-solution-pre {
  background: #0f172a;
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 8px;
  padding: 14px;
  margin: 0;
  overflow-x: auto;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 12.5px;
  line-height: 1.6;
  color: #e2e8f0;
}

.ide-solution-footer {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  padding: 12px 18px;
  border-top: 1px solid rgba(255, 255, 255, 0.08);
}

.btn-ide-copy-solution {
  background: #8b5cf6;
  color: #ffffff;
  border: none;
  padding: 8px 16px;
  font-size: 12.5px;
  font-weight: 600;
  border-radius: 6px;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-ide-copy-solution:hover {
  background: #7c3aed;
}

.btn-ide-close-solution {
  background: rgba(255, 255, 255, 0.08);
  color: #cbd5e1;
  border: none;
  padding: 8px 16px;
  font-size: 12.5px;
  font-weight: 600;
  border-radius: 6px;
  cursor: pointer;
}

.btn-ide-close-solution:hover {
  background: rgba(255, 255, 255, 0.15);
}

/* Run Code Prompt Banner (Matching user prompt "Run Code? Click Run Button to view compiled output") */
.ide-run-prompt {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 16px;
  background: rgba(59, 130, 246, 0.06);
  border: 1.5px dashed rgba(59, 130, 246, 0.3);
  border-radius: 8px;
  margin-top: 8px;
  margin-bottom: 8px;
}

.ide-run-prompt-icon {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: rgba(59, 130, 246, 0.15);
  color: #3b82f6;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 13px;
  flex-shrink: 0;
}

.ide-run-prompt-title {
  font-size: 13.5px;
  font-weight: 700;
  color: #60a5fa;
  margin-bottom: 2px;
}

.ide-run-prompt-sub {
  font-size: 12px;
  color: #94a3b8;
}

/* Compiled Box */
.ide-compiled-box {
  margin-top: 10px;
  padding: 14px 16px;
  background: rgba(16, 185, 129, 0.08);
  border: 1px solid rgba(16, 185, 129, 0.35);
  border-radius: 8px;
  animation: fadeIn 0.25s ease;
}

.ide-compiled-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
  padding-bottom: 8px;
  border-bottom: 1px solid rgba(16, 185, 129, 0.2);
}

.ide-compiled-badge {
  font-size: 11.5px;
  font-weight: 700;
  color: #10b981;
  display: inline-flex;
  align-items: center;
  gap: 4px;
}

.ide-compiled-time {
  font-size: 11px;
  color: #6ee7b7;
  font-family: monospace;
}

.ide-compiled-body {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.ide-compiled-row {
  display: flex;
  align-items: center;
  gap: 10px;
  font-size: 12.5px;
}

.ide-compiled-label {
  width: 120px;
  color: #94a3b8;
  font-weight: 600;
  flex-shrink: 0;
}

.ide-compiled-val {
  background: rgba(0, 0, 0, 0.3);
  padding: 2px 8px;
  border-radius: 4px;
  font-family: monospace;
  font-size: 12.5px;
  color: #f1f5f9;
}

.ide-compiled-val--actual {
  color: #10b981;
  font-weight: 700;
  background: rgba(16, 185, 129, 0.15);
}

/* Light Theme Overrides */
html[data-theme="light"] .btn-ide-hint,
body.light-theme .btn-ide-hint,
html[data-theme="light"] .btn-ide-solution,
body.light-theme .btn-ide-solution {
  background: #f1f5f9;
  border-color: #cbd5e1;
  color: #334155;
}

html[data-theme="light"] .btn-ide-hint:hover,
body.light-theme .btn-ide-hint:hover {
  background: #fef3c7;
  border-color: #f59e0b;
  color: #d97706;
}

html[data-theme="light"] .btn-ide-solution:hover,
body.light-theme .btn-ide-solution:hover {
  background: #f5f3ff;
  border-color: #8b5cf6;
  color: #7c3aed;
}

html[data-theme="light"] .ide-hint-box,
body.light-theme .ide-hint-box {
  background: #fffbeb;
  border-color: #fcd34d;
}

html[data-theme="light"] .ide-hint-body,
body.light-theme .ide-hint-body {
  color: #92400e;
}

html[data-theme="light"] .ide-hint-title,
body.light-theme .ide-hint-title {
  color: #b45309;
}

html[data-theme="light"] .ide-solution-dialog,
body.light-theme .ide-solution-dialog {
  background: #ffffff;
  border-color: #e2e8f0;
}

html[data-theme="light"] .ide-solution-title,
body.light-theme .ide-solution-title {
  color: #0f172a;
}

html[data-theme="light"] .ide-solution-pre,
body.light-theme .ide-solution-pre {
  background: #f8fafc;
  border-color: #e2e8f0;
  color: #0f172a;
}

html[data-theme="light"] .btn-ide-close-solution,
body.light-theme .btn-ide-close-solution {
  background: #f1f5f9;
  color: #475569;
}

html[data-theme="light"] .ide-run-prompt,
body.light-theme .ide-run-prompt {
  background: #eff6ff;
  border-color: #93c5fd;
}

html[data-theme="light"] .ide-run-prompt-title,
body.light-theme .ide-run-prompt-title {
  color: #1d4ed8;
}

html[data-theme="light"] .ide-run-prompt-sub,
body.light-theme .ide-run-prompt-sub {
  color: #475569;
}

html[data-theme="light"] .ide-compiled-box,
body.light-theme .ide-compiled-box {
  background: #f0fdf4;
  border-color: #86efac;
}

html[data-theme="light"] .ide-compiled-label,
body.light-theme .ide-compiled-label {
  color: #475569;
}

html[data-theme="light"] .ide-compiled-val,
body.light-theme .ide-compiled-val {
  background: #e2e8f0;
  color: #0f172a;
}

html[data-theme="light"] .ide-compiled-val--actual,
body.light-theme .ide-compiled-val--actual {
  background: #dcfce7;
  color: #15803d;
}
"""

if '.btn-ide-hint' not in css:
    css += python_coding_styles
    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("style.css updated successfully!")
else:
    print("styles already present in style.css")
