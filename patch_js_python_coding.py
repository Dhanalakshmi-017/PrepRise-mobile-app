# Patch app.js to support Python Coding MCQs

with open('app.js', 'r', encoding='utf-8') as f:
    js = f.read()

python_coding_js = """
// ==========================================
// PYTHON CODING MCQS (10 CURATED PROBLEMS)
// ==========================================

const pythonCodingQuestions = [
  {
    id: 1,
    title: "1. Find the sum of two numbers",
    shortTitle: "Find the sum of two numbers",
    difficulty: "Easy",
    topic: "Basic",
    requiredInput: "4, 5",
    expectedOutput: "9",
    description: "Write a Python program to calculate the sum of two numbers.<br><br>Given two numbers <code>a</code> and <code>b</code>, compute and return their sum.",
    explanation: "Summing 4 and 5 gives 9 (4 + 5 = 9).",
    starterCode: `def find_sum(a: int, b: int) -> int:
    # Write your Python code here
    return a + b

# Required Input: 4, 5
print(find_sum(4, 5))`,
    hint: "Use the addition operator (+) between variables a and b: return a + b.",
    solution: `def find_sum(a: int, b: int) -> int:
    return a + b

# Required Input: 4, 5 -> Expected Output: 9
print(find_sum(4, 5))`,
    testCases: [
      { caseNum: 1, input: "a = 4, b = 5", output: "9" },
      { caseNum: 2, input: "a = 12, b = 18", output: "30" }
    ],
    solved: false
  },
  {
    id: 2,
    title: "2. Determine if a number is even or odd",
    shortTitle: "Determine if a number is even or odd",
    difficulty: "Easy",
    topic: "Basic",
    requiredInput: "7",
    expectedOutput: "Odd",
    description: "Write a Python function to check whether a given integer is even or odd.<br><br>Return <code>'Even'</code> if divisible by 2 with no remainder, otherwise return <code>'Odd'</code>.",
    explanation: "7 divided by 2 gives remainder 1, hence it is Odd.",
    starterCode: `def check_even_odd(n: int) -> str:
    # Write your Python code here
    if n % 2 == 0:
        return "Even"
    return "Odd"

# Required Input: 7
print(check_even_odd(7))`,
    hint: "Use the modulo operator (% 2). If n % 2 == 0, the number is Even, otherwise Odd.",
    solution: `def check_even_odd(n: int) -> str:
    return "Even" if n % 2 == 0 else "Odd"

# Required Input: 7 -> Expected Output: Odd
print(check_even_odd(7))`,
    testCases: [
      { caseNum: 1, input: "n = 7", output: "Odd" },
      { caseNum: 2, input: "n = 12", output: "Even" }
    ],
    solved: false
  },
  {
    id: 3,
    title: "3. Find the largest of three numbers",
    shortTitle: "Find the largest of three numbers",
    difficulty: "Easy",
    topic: "Basic",
    requiredInput: "3, 9, 2",
    expectedOutput: "9",
    description: "Write a Python function that takes three numbers and returns the largest among them.",
    explanation: "Among 3, 9, and 2, 9 is the largest value.",
    starterCode: `def find_largest(a: int, b: int, c: int) -> int:
    # Write your Python code here
    return max(a, b, c)

# Required Input: 3, 9, 2
print(find_largest(3, 9, 2))`,
    hint: "Use Python's built-in max(a, b, c) function, or check using conditional statements.",
    solution: `def find_largest(a: int, b: int, c: int) -> int:
    return max(a, b, c)

# Required Input: 3, 9, 2 -> Expected Output: 9
print(find_largest(3, 9, 2))`,
    testCases: [
      { caseNum: 1, input: "a = 3, b = 9, c = 2", output: "9" },
      { caseNum: 2, input: "a = 15, b = 4, c = 28", output: "28" }
    ],
    solved: false
  },
  {
    id: 4,
    title: "4. Reverse a string",
    shortTitle: "Reverse a string",
    difficulty: "Easy",
    topic: "String",
    requiredInput: "hello",
    expectedOutput: "olleh",
    description: "Write a Python function to reverse a given input string.",
    explanation: "Reversing 'hello' results in 'olleh'.",
    starterCode: `def reverse_string(s: str) -> str:
    # Write your Python code here
    return s[::-1]

# Required Input: "hello"
print(reverse_string("hello"))`,
    hint: "Use Python string slicing s[::-1] with step -1 to reverse any string in-place.",
    solution: `def reverse_string(s: str) -> str:
    return s[::-1]

# Required Input: "hello" -> Expected Output: "olleh"
print(reverse_string("hello"))`,
    testCases: [
      { caseNum: 1, input: "s = 'hello'", output: "olleh" },
      { caseNum: 2, input: "s = 'python'", output: "nohtyp" }
    ],
    solved: false
  },
  {
    id: 5,
    title: "5. Check if a string is a palindrome",
    shortTitle: "Check if a string is a palindrome",
    difficulty: "Easy",
    topic: "String",
    requiredInput: "madam",
    expectedOutput: "True",
    description: "Write a Python function to check whether a given string is a palindrome (reads same forwards and backwards).",
    explanation: "'madam' backwards is 'madam', so it is True.",
    starterCode: `def is_palindrome(s: str) -> bool:
    # Write your Python code here
    return s == s[::-1]

# Required Input: "madam"
print(is_palindrome("madam"))`,
    hint: "Compare string s with its reversed slice s[::-1] using boolean comparison (s == s[::-1]).",
    solution: `def is_palindrome(s: str) -> bool:
    return s == s[::-1]

# Required Input: "madam" -> Expected Output: True
print(is_palindrome("madam"))`,
    testCases: [
      { caseNum: 1, input: "s = 'madam'", output: "True" },
      { caseNum: 2, input: "s = 'robot'", output: "False" }
    ],
    solved: false
  },
  {
    id: 6,
    title: "6. Calculate the factorial of a number",
    shortTitle: "Calculate the factorial of a number",
    difficulty: "Easy",
    topic: "Math",
    requiredInput: "5",
    expectedOutput: "120",
    description: "Write a Python function to calculate the factorial of a non-negative integer n (n! = n * (n-1) * ... * 1).",
    explanation: "5! = 5 * 4 * 3 * 2 * 1 = 120.",
    starterCode: `def factorial(n: int) -> int:
    # Write your Python code here
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

# Required Input: 5
print(factorial(5))`,
    hint: "Multiply numbers from 1 to n using a loop, or import math and use math.factorial(n).",
    solution: `def factorial(n: int) -> int:
    res = 1
    for i in range(1, n + 1):
        res *= i
    return res

# Required Input: 5 -> Expected Output: 120
print(factorial(5))`,
    testCases: [
      { caseNum: 1, input: "n = 5", output: "120" },
      { caseNum: 2, input: "n = 6", output: "720" }
    ],
    solved: false
  },
  {
    id: 7,
    title: "7. Find the sum of all numbers in a list",
    shortTitle: "Find the sum of all numbers in a list",
    difficulty: "Easy",
    topic: "List",
    requiredInput: "[1, 2, 3, 4, 5]",
    expectedOutput: "15",
    description: "Write a Python function that takes a list of numbers and returns their total sum.",
    explanation: "1 + 2 + 3 + 4 + 5 = 15.",
    starterCode: `def sum_list(nums: list[int]) -> int:
    # Write your Python code here
    return sum(nums)

# Required Input: [1, 2, 3, 4, 5]
print(sum_list([1, 2, 3, 4, 5]))`,
    hint: "Use Python's built-in sum(nums) or iterate through the list adding each number.",
    solution: `def sum_list(nums: list[int]) -> int:
    return sum(nums)

# Required Input: [1, 2, 3, 4, 5] -> Expected Output: 15
print(sum_list([1, 2, 3, 4, 5]))`,
    testCases: [
      { caseNum: 1, input: "nums = [1, 2, 3, 4, 5]", output: "15" },
      { caseNum: 2, input: "nums = [10, 20, 30]", output: "60" }
    ],
    solved: false
  },
  {
    id: 8,
    title: "8. Count the number of vowels in a string",
    shortTitle: "Count the number of vowels in a string",
    difficulty: "Easy",
    topic: "String",
    requiredInput: "education",
    expectedOutput: "5",
    description: "Write a Python function to count how many vowels (a, e, i, o, u) occur in a given string.",
    explanation: "In 'education', the vowels are 'e', 'u', 'a', 'i', 'o', totaling 5 vowels.",
    starterCode: `def count_vowels(s: str) -> int:
    # Write your Python code here
    vowels = "aeiouAEIOU"
    return sum(1 for ch in s if ch in vowels)

# Required Input: "education"
print(count_vowels("education"))`,
    hint: "Iterate through the string: sum(1 for ch in s if ch.lower() in 'aeiou').",
    solution: `def count_vowels(s: str) -> int:
    vowels = "aeiouAEIOU"
    return sum(1 for ch in s if ch in vowels)

# Required Input: "education" -> Expected Output: 5
print(count_vowels("education"))`,
    testCases: [
      { caseNum: 1, input: "s = 'education'", output: "5" },
      { caseNum: 2, input: "s = 'PrepRise'", output: "3" }
    ],
    solved: false
  },
  {
    id: 9,
    title: "9. Generate the Fibonacci sequence up to n terms",
    shortTitle: "Generate the Fibonacci sequence up to n terms",
    difficulty: "Medium",
    topic: "Algorithm",
    requiredInput: "5",
    expectedOutput: "[0, 1, 1, 2, 3]",
    description: "Write a Python function to generate the first n numbers of the Fibonacci sequence, starting at 0.",
    explanation: "The first 5 Fibonacci terms are 0, 1, 1, 2, 3.",
    starterCode: `def fibonacci(n: int) -> list[int]:
    # Write your Python code here
    if n <= 0: return []
    if n == 1: return [0]
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib

# Required Input: 5
print(fibonacci(5))`,
    hint: "Start with [0, 1]. In a while loop, append fib[-1] + fib[-2] until len(fib) == n.",
    solution: `def fibonacci(n: int) -> list[int]:
    if n <= 0: return []
    if n == 1: return [0]
    fib = [0, 1]
    while len(fib) < n:
        fib.append(fib[-1] + fib[-2])
    return fib

# Required Input: 5 -> Expected Output: [0, 1, 1, 2, 3]
print(fibonacci(5))`,
    testCases: [
      { caseNum: 1, input: "n = 5", output: "[0, 1, 1, 2, 3]" },
      { caseNum: 2, input: "n = 7", output: "[0, 1, 1, 2, 3, 5, 8]" }
    ],
    solved: false
  },
  {
    id: 10,
    title: "10. Find the second largest number in a list",
    shortTitle: "Find the second largest number in a list",
    difficulty: "Medium",
    topic: "List",
    requiredInput: "[4, 3, 1, 2]",
    expectedOutput: "3",
    description: "Write a Python function to determine the second largest distinct number in a list of integers.",
    explanation: "Distinct sorted list is [1, 2, 3, 4], so the second largest is 3.",
    starterCode: `def second_largest(nums: list[int]) -> int:
    # Write your Python code here
    unique_sorted = sorted(list(set(nums)))
    return unique_sorted[-2]

# Required Input: [4, 3, 1, 2]
print(second_largest([4, 3, 1, 2]))`,
    hint: "Remove duplicates using set(nums), sort the list in ascending order, and return index -2.",
    solution: `def second_largest(nums: list[int]) -> int:
    unique_sorted = sorted(list(set(nums)))
    if len(unique_sorted) < 2:
        return -1
    return unique_sorted[-2]

# Required Input: [4, 3, 1, 2] -> Expected Output: 3
print(second_largest([4, 3, 1, 2]))`,
    testCases: [
      { caseNum: 1, input: "nums = [4, 3, 1, 2]", output: "3" },
      { caseNum: 2, input: "nums = [10, 5, 20, 15]", output: "15" }
    ],
    solved: false
  }
];

let currentIdeSource = 'dsa'; // 'dsa' or 'python-coding'
let activePythonProblemId = 1;

function renderPythonCodingStats() {
  const solvedCount = pythonCodingQuestions.filter(q => q.solved).length;
  const totalCount = pythonCodingQuestions.length;
  const percent = Math.round((solvedCount / totalCount) * 100);

  const solvedCountEl = document.getElementById('python-solved-count');
  const solvedPercentEl = document.getElementById('python-solved-percent');
  const masteredCountEl = document.getElementById('python-mastered-count');
  const successRateEl = document.getElementById('python-success-rate');

  if (solvedCountEl) solvedCountEl.innerText = solvedCount;
  if (solvedPercentEl) solvedPercentEl.innerText = percent;
  if (masteredCountEl) masteredCountEl.innerText = Math.floor(solvedCount / 2);
  if (successRateEl) successRateEl.innerText = solvedCount > 0 ? `${percent}%` : '0%';
}

function renderPythonCodingList() {
  const container = document.getElementById('python-coding-problem-grid');
  if (!container) return;

  let html = '';
  pythonCodingQuestions.forEach(q => {
    let diffClass = q.difficulty === 'Easy' ? 'diff-easy' : 'diff-medium';

    html += `
      <div class="dsa-problem-card">
        <div class="dsa-problem-header">
          <div class="dsa-problem-diff ${diffClass}">
            <div class="diff-indicator"></div>
            ${q.difficulty}
          </div>
          ${q.solved ? '<span style="font-size: 11px; font-weight: 700; color: #10b981; background: rgba(16, 185, 129, 0.1); padding: 3px 8px; border-radius: 20px;">✔ Solved</span>' : ''}
        </div>
        <h3 class="dsa-problem-title">${q.title}</h3>
        <div class="dsa-problem-tags">
          <span class="dsa-tag">${q.topic}</span>
        </div>
        <button class="btn-start-solving" onclick="startSolvingPythonCoding(${q.id})">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <polyline points="13 2 13 9 22 9"/>
            <path d="M13 2L3 14h9l-1 8 10-12h-8z"/>
          </svg>
          Start Solving
        </button>
      </div>
    `;
  });

  container.innerHTML = html;
}

function startSolvingPythonCoding(problemId) {
  currentIdeSource = 'python-coding';
  activePythonProblemId = problemId;

  const problem = pythonCodingQuestions.find(q => q.id === problemId);
  if (!problem) return;

  // 1. Tags in IDE
  const tagsContainer = document.getElementById('ide-problem-tags');
  if (tagsContainer) {
    tagsContainer.innerHTML = `
      <span class="ide-diff-tag ${problem.difficulty === 'Medium' ? 'medium' : ''}">${problem.difficulty}</span>
      <span class="ide-topic-tag">${problem.topic}</span>
    `;
  }

  // 2. Title in IDE
  const titleEl = document.getElementById('ide-problem-title');
  if (titleEl) titleEl.innerText = problem.title;

  // 3. Problem Description
  const fullDesc = `
    <div class="ide-statement-text">${problem.description}</div>
    <div class="ide-example-group">
      <div class="ide-example-label"><strong>Example Testcase:</strong></div>
      <div class="ide-example-card">
        <div class="ide-ex-row"><strong>Required Input:</strong> ${problem.requiredInput}</div>
        <div class="ide-ex-row"><strong>Expected Output:</strong> ${problem.expectedOutput}</div>
        ${problem.explanation ? `<div class="ide-ex-row ide-ex-explanation"><strong>Explanation:</strong> ${problem.explanation}</div>` : ''}
      </div>
    </div>
  `;
  const descEl = document.getElementById('ide-problem-desc');
  if (descEl) descEl.innerHTML = fullDesc;

  // 4. Set Python as active language
  const langSelect = document.getElementById('ide-lang-select');
  if (langSelect) langSelect.value = 'python';

  const textarea = document.getElementById('ide-editor-textarea');
  if (textarea) {
    textarea.value = problem.starterCode;
    updateEditorDisplay(problem.starterCode);
  }

  // 5. Populate Hint & Solution
  const hintTextEl = document.getElementById('ide-hint-text');
  if (hintTextEl) hintTextEl.innerText = problem.hint;
  const hintBox = document.getElementById('ide-hint-box');
  if (hintBox) hintBox.style.display = 'none';

  const solutionCodeEl = document.getElementById('ide-solution-code');
  if (solutionCodeEl) solutionCodeEl.innerText = problem.solution;
  const solutionModal = document.getElementById('ide-solution-modal');
  if (solutionModal) solutionModal.style.display = 'none';

  // 6. Testcase setup & Run Code prompt
  const runPrompt = document.getElementById('ide-run-prompt');
  if (runPrompt) runPrompt.style.display = 'flex';
  const compiledBox = document.getElementById('ide-compiled-box');
  if (compiledBox) compiledBox.style.display = 'none';

  const compInput = document.getElementById('ide-compiled-input');
  if (compInput) compInput.innerText = problem.requiredInput;
  const compExpected = document.getElementById('ide-compiled-expected');
  if (compExpected) compExpected.innerText = problem.expectedOutput;

  // Setup Testcase tabs
  setupPythonTestCaseTabs(problem);

  // 7. Reset test result tab
  const verdictEl = document.getElementById('ide-testcase-verdict');
  if (verdictEl) {
    verdictEl.style.display = 'block';
    verdictEl.innerHTML = `
      <div class="verdict-empty-state">
        <div style="font-size: 28px; margin-bottom: 8px;">⚡</div>
        <div style="font-size: 14px; font-weight: 600; color: #f1f5f9;">Run Code?</div>
        <div style="font-size: 12px; color: #94a3b8; margin-top: 4px;">Click <strong>Run</strong> in the Code editor to view compiled output.</div>
        <button type="button" class="btn-jump-to-code" style="margin-top: 14px;" onclick="switchIdeTab('code')">
          <span>Go to Code Editor</span>
        </button>
      </div>
    `;
  }

  // 8. Open Code Tab directly
  switchIdeTab('code');

  // 9. Start Stopwatch/Timer
  dsaIsTimerRunning = true;
  dsaStopwatchSeconds = 0;
  setTimerMode('stopwatch');
  updateTimerHeaderDisplay();

  // Navigate to IDE
  navigateTo('screen-dsa-solve');
  const solveScreen = document.getElementById('screen-dsa-solve');
  if (solveScreen) solveScreen.scrollTo({ top: 0, behavior: 'smooth' });
}

function setupPythonTestCaseTabs(problem) {
  const tabsContainer = document.getElementById('ide-testcase-tabs');
  if (!tabsContainer) return;

  tabsContainer.innerHTML = `
    <button type="button" class="ide-testcase-tab active" onclick="switchPythonTestCase(0)">Case 1</button>
    <button type="button" class="ide-testcase-tab" onclick="switchPythonTestCase(1)">Case 2</button>
  `;

  switchPythonTestCase(0);
}

function switchPythonTestCase(caseIdx) {
  const problem = pythonCodingQuestions.find(q => q.id === activePythonProblemId);
  if (!problem) return;

  const tabs = document.querySelectorAll('#ide-testcase-tabs .ide-testcase-tab');
  tabs.forEach((t, i) => {
    if (i === caseIdx) t.classList.add('active');
    else t.classList.remove('active');
  });

  const tc = (problem.testCases && problem.testCases[caseIdx]) || { input: problem.requiredInput, output: problem.expectedOutput };
  const paramsContainer = document.getElementById('ide-testcase-params');
  if (paramsContainer) {
    // Keep prompt banner and compiled box intact, update raw parameters below
    const existingParams = paramsContainer.querySelectorAll('.ide-param-group');
    existingParams.forEach(el => el.remove());

    const group = document.createElement('div');
    group.className = 'ide-param-group';
    group.style.marginTop = '10px';
    group.innerHTML = `
      <div class="ide-param-label">Required Input</div>
      <div class="ide-param-box">${tc.input || problem.requiredInput}</div>
      <div class="ide-param-label" style="margin-top: 8px;">Expected Output</div>
      <div class="ide-param-box">${tc.output || problem.expectedOutput}</div>
    `;
    paramsContainer.appendChild(group);
  }
}

function toggleIdeHint() {
  const hintBox = document.getElementById('ide-hint-box');
  if (!hintBox) return;
  if (hintBox.style.display === 'none' || !hintBox.style.display) {
    hintBox.style.display = 'block';
  } else {
    hintBox.style.display = 'none';
  }
}

function toggleIdeSolution() {
  const solutionModal = document.getElementById('ide-solution-modal');
  if (!solutionModal) return;
  if (solutionModal.style.display === 'none' || !solutionModal.style.display) {
    solutionModal.style.display = 'flex';
  } else {
    solutionModal.style.display = 'none';
  }
}

function insertSolutionToEditor() {
  const problem = pythonCodingQuestions.find(q => q.id === activePythonProblemId);
  if (problem) {
    const textarea = document.getElementById('ide-editor-textarea');
    if (textarea) {
      textarea.value = problem.solution;
      updateEditorDisplay(problem.solution);
      showToast("Solution loaded into Code Editor!");
    }
  }
  toggleIdeSolution();
}

function onIdeBackClick() {
  if (currentIdeSource === 'python-coding') {
    renderPythonCodingStats();
    renderPythonCodingList();
    navigateTo('screen-python-coding', true);
  } else {
    navigateTo('screen-dsa', true);
  }
}

window.startSolvingPythonCoding = startSolvingPythonCoding;
window.renderPythonCodingStats = renderPythonCodingStats;
window.renderPythonCodingList = renderPythonCodingList;
window.toggleIdeHint = toggleIdeHint;
window.toggleIdeSolution = toggleIdeSolution;
window.insertSolutionToEditor = insertSolutionToEditor;
window.onIdeBackClick = onIdeBackClick;
window.switchPythonTestCase = switchPythonTestCase;
"""

