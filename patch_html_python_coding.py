import re

# Read index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

python_coding_screen = """    <!-- ==================== SCREEN: PYTHON CODING MCQS ==================== -->
    <section class="screen" id="screen-python-coding">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
      </div>

      <div class="screen__content screen__content--dsa">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Switch to Light Mode" aria-label="Toggle light or dark theme">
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
            <button class="btn-back" onclick="goBack()" title="Back">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"/>
                <polyline points="12 19 5 12 12 5"/>
              </svg>
            </button>
          </div>
        </header>

        <!-- Title Hero Section -->
        <div class="dsa-hero" style="text-align: left; margin-top: 10px; margin-bottom: 20px;">
          <div class="dsa-badge" style="display:inline-flex; align-items:center; gap:6px; background: rgba(139, 92, 246, 0.15); color: #8b5cf6; padding: 4px 12px; border-radius: 20px; font-size: 11px; font-weight: 700; letter-spacing: 0.5px; margin-bottom: 8px;">
            <span>✦</span> CODING MCQS
          </div>
          <h2 style="font-size: 28px; font-weight: 700; margin-bottom: 6px;">Python Coding Questions</h2>
          <p style="color: #94a3b8; font-size: 14px;">Master 10 curated problems • Code, compile, and solve</p>
        </div>

        <!-- Screenshot 1: 4 Stats Cards -->
        <div class="dsa-stats-grid">
          <!-- Card 1: Problems Solved (Blue) -->
          <div class="dsa-stat-card dsa-stat-card--blue">
            <div class="dsa-stat-header">
              <div class="dsa-stat-icon">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>
                  <polyline points="22 4 12 14.01 9 11.01"/>
                </svg>
              </div>
              <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/>
                <polyline points="16 7 22 7 22 13"/>
              </svg>
            </div>
            <div class="dsa-stat-title">Problems Solved</div>
            <div class="dsa-stat-value" id="python-solved-count">0</div>
            <div class="dsa-stat-subtitle"><span id="python-solved-percent">0</span>% of 10</div>
          </div>

          <!-- Card 2: Mastered (Purple) -->
          <div class="dsa-stat-card dsa-stat-card--purple">
            <div class="dsa-stat-header">
              <div class="dsa-stat-icon">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>
                </svg>
              </div>
              <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/>
                <path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/>
                <path d="M4 22h16"/>
                <path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/>
                <path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/>
                <path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>
              </svg>
            </div>
            <div class="dsa-stat-title">Mastered</div>
            <div class="dsa-stat-value" id="python-mastered-count">0</div>
            <div class="dsa-stat-subtitle">Expert level achieved</div>
          </div>

          <!-- Card 3: Current Streak (Orange) -->
          <div class="dsa-stat-card dsa-stat-card--orange">
            <div class="dsa-stat-header">
              <div class="dsa-stat-icon">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c-2.28 0-3-1.5-3-3s3-5 3-5f-1 1-1 3a2.5 2.5 0 0 0 5-.5c0-.28-.05-.55-.14-.8.8.79 1.14 2 1.14 3.3 0 3-2 5-5 5Z"/>
                  <path d="M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0Z"/>
                </svg>
              </div>
              <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                <line x1="16" y1="2" x2="16" y2="6"/>
                <line x1="8" y1="2" x2="8" y2="6"/>
                <line x1="3" y1="10" x2="21" y2="10"/>
              </svg>
            </div>
            <div class="dsa-stat-title">Current Streak</div>
            <div class="dsa-stat-value">1</div>
            <div class="dsa-stat-subtitle">Best: 1 days 🔥</div>
          </div>

          <!-- Card 4: Success Rate (Green) -->
          <div class="dsa-stat-card dsa-stat-card--green">
            <div class="dsa-stat-header">
              <div class="dsa-stat-icon">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="12" cy="12" r="10"/>
                  <circle cx="12" cy="12" r="6"/>
                  <circle cx="12" cy="12" r="2"/>
                </svg>
              </div>
              <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>
              </svg>
            </div>
            <div class="dsa-stat-title">Success Rate</div>
            <div class="dsa-stat-value" id="python-success-rate">0%</div>
            <div class="dsa-stat-subtitle">Overall performance</div>
          </div>
        </div>

        <!-- Screenshot 2: 10 Problems Grid -->
        <div class="dsa-problem-grid" id="python-coding-problem-grid">
          <!-- Dynamically populated from pythonCodingQuestions -->
        </div>
      </div>
    </section>

"""

if 'id="screen-python-coding"' not in html:
    # Insert right before screen-python-interview
    html = html.replace('    <!-- ==================== SCREEN: PYTHON INTERVIEW QUESTIONS ==================== -->',
                        python_coding_screen + '    <!-- ==================== SCREEN: PYTHON INTERVIEW QUESTIONS ==================== -->')

# Update IDE back button so it handles both DSA and Python Coding
html = html.replace('onclick="navigateTo(\'screen-dsa\', true)" title="Back" aria-label="Go Back to DSA Tracker"',
                    'onclick="onIdeBackClick()" title="Back" aria-label="Go Back"')

