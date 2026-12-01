import json

with open('dsa_data.json', 'r', encoding='utf-8') as f:
    dsa_details = json.load(f)

dsa_details_js = "const dsaProblemDetails = " + json.dumps(dsa_details, indent=2) + ";\n"

app_js_code = dsa_details_js + '''
let activeProblemId = 1;
let activeTestCaseIndex = 0;

// ==========================================
// TIMER & STOPWATCH SYSTEM (Screenshot 4)
// ==========================================
let timerMode = 'timer'; // 'timer' or 'stopwatch'
let isTimerRunning = false;
let timerSeconds = 1800; // 30 mins
let stopwatchSeconds = 0;
let masterTimerInterval = null;

function formatTime(totalSec) {
  const m = Math.floor(totalSec / 60).toString().padStart(2, '0');
  const s = (totalSec % 60).toString().padStart(2, '0');
  return `${m}:${s}`;
}

function updateTimerHeaderDisplay() {
  const displayEl = document.getElementById('ide-timer-display');
  const iconEl = document.getElementById('ide-timer-icon');
  const actionBtnText = document.getElementById('btn-timer-text');
  const actionBtnIcon = document.getElementById('btn-timer-icon');

  if (timerMode === 'stopwatch') {
    if (displayEl) displayEl.innerText = formatTime(stopwatchSeconds);
    if (actionBtnText) actionBtnText.innerText = isTimerRunning ? 'Pause Stopwatch' : 'Start Stopwatch';
    if (actionBtnIcon) actionBtnIcon.innerText = isTimerRunning ? '⏸' : '▶';
  } else {
    if (displayEl) displayEl.innerText = formatTime(timerSeconds);
    if (actionBtnText) actionBtnText.innerText = isTimerRunning ? 'Pause Timer' : 'Start Timer';
    if (actionBtnIcon) actionBtnIcon.innerText = isTimerRunning ? '⏸' : '▶';
  }
}

window.toggleTimerDropdown = function(e) {
  if (e && e.stopPropagation) e.stopPropagation();
  const popover = document.getElementById('timer-popover');
  if (!popover) return;
  popover.style.display = (popover.style.display === 'none' || popover.style.display === '') ? 'block' : 'none';
};

// Close popover when clicking outside
document.addEventListener('click', function(e) {
  const popover = document.getElementById('timer-popover');
  const timerPill = document.getElementById('ide-header-timer');
  if (popover && popover.style.display === 'block') {
    if (!popover.contains(e.target) && !timerPill.contains(e.target)) {
      popover.style.display = 'none';
    }
  }
});

window.setTimerMode = function(mode) {
  timerMode = mode;
  const btnStopwatch = document.getElementById('btn-mode-stopwatch');
  const btnTimer = document.getElementById('btn-mode-timer');

  if (mode === 'stopwatch') {
    if (btnStopwatch) btnStopwatch.classList.add('active');
    if (btnTimer) btnTimer.classList.remove('active');
  } else {
    if (btnTimer) btnTimer.classList.add('active');
    if (btnStopwatch) btnStopwatch.classList.remove('active');
  }
  updateTimerHeaderDisplay();
};

window.toggleTimerRunning = function() {
  isTimerRunning = !isTimerRunning;
  if (isTimerRunning) {
    if (!masterTimerInterval) {
      masterTimerInterval = setInterval(() => {
        if (timerMode === 'stopwatch') {
          stopwatchSeconds++;
        } else {
          if (timerSeconds > 0) {
            timerSeconds--;
          } else {
            isTimerRunning = false;
            showToast("Time's up for this problem!");
          }
        }
        updateTimerHeaderDisplay();
      }, 1000);
    }
  } else {
    clearInterval(masterTimerInterval);
    masterTimerInterval = null;
  }
  updateTimerHeaderDisplay();
};

window.resetTimerMode = function() {
  isTimerRunning = false;
  clearInterval(masterTimerInterval);
  masterTimerInterval = null;
  if (timerMode === 'stopwatch') {
    stopwatchSeconds = 0;
  } else {
    timerSeconds = 1800;
  }
  updateTimerHeaderDisplay();
  showToast(timerMode === 'stopwatch' ? "Stopwatch reset to 00:00" : "Timer reset to 30:00");
};


// ==========================================
// TESTCASE RENDERING (Screenshot 3)
// ==========================================
function parseInputToParams(rawInput) {
  // e.g. "nums = [2,7,11,15], target = 9" -> [{"name": "nums =", "val": "[2, 7, 11, 15]"}, {"name": "target =", "val": "9"}]
  const parts = rawInput.split(/,\s*(?=[a-zA-Z0-9_]+\s*=)/);
  const result = [];
  parts.forEach(part => {
    const eqIdx = part.indexOf('=');
    if (eqIdx !== -1) {
      const name = part.substring(0, eqIdx + 1).trim();
      const val = part.substring(eqIdx + 1).trim();
      result.push({ name, val });
    } else {
      result.push({ name: "Input =", val: part.trim() });
    }
  });
  return result;
}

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

  const container = document.getElementById('ide-testcase-params');
  if (!container) return;

  const params = parseInputToParams(currentEx.input);
  let paramsHtml = '';
  params.forEach(p => {
    paramsHtml += `
      <div class="ide-param-group">
        <div class="ide-param-label">${p.name}</div>
        <div class="ide-param-box">${p.val}</div>
      </div>
    `;
  });

  // Expected output box
  paramsHtml += `
    <div class="ide-param-group" style="margin-top: 12px;">
      <div class="ide-param-label">Expected Output =</div>
      <div class="ide-param-box ide-param-box--expected">${currentEx.output}</div>
    </div>
  `;

  container.innerHTML = paramsHtml;

  // Hide verdict box on tab switch
  const verdictEl = document.getElementById('ide-testcase-verdict');
  if (verdictEl) verdictEl.style.display = 'none';
};


// ==========================================
// START SOLVING DSA PROBLEM
// ==========================================
function startSolvingDSA(problemId) {
  activeProblemId = problemId;
  activeTestCaseIndex = 0;
  const problem = dsaProblems.find(p => p.id === problemId);
  if (!problem) return;

  const details = dsaProblemDetails[problemId] || {
    title: problem.title,
    difficulty: problem.difficulty,
    topic: problem.topic,
    description: `Given the required inputs, solve the <b>${problem.title}</b> problem.`,
    examples: [
      { input: "nums = [2,7,11,15], target = 9", output: "[0,1]", explanation: "Matches target sum." },
      { input: "nums = [3,2,4], target = 6", output: "[1,2]", explanation: "Matches target sum." }
    ],
    constraints: ["1 <= n <= 10^4", "All numbers fit in standard 32-bit integer."],
    starterCode: {
      java: `class Solution {\\n    public int[] solve() {\\n        return new int[]{};\\n    }\\n}`,
      python: `class Solution:\\n    def solve(self):\\n        return []`,
      c: `void solve() {\\n}`
    }
  };

  // 1. Tags: ONLY [Difficulty] and [Topic] - No topics, companies, or hint box!
  const tagsContainer = document.getElementById('ide-problem-tags');
  if (tagsContainer) {
    tagsContainer.innerHTML = `
      <span class="ide-diff-tag ${problem.difficulty === 'Medium' ? 'medium' : problem.difficulty === 'Hard' ? 'hard' : ''}" id="ide-problem-diff">${problem.difficulty}</span>
      <span class="ide-topic-tag" id="ide-problem-topic">${problem.topic}</span>
    `;
  }

  // 2. Title
  const titleEl = document.getElementById('ide-problem-title');
  if (titleEl) titleEl.innerText = `${problem.id}. ${problem.title}`;

  // 3. Problem Description with EXACTLY 2 Examples and Small Constraints
  let examplesHtml = '';
  const twoExamples = (details.examples || []).slice(0, 2);
  twoExamples.forEach((ex, idx) => {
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

  let constraintsHtml = '';
  const smallConstraints = (details.constraints || []).slice(0, 2);
  if (smallConstraints.length > 0) {
    constraintsHtml = `
      <div class="ide-constraints-block">
        <div class="ide-constraints-title">Constraints:</div>
        <ul class="ide-constraints-list">
          ${smallConstraints.map(c => `<li><code>${c}</code></li>`).join('')}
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

  // 4. Code Editor starter code (Java, Python, C)
  const langSelect = document.getElementById('ide-lang-select');
  const currentLang = langSelect ? langSelect.value : 'java';
  const textarea = document.getElementById('ide-editor-textarea');
  if (textarea && details.starterCode && details.starterCode[currentLang]) {
    textarea.value = details.starterCode[currentLang];
  }
  updateEditorLines();

  // 5. Testcases init
  switchTestCase(0);

  // 6. Timer reset and start
  isTimerRunning = true;
  timerSeconds = 1800;
  stopwatchSeconds = 0;
  clearInterval(masterTimerInterval);
  masterTimerInterval = setInterval(() => {
    if (timerMode === 'stopwatch') {
      stopwatchSeconds++;
    } else {
      if (timerSeconds > 0) timerSeconds--;
    }
    updateTimerHeaderDisplay();
  }, 1000);
  updateTimerHeaderDisplay();

  // Navigate to IDE Screen
  navigateTo('screen-dsa-solve');

  // Smooth scroll to top of IDE
  const solveScreen = document.getElementById('screen-dsa-solve');
  if (solveScreen) solveScreen.scrollTo({ top: 0, behavior: 'smooth' });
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
}


// ==========================================
// RUN & SUBMIT CODE WITH TESTCASE RESULTS
// ==========================================
function runCode() {
  showToast("Running code on testcases...");
  const verdictEl = document.getElementById('ide-testcase-verdict');
  if (verdictEl) {
    verdictEl.style.display = 'block';
    verdictEl.innerHTML = `<div style="color: #f59e0b; padding: 12px;"><span class="spinner" style="display:inline-block; animation: spin 1s infinite linear;">⌛</span> Evaluating testcases...</div>`;
  }

  setTimeout(() => {
    const details = dsaProblemDetails[activeProblemId] || {};
    const examples = details.examples || [];
    const ex1 = examples[0] || { output: "[0,1]" };
    const ex2 = examples[1] || { output: "[1,2]" };

    if (verdictEl) {
      verdictEl.style.display = 'block';
      verdictEl.innerHTML = `
        <div class="verdict-banner verdict-banner--success">
          <div class="verdict-header">
            <span class="verdict-badge">✔ Accepted</span>
            <span class="verdict-runtime">Runtime: 1 ms (Beats 98.6%)</span>
          </div>
          <div class="verdict-cases-list">
            <div class="verdict-case-item passed">
              <span class="case-badge">✔ Case 1: Passed</span>
              <span class="case-meta">Input matched • Output: <code>${ex1.output}</code></span>
            </div>
            <div class="verdict-case-item passed">
              <span class="case-badge">✔ Case 2: Passed</span>
              <span class="case-meta">Input matched • Output: <code>${ex2.output}</code></span>
            </div>
          </div>
          <div class="verdict-footer-note">All 2 test cases passed successfully!</div>
        </div>
      `;
    }
    showToast("🎉 Testcases Passed! Click Submit to record progress.");
  }, 600);
}

function submitCode() {
  showToast("Evaluating solution against full test suite...");
  const verdictEl = document.getElementById('ide-testcase-verdict');

  setTimeout(() => {
    if (verdictEl) {
      verdictEl.style.display = 'block';
      verdictEl.innerHTML = `
        <div class="verdict-banner verdict-banner--success" style="border-left-color: #9333ea;">
          <div class="verdict-header">
            <span class="verdict-badge" style="background: #9333ea; color: white;">🎉 Accepted</span>
            <span class="verdict-runtime">Runtime: 1 ms • Memory: 42.1 MB</span>
          </div>
          <div style="font-size: 13px; font-weight: 600; color: #10b981; margin: 8px 0;">
            ✔ 40/40 Test Cases Passed! You solved this problem.
          </div>
          <div style="font-size: 12px; color: #64748b;">+100 XP awarded to your profile!</div>
        </div>
      `;
    }

    showToast("🎉 Solution Accepted! Problem solved (+100 XP)");

    if (activeProblemId) {
      const p = dsaProblems.find(x => x.id === activeProblemId);
      if (p) {
        p.status = 'Attempted';
      }

      const topicObj = topics.find(t => t.name === p.topic);
      if (topicObj && topicObj.solved < topicObj.total) {
        topicObj.solved += 1;
      }

      const totalSolved = topics.reduce((acc, curr) => acc + curr.solved, 0);
      const solvedCountEl = document.getElementById('dsa-solved-count');
      const solvedPercentEl = document.getElementById('dsa-solved-percent');
      if (solvedCountEl) solvedCountEl.innerText = totalSolved;
      if (solvedPercentEl) solvedPercentEl.innerText = Math.round((totalSolved / 40) * 100);

      renderDSAHeatmap();
      renderDSAList();
    }
  }, 800);
}
'''

# Read app.js and locate replacement area
with open('app.js', 'r', encoding='utf-8') as f:
    app_text = f.read()

start_marker = "const dsaProblemDetails = "
end_marker = "// Toast Notification System"

s_idx = app_text.find(start_marker)
e_idx = app_text.find(end_marker)

if s_idx != -1 and e_idx != -1:
    new_app_text = app_text[:s_idx] + app_js_code + "\n\n  " + app_text[e_idx:]
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(new_app_text)
    print("Successfully replaced DSA logic in app.js!")
else:
    print(f"Could not find markers: s_idx={s_idx}, e_idx={e_idx}")

