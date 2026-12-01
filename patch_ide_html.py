html_content = """
    <!-- ==========================================
         SCREEN: DSA IDE (SOLVE)
         ========================================== -->
    <section id="screen-dsa-solve" class="screen screen__content screen__content--ide">
      
      <!-- IDE Nav Header -->
      <div class="nav-header ide-header">
        <button class="btn-back" onclick="navigateTo('screen-dsa', true)">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M15 18l-6-6 6-6"/>
          </svg>
          DSA
        </button>
        <div class="ide-header-timer">
          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="12" cy="12" r="10"/>
            <polyline points="12 6 12 12 16 14"/>
          </svg>
          <span id="ide-timer-display">30:00</span>
        </div>
      </div>

      <!-- Problem Context -->
      <div class="ide-problem-context">
        <div class="ide-problem-tags">
          <span class="ide-diff-tag" id="ide-problem-diff">Easy</span>
          <span class="ide-topic-tag" id="ide-problem-topic">Array</span>
        </div>
        <h2 class="ide-problem-title" id="ide-problem-title">Two Sum</h2>
        <div class="ide-problem-desc" id="ide-problem-desc">
          Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target.
        </div>
      </div>

      <!-- Code Editor Section -->
      <div class="ide-editor-container">
        <div class="ide-editor-header">
          <div class="ide-lang-selector">
            <select id="ide-lang-select" onchange="changeLanguage()">
              <option value="java">Java</option>
              <option value="python">Python</option>
              <option value="c">C</option>
            </select>
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polyline points="6 9 12 15 18 9"/>
            </svg>
          </div>
          <button class="btn-ide-reset" onclick="resetEditor()">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/>
              <path d="M3 3v5h5"/>
            </svg>
          </button>
        </div>
        <div class="ide-editor-body">
          <div class="ide-editor-lines" id="ide-editor-lines">1</div>
          <textarea class="ide-editor-textarea" id="ide-editor-textarea" spellcheck="false" oninput="updateEditorLines()">class Solution {
    public int[] twoSum(int[] nums, int target) {
        
    }
}</textarea>
        </div>
      </div>

      <!-- Testcase / Console Section -->
      <div class="ide-console-container">
        <div class="ide-console-header">
          <div class="ide-console-title">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2">
              <polyline points="20 6 9 17 4 12"/>
            </svg>
            Testcase
          </div>
        </div>
        <div class="ide-console-body">
          <div class="ide-testcase-tabs">
            <div class="ide-testcase-tab active">Case 1</div>
            <div class="ide-testcase-tab">Case 2</div>
            <div class="ide-testcase-tab">Case 3</div>
          </div>
          <div class="ide-testcase-content">
            <div class="ide-testcase-label">Input</div>
            <div class="ide-testcase-box" id="ide-testcase-input">nums = [2,7,11,15], target = 9</div>
            <div class="ide-testcase-label">Expected Output</div>
            <div class="ide-testcase-box" id="ide-testcase-output">[0,1]</div>
          </div>
        </div>
      </div>

      <!-- Bottom Actions -->
      <div class="ide-actions-bar">
        <button class="btn-ide btn-ide--run" onclick="runCode()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
            <polygon points="5 3 19 12 5 21 5 3"/>
          </svg>
          Run
        </button>
        <button class="btn-ide btn-ide--submit" onclick="submitCode()">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/>
            <polyline points="17 21 17 13 7 13 7 21"/>
            <polyline points="7 3 7 8 15 8"/>
          </svg>
          Submit
        </button>
      </div>
    </section>
"""

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Append right before script closing tag
content = content.replace("  </div>\n\n  <script", html_content + "\n  </div>\n\n  <script")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Patched index.html with IDE screen")