# In the IDE header, add Hint and Solution buttons
old_ide_reset = """            <button class="btn-ide-reset" onclick="resetEditor()" title="Reset to default starter code">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/>
                <path d="M3 3v5h5"/>
              </svg>
            </button>"""

new_ide_reset = """            <button type="button" class="btn-ide-hint" onclick="toggleIdeHint()" title="View problem hint">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                <path d="M9 18h6"/>
                <path d="M10 22h4"/>
                <path d="M12 2a7 7 0 0 0-7 7c0 2.38 1.19 4.47 3 5.74V17a1 1 0 0 0 1 1h6a1 1 0 0 0 1-1v-2.26c1.81-1.27 3-3.36 3-5.74a7 7 0 0 0-7-7z"/>
              </svg>
              <span>Hint</span>
            </button>
            <button type="button" class="btn-ide-solution" onclick="toggleIdeSolution()" title="View full solution">
              <svg width="13" height="13" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
                <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>
              </svg>
              <span>Solution</span>
            </button>
            <button class="btn-ide-reset" onclick="resetEditor()" title="Reset to default starter code">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/>
                <path d="M3 3v5h5"/>
              </svg>
            </button>"""

if 'btn-ide-hint' not in html and old_ide_reset in html:
    html = html.replace(old_ide_reset, new_ide_reset)

# Add Hint Popover and Solution Modal in ide-editor-container if not present
hint_modal_html = """          <!-- Hint Popover Box -->
          <div class="ide-hint-box" id="ide-hint-box" style="display: none;">
            <div class="ide-hint-header">
              <span class="ide-hint-title">💡 Problem Hint</span>
              <button type="button" class="btn-close-hint" onclick="toggleIdeHint()">✕</button>
            </div>
            <div class="ide-hint-body" id="ide-hint-text">
              <!-- Dynamically populated -->
            </div>
          </div>

          <!-- Solution Modal Dialog -->
          <div class="ide-solution-modal" id="ide-solution-modal" style="display: none;">
            <div class="ide-solution-dialog">
              <div class="ide-solution-header">
                <div style="display: flex; align-items: center; gap: 8px;">
                  <span class="ide-solution-title">✨ Full Python Solution</span>
                  <span class="ide-auto-badge" style="background: rgba(16, 185, 129, 0.15); color: #10b981;">Python</span>
                </div>
                <button type="button" class="btn-close-hint" onclick="toggleIdeSolution()">✕</button>
              </div>
              <div class="ide-solution-body">
                <pre class="ide-solution-pre"><code id="ide-solution-code"></code></pre>
              </div>
              <div class="ide-solution-footer">
                <button type="button" class="btn-ide-copy-solution" onclick="insertSolutionToEditor()">Use This Solution</button>
                <button type="button" class="btn-ide-close-solution" onclick="toggleIdeSolution()">Close</button>
              </div>
            </div>
          </div>
"""

if 'ide-hint-box' not in html:
    html = html.replace('<!-- Code Editor Body -->', hint_modal_html + '\n          <!-- Code Editor Body -->')

# Update Testcase section to include Run Code prompt and compiled output banner
testcase_addition = """            <!-- Run Code Prompt Banner (matching user request) -->
            <div class="ide-run-prompt" id="ide-run-prompt">
              <div class="ide-run-prompt-icon">▶</div>
              <div class="ide-run-prompt-text">
                <div class="ide-run-prompt-title">Run Code?</div>
                <div class="ide-run-prompt-sub">Click Run Button to view compiled output</div>
              </div>
            </div>

            <!-- Compiled Output Box -->
            <div class="ide-compiled-box" id="ide-compiled-box" style="display: none;">
              <div class="ide-compiled-header">
                <span class="ide-compiled-badge" id="ide-compiled-badge">✔ Compiled Output</span>
                <span class="ide-compiled-time" id="ide-compiled-time">12ms</span>
              </div>
              <div class="ide-compiled-body">
                <div class="ide-compiled-row">
                  <span class="ide-compiled-label">Required Input:</span>
                  <code class="ide-compiled-val" id="ide-compiled-input">4, 5</code>
                </div>
                <div class="ide-compiled-row">
                  <span class="ide-compiled-label">Expected Output:</span>
                  <code class="ide-compiled-val" id="ide-compiled-expected">9</code>
                </div>
                <div class="ide-compiled-row">
                  <span class="ide-compiled-label">Compiled Output:</span>
                  <code class="ide-compiled-val ide-compiled-val--actual" id="ide-compiled-actual">9</code>
                </div>
              </div>
            </div>
"""

if 'ide-run-prompt' not in html:
    html = html.replace('<div class="ide-testcase-params" id="ide-testcase-params">',
                        '<div class="ide-testcase-params" id="ide-testcase-params">\n' + testcase_addition)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)

print("index.html updated successfully!")
