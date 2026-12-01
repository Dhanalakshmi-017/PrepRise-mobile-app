css_content = """
/* ==========================================
   DSA IDE STYLES
   ========================================== */

.screen__content--ide {
  padding: 20px 16px 80px;
  background-color: var(--bg-dark);
  display: flex;
  flex-direction: column;
  gap: 16px;
  overflow-y: auto;
}

.ide-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 8px;
}

.ide-header-timer {
  display: flex;
  align-items: center;
  gap: 6px;
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
  padding: 6px 12px;
  border-radius: 20px;
  font-weight: 600;
  font-size: 13px;
  border: 1px solid rgba(245, 158, 11, 0.3);
}

.ide-problem-context {
  background: var(--bg-card);
  border-radius: 12px;
  padding: 16px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.ide-problem-tags {
  display: flex;
  gap: 8px;
  margin-bottom: 12px;
}

.ide-diff-tag, .ide-topic-tag {
  font-size: 11px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 100px;
}
.ide-diff-tag {
  background: rgba(16, 185, 129, 0.1);
  color: #10b981;
  border: 1px solid rgba(16, 185, 129, 0.2);
}
.ide-diff-tag.medium {
  background: rgba(245, 158, 11, 0.1);
  color: #f59e0b;
  border-color: rgba(245, 158, 11, 0.2);
}
.ide-diff-tag.hard {
  background: rgba(239, 68, 68, 0.1);
  color: #ef4444;
  border-color: rgba(239, 68, 68, 0.2);
}

.ide-topic-tag {
  background: rgba(59, 130, 246, 0.1);
  color: #60a5fa;
  border: 1px solid rgba(59, 130, 246, 0.2);
}

.ide-problem-title {
  font-size: 20px;
  font-weight: 700;
  color: #f1f5f9;
  margin-bottom: 12px;
}

.ide-problem-desc {
  font-size: 14px;
  color: #cbd5e1;
  line-height: 1.6;
}

/* Editor */
.ide-editor-container {
  background: #1e1e1e; /* Classic editor background */
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  overflow: hidden;
  display: flex;
  flex-direction: column;
}

.ide-editor-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 8px 12px;
  background: #252526;
  border-bottom: 1px solid rgba(255,255,255,0.05);
}

.ide-lang-selector {
  position: relative;
}
.ide-lang-selector select {
  appearance: none;
  background: #333333;
  color: #d4d4d4;
  border: 1px solid #444;
  border-radius: 4px;
  padding: 4px 24px 4px 8px;
  font-size: 12px;
  outline: none;
  cursor: pointer;
}
.ide-lang-selector svg {
  position: absolute;
  right: 6px;
  top: 50%;
  transform: translateY(-50%);
  color: #d4d4d4;
  pointer-events: none;
}

.btn-ide-reset {
  background: transparent;
  color: #94a3b8;
  border: none;
  cursor: pointer;
  padding: 4px;
  border-radius: 4px;
}
.btn-ide-reset:hover {
  background: rgba(255,255,255,0.1);
  color: #fff;
}

.ide-editor-body {
  display: flex;
  min-height: 200px;
  background: #1e1e1e;
  padding: 12px 0;
}

.ide-editor-lines {
  padding: 0 12px;
  text-align: right;
  color: #858585;
  font-family: 'Fira Code', 'Courier New', monospace;
  font-size: 13px;
  line-height: 1.5;
  user-select: none;
}

.ide-editor-textarea {
  flex: 1;
  background: transparent;
  color: #d4d4d4;
  font-family: 'Fira Code', 'Courier New', monospace;
  font-size: 13px;
  line-height: 1.5;
  border: none;
  outline: none;
  resize: none;
  padding: 0 12px 0 0;
  width: 100%;
}

/* Console */
.ide-console-container {
  background: var(--bg-card);
  border-radius: 12px;
  border: 1px solid rgba(255, 255, 255, 0.05);
  overflow: hidden;
}

.ide-console-header {
  padding: 10px 16px;
  background: rgba(255,255,255,0.02);
  border-bottom: 1px solid rgba(255,255,255,0.05);
}

.ide-console-title {
  display: flex;
  align-items: center;
  gap: 6px;
  font-size: 13px;
  font-weight: 600;
  color: #f1f5f9;
}

.ide-console-body {
  padding: 16px;
}

.ide-testcase-tabs {
  display: flex;
  gap: 8px;
  margin-bottom: 16px;
}

.ide-testcase-tab {
  background: rgba(255,255,255,0.05);
  padding: 6px 12px;
  border-radius: 6px;
  font-size: 12px;
  color: #94a3b8;
  cursor: pointer;
}
.ide-testcase-tab.active {
  background: rgba(255,255,255,0.1);
  color: #f1f5f9;
  font-weight: 500;
}

.ide-testcase-label {
  font-size: 12px;
  color: #94a3b8;
  margin-bottom: 6px;
}

.ide-testcase-box {
  background: rgba(0,0,0,0.3);
  border-radius: 6px;
  padding: 10px;
  font-family: monospace;
  font-size: 12px;
  color: #cbd5e1;
  margin-bottom: 12px;
  word-wrap: break-word;
}
.ide-testcase-box:last-child {
  margin-bottom: 0;
}

/* Action Bar */
.ide-actions-bar {
  position: fixed;
  bottom: 0;
  left: 0;
  width: 100%;
  padding: 12px 20px;
  background: rgba(18, 14, 28, 0.95);
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  display: flex;
  gap: 12px;
  backdrop-filter: blur(10px);
}

.btn-ide {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 12px;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  border: none;
  cursor: pointer;
  transition: all 0.2s;
}

.btn-ide--run {
  background: rgba(255,255,255,0.1);
  color: #f1f5f9;
}
.btn-ide--run:hover {
  background: rgba(255,255,255,0.15);
}

.btn-ide--submit {
  background: var(--purple);
  color: #fff;
}
.btn-ide--submit:hover {
  background: #9333ea;
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write("\n" + css_content)

print("Patched style.css with IDE styles")