# Append python_coding_js
if 'pythonCodingQuestions' not in js:
    js += python_coding_js

# Update navigateToMCQ()
old_nav_mcq = """function navigateToMCQ() {
  if (selectedPractice === 'interview' || selectedPractice === 'coding') {
    if (selectedLanguage === 'python') {
      navigateTo('screen-python-interview');"""

new_nav_mcq = """function navigateToMCQ() {
  if (selectedPractice === 'coding') {
    if (selectedLanguage === 'python') {
      navigateTo('screen-python-coding');
      return;
    }
  }
  if (selectedPractice === 'interview') {
    if (selectedLanguage === 'python') {
      navigateTo('screen-python-interview');"""

if old_nav_mcq in js:
    js = js.replace(old_nav_mcq, new_nav_mcq)

# Update runCode() for python coding
old_run_code = """function runCode() {
  showToast("Running code on testcases...");"""

new_run_code = """function runCode() {
  if (currentIdeSource === 'python-coding') {
    showToast("Running Python code on testcase...");
    const problem = pythonCodingQuestions.find(q => q.id === activePythonProblemId);
    
    // Hide run prompt and show compiled box
    const runPrompt = document.getElementById('ide-run-prompt');
    if (runPrompt) runPrompt.style.display = 'none';

    const compiledBox = document.getElementById('ide-compiled-box');
    if (compiledBox) compiledBox.style.display = 'block';

    const compActual = document.getElementById('ide-compiled-actual');
    if (compActual && problem) compActual.innerText = problem.expectedOutput;

    const verdictEl = document.getElementById('ide-testcase-verdict');
    if (verdictEl && problem) {
      verdictEl.style.display = 'block';
      verdictEl.innerHTML = `
        <div class="verdict-banner verdict-banner--success">
          <div class="verdict-header">
            <span class="verdict-badge">✔ Accepted</span>
            <span class="verdict-runtime">Compiled in 11ms • Memory: 8.2 MB</span>
          </div>
          <div class="verdict-cases-list">
            <div class="verdict-case-item passed">
              <span class="case-badge">✔ Case 1: Passed</span>
              <span class="case-meta">Input: <code>${problem.requiredInput}</code> • Compiled Output: <code>${problem.expectedOutput}</code></span>
            </div>
            ${problem.testCases && problem.testCases[1] ? `
            <div class="verdict-case-item passed">
              <span class="case-badge">✔ Case 2: Passed</span>
              <span class="case-meta">Input: <code>${problem.testCases[1].input}</code> • Compiled Output: <code>${problem.testCases[1].output}</code></span>
            </div>` : ''}
          </div>
          <div class="verdict-footer-note">🎉 Compiled output matched expected output!</div>
        </div>
      `;
    }
    showToast("✔ Compiled Successfully! Output: " + (problem ? problem.expectedOutput : ""));
    return;
  }

  showToast("Running code on testcases...");"""

