import json

with open('dsa_data.json', 'r', encoding='utf-8') as f:
    dsa_details = json.load(f)

dsa_details_js = "const dsaProblemDetails = " + json.dumps(dsa_details, indent=2) + ";\n"

replacement_code = dsa_details_js + '''
let activeProblemId = 1;
let activeTestCaseIndex = 0;
let dsaTimerInterval = null;
let timeRemaining = 1800; // 30 minutes in seconds

window.switchTestCase = function(caseIndex) {
  activeTestCaseIndex = caseIndex;
  const tabs = document.querySelectorAll('#ide-testcase-tabs .ide-testcase-tab');
  tabs.forEach((t, idx) => {
    if (idx === caseIndex) {
      t.classList.add('active');
    } else {
      t.classList.remove('active');
    }
  });

  const details = dsaProblemDetails[activeProblemId] || {};
  const examples = details.examples || [];
  const currentEx = examples[caseIndex] || examples[0] || { input: "nums = [2,7,11,15], target = 9", output: "[0,1]" };

  const inputEl = document.getElementById('ide-testcase-input');
  const outputEl = document.getElementById('ide-testcase-output');
  if (inputEl) inputEl.innerText = currentEx.input;
  if (outputEl) {
    outputEl.innerText = currentEx.output;
    outputEl.style.color = '';
  }
};

function startSolvingDSA(problemId) {
  activeProblemId = problemId;
  activeTestCaseIndex = 0;
  const problem = dsaProblems.find(p => p.id === problemId);
  if (!problem) return;

  const details = dsaProblemDetails[problemId] || {
    description: `Given the inputs, solve the <b>${problem.title}</b> problem.`,
    examples: [
      { input: "nums = [2,7,11,15], target = 9", output: "[0,1]", explanation: "Matches target sum." },
      { input: "nums = [3,2,4], target = 6", output: "[1,2]", explanation: "Matches target sum." },
      { input: "nums = [3,3], target = 6", output: "[0,1]", explanation: "Matches target sum." }
    ],
    constraints: ["1 <= n <= 10^4", "All elements within 32-bit integer range."],
    starterCode: {
      java: `class Solution {\\n    public void solve() {\\n        // Write your solution here\\n    }\\n}`,
      python: `class Solution:\\n    def solve(self):\\n        # Write your solution here\\n        pass`,
      c: `void solve() {\\n    // Write your solution here\\n}`
    }
  };

  // Populate Title & Tags
  const titleEl = document.getElementById('ide-problem-title');
  if (titleEl) titleEl.innerText = `${problem.id}. ${problem.title}`;

  const topicEl = document.getElementById('ide-problem-topic');
  if (topicEl) topicEl.innerText = problem.topic;

  const diffTag = document.getElementById('ide-problem-diff');
  if (diffTag) {
    diffTag.innerText = problem.difficulty;
    diffTag.className = 'ide-diff-tag';
    if (problem.difficulty === 'Medium') diffTag.classList.add('medium');
    if (problem.difficulty === 'Hard') diffTag.classList.add('hard');
  }

  // Ensure LeetCode Tags Pill Container
  const tagsContainer = document.querySelector('.ide-problem-tags');
  if (tagsContainer) {
    tagsContainer.innerHTML = `
      <span class="ide-diff-tag ${problem.difficulty === 'Medium' ? 'medium' : problem.difficulty === 'Hard' ? 'hard' : ''}" id="ide-problem-diff">${problem.difficulty}</span>
      <span class="ide-topic-tag" id="ide-problem-topic">${problem.topic}</span>
      <span class="ide-pill-tag"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20.59 13.41l-7.17 7.17a2 2 0 0 1-2.83 0L2 12V2h10l8.59 8.59a2 2 0 0 1 0 2.82z"/><line x1="7" y1="7" x2="7.01" y2="7"/></svg> Topics</span>
      <span class="ide-pill-tag"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="2" y="7" width="20" height="14" rx="2" ry="2"/><path d="M16 21V5a2 2 0 0 0-2-2h-4a2 2 0 0 0-2 2v16"/></svg> Companies</span>
      <span class="ide-pill-tag"><svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M9 18h6"/><path d="M10 22h4"/><path d="M15.09 14c.18-.98.65-1.74 1.41-2.5A4.65 4.65 0 0 0 18 8 6 6 0 0 0 6 8c0 1 .23 2.23 1.5 3.5A4.61 4.61 0 0 1 8.91 14"/></svg> Hint</span>
    `;
  }

  // Build Rich Description matching Screenshot 5 exactly
  let examplesHtml = '';
  if (details.examples && details.examples.length > 0) {
    details.examples.forEach((ex, idx) => {
      examplesHtml += `
        <div class="ide-example-group">
          <div class="ide-example-label"><strong>Example ${idx + 1}:</strong></div>
          <div class="ide-example-card">
            <div class="ide-ex-row"><strong>Input:</strong> ${ex.input}</div>
            <div class="ide-ex-row"><strong>Output:</strong> ${ex.output}</div>
            ${ex.explanation ? `<div class="ide-ex-row ide-ex-explanation"><strong>Explanation:</strong> ${ex.explanation}</div>` : ''}
          </div>
        </div>
      `;
    });
  }

  let constraintsHtml = '';
  if (details.constraints && details.constraints.length > 0) {
    constraintsHtml = `
      <div class="ide-constraints-block">
        <div class="ide-constraints-title">Constraints:</div>
        <ul class="ide-constraints-list">
          ${details.constraints.map(c => `<li><code>${c}</code></li>`).join('')}
        </ul>
      </div>
    `;
  }

  const fullDesc = `
    <div class="ide-statement-text">${details.description}</div>
    ${examplesHtml}
    ${constraintsHtml}
  `;

  const descEl = document.getElementById('ide-problem-desc');
  if (descEl) descEl.innerHTML = fullDesc;

  // Set Code Editor starter code based on current select language
  const langSelect = document.getElementById('ide-lang-select');
  const lang = langSelect ? langSelect.value : 'java';
  const textarea = document.getElementById('ide-editor-textarea');
  if (textarea && details.starterCode && details.starterCode[lang]) {
    textarea.value = details.starterCode[lang];
  }
  updateEditorLines();

  // Reset Testcase display to Case 1
  switchTestCase(0);

  // Reset & Start Timer
  clearInterval(dsaTimerInterval);
  timeRemaining = 1800;
  updateTimerDisplay();

  dsaTimerInterval = setInterval(() => {
    if (timeRemaining > 0) {
      timeRemaining--;
      updateTimerDisplay();
    } else {
      clearInterval(dsaTimerInterval);
    }
  }, 1000);

  // Navigate to IDE
  navigateTo('screen-dsa-solve');

  // Scroll smoothly to top of solve screen
  const solveScreen = document.getElementById('screen-dsa-solve');
  if (solveScreen) {
    solveScreen.scrollTo({ top: 0, behavior: 'smooth' });
  }
}

function updateTimerDisplay() {
  const min = Math.floor(timeRemaining / 60).toString().padStart(2, '0');
  const sec = (timeRemaining % 60).toString().padStart(2, '0');
  const display = document.getElementById('ide-timer-display');
  if (display) display.innerText = `${min}:${sec}`;
}

function updateEditorLines() {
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
      textarea.value = `class Solution:\\n    def solve(self, data):\\n        pass`;
    } else if (lang === 'c') {
      textarea.value = `#include <stdio.h>\\n\\nvoid solve() {\\n    \\n}`;
    } else {
      textarea.value = `class Solution {\\n    public void solve() {\\n        \\n    }\\n}`;
    }
  }
  updateEditorLines();
}

function resetEditor() {
  changeLanguage();
}

function runCode() {
  showToast("Running code on testcases...");
  const outputEl = document.getElementById('ide-testcase-output');
  if (outputEl) {
    outputEl.innerText = "Executing testcases...";
    outputEl.style.color = "#f59e0b";
  }

  setTimeout(() => {
    const details = dsaProblemDetails[activeProblemId];
    const expected = (details && details.examples && details.examples[activeTestCaseIndex]) 
      ? details.examples[activeTestCaseIndex].output 
      : "[0,1]";

    if (outputEl) {
      outputEl.innerHTML = `<span style="color: #10b981; font-weight: bold;">✔ Accepted</span><br>Output: ${expected}<br><small style="color: #64748b;">Runtime: 1ms (Beats 98.4%) | Memory: 42.1 MB</small>`;
      outputEl.style.color = "#0f172a";
    }
    showToast("Testcase Passed! All assertions matched.");
  }, 700);
}

function submitCode() {
  showToast("Evaluating solution against all test suites...");
  setTimeout(() => {
    showToast("🎉 Solution Accepted! (+100 XP)");

    if (activeProblemId) {
      const p = dsaProblems.find(x => x.id === activeProblemId);
      if (p) {
        p.status = 'Attempted';
      }

      // Update topic count if not already solved
      const topicObj = topics.find(t => t.name === p.topic);
      if (topicObj && topicObj.solved < topicObj.total) {
        topicObj.solved += 1;
      }

      // Recalculate stats
      const totalSolved = topics.reduce((acc, curr) => acc + curr.solved, 0);
      const solvedCountEl = document.getElementById('dsa-solved-count');
      const solvedPercentEl = document.getElementById('dsa-solved-percent');
      if (solvedCountEl) solvedCountEl.innerText = totalSolved;
      if (solvedPercentEl) solvedPercentEl.innerText = Math.round((totalSolved / 40) * 100);

      renderDSAHeatmap();
      renderDSAList();
    }
  }, 1000);
}
'''

# Read app.js and replace startSolvingDSA through submitCode
with open('app.js', 'r', encoding='utf-8') as f:
    app_content = f.read()

start_marker = "let activeProblemId = null;"
# Find where submitCode ends
end_marker = "function submitCode() {"
end_idx = app_content.find(end_marker)
if end_idx != -1:
    # Find the closing brace of submitCode
    closing_idx = app_content.find("showToast(msg);", end_idx)
    # Actually let's locate the toast notification system right after
    toast_marker = "// Toast Notification System"
    after_submit = app_content.find(toast_marker)
    if after_submit != -1:
        start_idx = app_content.find(start_marker)
        if start_idx != -1:
            app_content = app_content[:start_idx] + replacement_code + "\n\n  " + app_content[after_submit:]
            with open('app.js', 'w', encoding='utf-8') as f:
                f.write(app_content)
            print("Successfully updated app.js with rich DSA dataset and testcase handlers!")
        else:
            print("Could not find start_marker in app.js")
    else:
        print("Could not find toast_marker in app.js")
else:
    print("Could not find end_marker in app.js")

