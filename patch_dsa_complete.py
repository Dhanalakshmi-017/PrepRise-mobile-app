import json
import re

# 1. Read dsa_data.json
with open('dsa_data.json', 'r', encoding='utf-8') as f:
    dsa_details = json.load(f)

# 2. Update index.html screen-dsa-solve section
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Define new screen-dsa-solve content
new_dsa_solve_html = """    <!-- ==========================================
         SCREEN: DSA IDE (SOLVE)
         ========================================== -->
    <section id="screen-dsa-solve" class="screen screen__content--ide">
      
      <!-- IDE Nav Header -->
      <div class="nav-header ide-header">
        <button class="btn-back" onclick="navigateTo('screen-dsa', true)" title="Back" aria-label="Go Back to DSA Tracker">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="19" y1="12" x2="5" y2="12"/>
            <polyline points="12 19 5 12 12 5"/>
          </svg>
        </button>

        <div class="ide-header-right" style="position: relative;">
          <!-- Timer Pill in Header -->
          <div class="ide-header-timer" id="ide-header-timer" onclick="toggleTimerDropdown()" title="Click to open Timer / Stopwatch">
            <svg id="ide-timer-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="12" cy="12" r="10"/>
              <polyline points="12 6 12 12 16 14"/>
            </svg>
            <span id="ide-timer-display">30:00</span>
          </div>

          <!-- Timer & Stopwatch Dropdown Panel (Matching Screenshot 4) -->
          <div class="timer-popover" id="timer-popover" style="display: none;">
            <div class="timer-mode-selector">
              <button type="button" class="timer-mode-btn" id="btn-mode-stopwatch" onclick="setTimerMode('stopwatch')">
                <div class="timer-icon-wrap timer-icon-wrap--blue">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#3b82f6" stroke-width="2">
                    <circle cx="12" cy="13" r="8"/>
                    <path d="M12 9v4l2 2"/>
                    <path d="M10 2h4"/>
                    <path d="m19 5-1.5 1.5"/>
                  </svg>
                </div>
                <span>Stopwatch</span>
              </button>
              <button type="button" class="timer-mode-btn active" id="btn-mode-timer" onclick="setTimerMode('timer')">
                <div class="timer-icon-wrap timer-icon-wrap--amber">
                  <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#f59e0b" stroke-width="2">
                    <circle cx="12" cy="12" r="9"/>
                    <path d="M12 7v5l3 3"/>
                  </svg>
                </div>
                <span>Timer</span>
              </button>
            </div>
            <button type="button" class="btn-timer-action" id="btn-timer-toggle" onclick="toggleTimerRunning()">
              <span id="btn-timer-icon">▶</span>
              <span id="btn-timer-text">Start Timer</span>
            </button>
            <div class="timer-popover-footer">
              <button type="button" class="btn-timer-reset-link" onclick="resetTimerMode()">↺ Reset</button>
            </div>
          </div>

          <!-- Theme toggle -->
          <button class="theme-toggle-btn" onclick="toggleTheme()" title="Switch Theme" aria-label="Toggle light or dark theme">
            <span class="theme-icon theme-icon--sun">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="5"></circle>
                <line x1="12" y1="1" x2="12" y2="3"></line>
                <line x1="12" y1="21" x2="12" y2="23"></line>
                <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
                <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
                <line x1="1" y1="12" x2="3" y2="12"></line>
                <line x1="21" y1="12" x2="23" y2="12"></line>
                <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
                <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
              </svg>
            </span>
            <span class="theme-icon theme-icon--moon">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
              </svg>
            </span>
          </button>
        </div>
      </div>

      <!-- Problem Context (Only [Diff] and [Topic], Title, Desc, Exactly 2 Examples, Small Constraints) -->
      <div class="ide-problem-context">
        <div class="ide-problem-tags" id="ide-problem-tags">
          <span class="ide-diff-tag" id="ide-problem-diff">Easy</span>
          <span class="ide-topic-tag" id="ide-problem-topic">Array</span>
        </div>
        <h2 class="ide-problem-title" id="ide-problem-title">1. Two Sum</h2>
        <div class="ide-problem-desc" id="ide-problem-desc">
          <!-- Dynamically populated from dsaProblemDetails -->
        </div>
      </div>

      <!-- Code Editor Section (Matching Screenshot 2) -->
      <div class="ide-editor-container">
        <div class="ide-editor-header">
          <div class="ide-editor-header-left">
            <div class="ide-lang-selector">
              <select id="ide-lang-select" onchange="changeLanguage()">
                <option value="java">Java</option>
                <option value="python">Python</option>
                <option value="c">C</option>
              </select>
              <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="6 9 12 15 18 9"/>
              </svg>
            </div>
            <span class="ide-auto-badge">
              <svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="11" width="18" height="11" rx="2" ry="2"/>
                <path d="M7 11V7a5 5 0 0 1 10 0v4"/>
              </svg>
              Auto
            </span>
          </div>
          <button class="btn-ide-reset" onclick="resetEditor()" title="Reset to default solution code">
            <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/>
              <path d="M3 3v5h5"/>
            </svg>
          </button>
        </div>
        <div class="ide-editor-body">
          <div class="ide-editor-lines" id="ide-editor-lines">1</div>
          <textarea class="ide-editor-textarea" id="ide-editor-textarea" spellcheck="false" oninput="updateEditorLines()"></textarea>
        </div>
        <div class="ide-editor-footer">
          <span class="ide-saved-indicator">Saved</span>
        </div>
      </div>

      <!-- Testcase Section (Matching Screenshot 3) -->
      <div class="ide-console-container">
        <div class="ide-console-header">
          <div class="ide-console-title">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2.5">
              <polyline points="20 6 9 17 4 12"/>
            </svg>
            <span>Testcase</span>
          </div>
        </div>
        <div class="ide-console-body">
          <div class="ide-testcase-tabs" id="ide-testcase-tabs">
            <button type="button" class="ide-testcase-tab active" onclick="switchTestCase(0)">Case 1</button>
            <button type="button" class="ide-testcase-tab" onclick="switchTestCase(1)">Case 2</button>
          </div>
          <div class="ide-testcase-params" id="ide-testcase-params">
            <!-- Dynamic parameters like Screenshot 3 -->
          </div>

          <!-- Testcase Run Result Status Banner (Shows Passed / Not Passed!) -->
          <div id="ide-testcase-verdict" class="ide-verdict-card" style="display: none;"></div>
        </div>
      </div>

      <!-- Run & Submit Action Buttons (Placed neatly below Testcases, NOT covering questions!) -->
      <div class="ide-actions-bar ide-actions-bar--inline">
        <button class="btn-ide btn-ide--run" onclick="runCode()" id="btn-ide-run">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
            <polygon points="5 3 19 12 5 21 5 3"/>
          </svg>
          Run
        </button>
        <button class="btn-ide btn-ide--submit" onclick="submitCode()" id="btn-ide-submit">
          <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M19 21H5a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h11l5 5v11a2 2 0 0 1-2 2z"/>
            <polyline points="17 21 17 13 7 13 7 21"/>
            <polyline points="7 3 7 8 15 8"/>
          </svg>
          Submit
        </button>
      </div>
    </section>"""

# Find the section in index.html
start_tag = '<!-- ==========================================\n         SCREEN: DSA IDE (SOLVE)'
end_tag = '<!-- ==================== SCREEN: RESUME SCORE'

start_pos = html.find('id="screen-dsa-solve"')
if start_pos != -1:
    # Find section start
    section_start = html.rfind('<section id="screen-dsa-solve"', 0, start_pos + 40)
    # Find section end
    section_end = html.find('</section>', section_start)
    if section_end != -1:
        section_end += len('</section>')
        html = html[:section_start] + new_dsa_solve_html.strip() + html[section_end:]
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Successfully updated index.html with new clean IDE layout!")
    else:
        print("Could not find section_end")
else:
    print("Could not find screen-dsa-solve")