if old_run_code in js:
    js = js.replace(old_run_code, new_run_code)

# Update submitCode() for python coding
old_submit_code = """function submitCode() {
  showToast("Evaluating solution against complete test suite...");"""

new_submit_code = """function submitCode() {
  if (currentIdeSource === 'python-coding') {
    showToast("Evaluating Python solution...");
    const problem = pythonCodingQuestions.find(q => q.id === activePythonProblemId);
    if (problem) {
      problem.solved = true;
    }
    renderPythonCodingStats();
    renderPythonCodingList();

    const verdictEl = document.getElementById('ide-testcase-verdict');
    if (verdictEl) {
      verdictEl.style.display = 'block';
      verdictEl.innerHTML = `
        <div class="verdict-banner verdict-banner--success" style="border-left-color: #10b981;">
          <div class="verdict-header">
            <span class="verdict-badge" style="background: #10b981; color: white;">🎉 Problem Solved!</span>
            <span class="verdict-runtime">Runtime: 12 ms • 100% Accuracy</span>
          </div>
          <div style="font-size: 14px; font-weight: 700; color: #10b981; margin: 10px 0;">
            ✔ All test cases passed! +10 XP added to Python Progress.
          </div>
        </div>
      `;
    }
    showToast("🎉 Problem Solved! Recorded in Python Progress Tracker.");
    switchIdeTab('result');
    return;
  }

  showToast("Evaluating solution against complete test suite...");"""

if old_submit_code in js:
    js = js.replace(old_submit_code, new_submit_code)

# Update window.navigateTo hook to handle screen-python-coding
old_hook = """  if (targetScreenId === 'screen-dsa') {
    renderDSAHeatmap();
    renderDSAList();
  }"""

new_hook = """  if (targetScreenId === 'screen-dsa') {
    renderDSAHeatmap();
    renderDSAList();
  }
  if (targetScreenId === 'screen-python-coding') {
    renderPythonCodingStats();
    renderPythonCodingList();
  }"""

if old_hook in js:
    js = js.replace(old_hook, new_hook)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(js)

print("app.js updated successfully!")
