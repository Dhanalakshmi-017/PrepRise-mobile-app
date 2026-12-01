import json

# 1. Update index.html ide-editor-body
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

old_editor_body = """        <div class="ide-editor-body">
          <div class="ide-editor-lines" id="ide-editor-lines">1</div>
          <textarea class="ide-editor-textarea" id="ide-editor-textarea" spellcheck="false" oninput="updateEditorLines()"></textarea>
        </div>"""

new_editor_body = """        <div class="ide-editor-body">
          <div class="ide-editor-lines" id="ide-editor-lines"></div>
          <div class="ide-code-scroll-pane" id="ide-code-scroll-pane">
            <pre class="ide-code-highlight" id="ide-code-highlight"><code id="ide-code-inner"></code></pre>
            <textarea class="ide-editor-textarea" id="ide-editor-textarea" spellcheck="false" oninput="handleCodeInput(this)" onscroll="handleCodeScroll(this)"></textarea>
          </div>
        </div>"""

if old_editor_body in html:
    html = html.replace(old_editor_body, new_editor_body)
    print("Replaced ide-editor-body in index.html")
else:
    print("Could not find exact old_editor_body, checking regex")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)


# 2. Update app.js
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# Replace changeLanguage, updateEditorLines, resetEditor, and add syntax highlighter
old_code_section = """function updateEditorLines() {
  const textarea = document.getElementById('ide-editor-textarea');
  const linesDiv = document.getElementById('ide-editor-lines');
  if (!textarea || !linesDiv) return;

  const lines = textarea.value.split('\\n').length;
  let linesHtml = '';
  for (let i = 1; i <= lines; i++) {
    linesHtml += i + '<br>';
  }
  linesDiv.innerHTML = linesHtml;
}

function changeLanguage() {
  const lang = document.getElementById('ide-lang-select').value;
  const textarea = document.getElementById('ide-editor-textarea');
  if (!textarea) return;

  const details = dsaProblemDetails[activeProblemId];
  if (details && details.starterCode && details.starterCode[lang]) {
    textarea.value = details.starterCode[lang];
  } else {
    if (lang === 'python') {
      textarea.value = `class Solution:\\n    def solve(self):\\n        pass`;
    } else if (lang === 'c') {
      textarea.value = `#include <stdio.h>\\n\\nvoid solve() {\\n}`;
    } else {
      textarea.value = `class Solution {\\n    public void solve() {\\n    }\\n}`;
    }
  }
  updateEditorLines();
}

function resetEditor() {
  changeLanguage();
  showToast("Code reset to default template.");
}"""

