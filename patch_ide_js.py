js_content = """
// ==========================================
// IDE LOGIC
// ==========================================

let activeProblemId = null;
let timerInterval = null;
let timeRemaining = 1800; // 30 minutes in seconds

function startSolvingDSA(problemId) {
  activeProblemId = problemId;
  const problem = dsaProblems.find(p => p.id === problemId);
  if (!problem) return;
  
  // Populate UI
  document.getElementById('ide-problem-title').innerText = problem.title;
  document.getElementById('ide-problem-topic').innerText = problem.topic;
  
  const diffTag = document.getElementById('ide-problem-diff');
  diffTag.innerText = problem.difficulty;
  diffTag.className = 'ide-diff-tag';
  if (problem.difficulty === 'Medium') diffTag.classList.add('medium');
  if (problem.difficulty === 'Hard') diffTag.classList.add('hard');
  
  // Populate dummy descriptions based on topic
  let desc = `Given the required inputs, write an algorithm to solve the <b>${problem.title}</b> problem.<br><br><b>Example 1:</b><br>Input: data = [...]<br>Output: result<br><br><b>Constraints:</b><br>- 1 <= data.length <= 10^4`;
  document.getElementById('ide-problem-desc').innerHTML = desc;
  
  // Reset Timer
  clearInterval(timerInterval);
  timeRemaining = 1800;
  updateTimerDisplay();
  
  // Start Timer
  timerInterval = setInterval(() => {
    if (timeRemaining > 0) {
      timeRemaining--;
      updateTimerDisplay();
    } else {
      clearInterval(timerInterval);
    }
  }, 1000);
  
  // Navigate
  navigateTo('screen-dsa-solve');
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
  
  if (lang === 'python') {
    textarea.value = `class Solution:\\n    def solve(self, data):\\n        pass`;
  } else if (lang === 'c') {
    textarea.value = `#include <stdio.h>\\n\\nvoid solve() {\\n    \\n}`;
  } else {
    textarea.value = `class Solution {\\n    public void solve() {\\n        \\n    }\\n}`;
  }
  updateEditorLines();
}

function resetEditor() {
  changeLanguage();
}

function runCode() {
  showToast("Running code on testcases...");
  setTimeout(() => {
    document.getElementById('ide-testcase-output').innerText = "Running...\\nSuccess!";
    document.getElementById('ide-testcase-output').style.color = "#10b981";
  }, 1000);
}

function submitCode() {
  showToast("Submitting solution...");
  setTimeout(() => {
    showToast("Solution Accepted! (+10 XP)");
    
    // Update local state if needed
    if (activeProblemId) {
      const p = dsaProblems.find(x => x.id === activeProblemId);
      if (p) p.status = 'Attempted'; // Mark as attempted
    }
  }, 1500);
}

// Modify the old "Start Solving" button generator in renderDSAList
// Needs to be hooked dynamically or replaced using patch logic.
"""

with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

# Replace the button onclick in renderDSAList
old_btn = """onclick="showToast('Loading IDE for ${q.title}...')\""""
new_btn = """onclick="startSolvingDSA(${q.id})\""""
app_js = app_js.replace(old_btn, new_btn)

app_js += "\n" + js_content

with open("app.js", "w", encoding="utf-8") as f:
    f.write(app_js)

print("Patched app.js with IDE logic")
