syntax_css = """
/* ==========================================================================
   CODE EDITOR WITH SYNTAX HIGHLIGHTING & INDENT GUIDES (Screenshot 1)
   ========================================================================== */
.ide-editor-container {
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.12);
  background: #1e1e1e !important;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.4);
  margin: 16px 0;
}

.ide-editor-header {
  background: #252526 !important;
  padding: 8px 14px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}

.ide-editor-header-left {
  display: flex;
  align-items: center;
  gap: 12px;
}

.ide-lang-selector {
  position: relative;
  display: inline-flex;
  align-items: center;
}
.ide-lang-selector select {
  appearance: none;
  background: transparent !important;
  border: none !important;
  color: #ffffff !important;
  font-size: 13.5px !important;
  font-weight: 700 !important;
  padding-right: 18px !important;
  cursor: pointer;
  outline: none;
}
.ide-lang-selector select option {
  background: #252526 !important;
  color: #ffffff !important;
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
  font-size: 11.5px;
  font-weight: 600;
  color: #94a3b8;
  background: rgba(255, 255, 255, 0.07);
  padding: 2px 7px;
  border-radius: 4px;
}

.ide-editor-body {
  display: flex;
  min-height: 320px;
  background: #1e1e1e !important;
  position: relative;
  overflow: hidden;
}

.ide-editor-lines {
  width: 44px;
  padding: 12px 10px 12px 4px;
  text-align: right;
  background: #1e1e1e !important;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 12.5px;
  line-height: 22px;
  user-select: none;
  border-right: 1px solid rgba(255, 255, 255, 0.06);
  flex-shrink: 0;
}
.editor-line-num {
  color: #6e7681;
}
.editor-line-num.active {
  color: #ffffff !important;
  font-weight: 700;
}

.ide-code-scroll-pane {
  position: relative;
  flex: 1;
  min-height: 320px;
  overflow: auto;
  background: #1e1e1e;
}

.ide-code-highlight {
  margin: 0;
  padding: 12px 16px;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 13px;
  line-height: 22px;
  color: #d4d4d4;
  white-space: pre;
  pointer-events: none;
  tab-size: 4;
}

.ide-editor-textarea {
  position: absolute;
  top: 0;
  left: 0;
  width: 100%;
  height: 100%;
  min-height: 100%;
  margin: 0;
  padding: 12px 16px;
  font-family: 'JetBrains Mono', 'Fira Code', Consolas, monospace;
  font-size: 13px;
  line-height: 22px;
  background: transparent !important;
  color: transparent !important;
  caret-color: #ffffff !important;
  border: none !important;
  resize: none !important;
  outline: none !important;
  white-space: pre;
  tab-size: 4;
  overflow: hidden;
}

/* Syntax Token Colors (Exact match with Screenshot 1) */
.syn-kw {
  color: #c586c0 !important; /* purple: class, public, return, new, if, for */
  font-weight: 600;
}
.syn-type {
  color: #4ec9b0 !important; /* teal/cyan: int[], int, String, Solution */
}
.syn-fn {
  color: #dcdcaa !important; /* warm yellow: twoSum */
}
.syn-var {
  color: #9cdcfe !important; /* sky blue: nums, target, i, j, length */
}
.syn-num {
  color: #b5cea8 !important; /* sage green: 0, 1 */
}
.syn-str {
  color: #ce9178 !important; /* orange: strings */
}
.syn-comment {
  color: #6a9955 !important; /* green: comments */
  font-style: italic;
}

/* Indentation Guide Lines (Screenshot 1) */
.indent-guide {
  display: inline-block;
  width: 32px;
  border-left: 1px solid rgba(255, 255, 255, 0.12);
  height: 20px;
  vertical-align: top;
}

.ide-editor-footer {
  background: #181818 !important;
  padding: 6px 14px;
  display: flex;
  align-items: center;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}
.ide-saved-indicator {
  font-size: 11.5px;
  color: #858585;
  font-weight: 500;
}
"""

with open('style.css', 'a', encoding='utf-8') as f:
    f.write(syntax_css)

print("Appended syntax styles to style.css")

# Bump cache busters in index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

html = html.replace('style.css?v=41', 'style.css?v=42')
html = html.replace('app.js?v=28', 'app.js?v=29')

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("Bumped cache busters to style.css?v=42 and app.js?v=29")