new_code_section = """// ==========================================
// CODE SYNTAX HIGHLIGHTER & INDENT GUIDES (Screenshot 1)
// ==========================================
function highlightCodeSyntax(rawCode, lang) {
  const lines = rawCode.split('\\n');
  const processed = lines.map((line) => {
    let leadingSpaces = 0;
    while (leadingSpaces < line.length && line[leadingSpaces] === ' ') {
      leadingSpaces++;
    }

    // Format indent guides for every 4 spaces
    const numGuides = Math.floor(leadingSpaces / 4);
    const remainder = leadingSpaces % 4;
    let indentHtml = '';
    for (let g = 0; g < numGuides; g++) {
      indentHtml += '<span class="indent-guide">    </span>';
    }
    if (remainder > 0) {
      indentHtml += ' '.repeat(remainder);
    }

    let codePart = line.substring(leadingSpaces);

    // Escape HTML
    codePart = codePart.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');

    if (lang === 'java') {
      if (codePart.trim().startsWith('//')) {
        return indentHtml + `<span class="syn-comment">${codePart}</span>`;
      }
      codePart = codePart.replace(/(".*?"|'.*?')/g, '<span class="syn-str">$1</span>');
      codePart = codePart.replace(/\\b(class|public|private|protected|static|final|void|return|if|else|for|while|new)\\b/g, '<span class="syn-kw">$1</span>');
      codePart = codePart.replace(/\\b(int\\[\\]|int|boolean|String|Solution|ListNode|TreeNode|char|double|float|long)\\b/g, '<span class="syn-type">$1</span>');
      codePart = codePart.replace(/\\b(twoSum|maxSubArray|productExceptSelf|merge|trap|isAnagram|isValid|search|maxDepth)\\b/g, '<span class="syn-fn">$1</span>');
      codePart = codePart.replace(/\\b(nums|target|length|diff|seen|res|result|curr|prev|head|root)\\b/g, '<span class="syn-var">$1</span>');
      codePart = codePart.replace(/\\b([ij])\\b/g, '<span class="syn-var">$1</span>');
      codePart = codePart.replace(/\\b(\\d+)\\b/g, '<span class="syn-num">$1</span>');
    } else if (lang === 'python') {
      if (codePart.trim().startsWith('#')) {
        return indentHtml + `<span class="syn-comment">${codePart}</span>`;
      }
      codePart = codePart.replace(/(".*?"|'.*?')/g, '<span class="syn-str">$1</span>');
      codePart = codePart.replace(/\\b(def|class|return|if|elif|else|for|in|while|import|from|as|pass|and|or|not|None|True|False)\\b/g, '<span class="syn-kw">$1</span>');
      codePart = codePart.replace(/\\b(self|list|dict|set|str|int|bool|Solution)\\b/g, '<span class="syn-type">$1</span>');
      codePart = codePart.replace(/\\b(twoSum|maxSubArray|productExceptSelf|merge|trap|isAnagram|isValid|search|enumerate|len|range)\\b/g, '<span class="syn-fn">$1</span>');
      codePart = codePart.replace(/\\b(nums|target|seen|diff|num|res|result|curr|prev)\\b/g, '<span class="syn-var">$1</span>');
      codePart = codePart.replace(/\\b([ij])\\b/g, '<span class="syn-var">$1</span>');
      codePart = codePart.replace(/\\b(\\d+)\\b/g, '<span class="syn-num">$1</span>');
    } else if (lang === 'c') {
      if (codePart.trim().startsWith('//')) {
        return indentHtml + `<span class="syn-comment">${codePart}</span>`;
      }
      codePart = codePart.replace(/(".*?"|'.*?')/g, '<span class="syn-str">$1</span>');
      codePart = codePart.replace(/\\b(#include|int|char|void|float|double|return|if|else|for|while|struct|typedef|sizeof|NULL)\\b/g, '<span class="syn-kw">$1</span>');
      codePart = codePart.replace(/\\b(malloc|free|printf|twoSum|maxSubArray|search)\\b/g, '<span class="syn-fn">$1</span>');
      codePart = codePart.replace(/\\b(nums|target|numsSize|returnSize|res)\\b/g, '<span class="syn-var">$1</span>');
      codePart = codePart.replace(/\\b([ij])\\b/g, '<span class="syn-var">$1</span>');
      codePart = codePart.replace(/\\b(\\d+)\\b/g, '<span class="syn-num">$1</span>');
    }

    return indentHtml + codePart;
  });

  return processed.join('\\n');
}

function updateEditorDisplay(codeText) {
  const langSelect = document.getElementById('ide-lang-select');
  const lang = langSelect ? langSelect.value : 'java';

  // 1. Highlight code
  const codeInner = document.getElementById('ide-code-inner');
  if (codeInner) {
    codeInner.innerHTML = highlightCodeSyntax(codeText, lang);
  }

  // 2. Update line numbers with active line styling
  const linesDiv = document.getElementById('ide-editor-lines');
  if (linesDiv) {
    const totalLines = codeText.split('\\n').length;
    let linesHtml = '';
    for (let i = 1; i <= totalLines; i++) {
      const isHighlighted = (i === 5); // highlighted active line like Screenshot 1
      linesHtml += `<div class="editor-line-num ${isHighlighted ? 'active' : ''}">${i}</div>`;
    }
    linesDiv.innerHTML = linesHtml;
  }
}

window.handleCodeInput = function(textarea) {
  updateEditorDisplay(textarea.value);
};

window.handleCodeScroll = function(textarea) {
  const scrollPane = document.getElementById('ide-code-scroll-pane');
  const linesDiv = document.getElementById('ide-editor-lines');
  const highlight = document.getElementById('ide-code-highlight');

  if (highlight) {
    highlight.scrollTop = textarea.scrollTop;
    highlight.scrollLeft = textarea.scrollLeft;
  }
  if (linesDiv) {
    linesDiv.scrollTop = textarea.scrollTop;
  }
};

function changeLanguage() {
  const langSelect = document.getElementById('ide-lang-select');
  const lang = langSelect ? langSelect.value : 'java';
  const textarea = document.getElementById('ide-editor-textarea');
  if (!textarea) return;

  const details = dsaProblemDetails[activeProblemId];
  if (details && details.starterCode && details.starterCode[lang]) {
    textarea.value = details.starterCode[lang];
  } else {
    if (lang === 'python') {
      textarea.value = `class Solution:\\n    def twoSum(self, nums: list[int], target: int) -> list[int]:\\n        pass`;
    } else if (lang === 'c') {
      textarea.value = `#include <stdio.h>\\n\\nvoid twoSum() {\\n}`;
    } else {
      textarea.value = `class Solution {\\n    public int[] twoSum(int[] nums, int target) {\\n        return new int[]{};\\n    }\\n}`;
    }
  }

  updateEditorDisplay(textarea.value);
}

function resetEditor() {
  changeLanguage();
  showToast("Code reset to default solution.");
}"""

if old_code_section in app_js:
    app_js = app_js.replace(old_code_section, new_code_section)
    print("Replaced code section in app.js")
else:
    print("Could not find exact old_code_section in app.js")

# In startSolvingDSA, ensure updateEditorDisplay is called
app_js = app_js.replace("updateEditorLines();", "updateEditorDisplay(textarea ? textarea.value : '');")

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)

print("Saved app.js successfully!")
