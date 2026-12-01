import sys

html_mock_screen = """
    <!-- ==================== SCREEN: MOCK INTERVIEW CONFIGURATION ==================== -->
    <section class="screen" id="screen-mock-interview">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
      </div>

      <div class="screen__content screen__content--interview">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Switch to Light Mode">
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

        <div class="mock-interview-container">
          <!-- Hero Section -->
          <header class="mock-hero-banner">
            <h1 class="mock-gradient-title">Mock Interview <span class="mock-white-title">Simulator</span></h1>
            <p class="mock-hero-subtitle">Practice with <span class="mock-highlight-text">real company questions</span>, get instant AI coaching, and track your improvement — all free.</p>
          </header>

          <!-- Configuration Card -->
          <div class="mock-config-card">
            <div class="mock-config-header">
              <div class="mock-icon-badge">🎯</div>
              <div>
                <h2>Configure Your Interview</h2>
                <p>Choose your setup, then start when ready</p>
              </div>
            </div>

            <!-- Interview Type -->
            <div class="mock-form-group">
              <label class="mock-label">Interview Type</label>
              <div class="mock-tab-group">
                <button class="mock-tab active mock-cyan-tab">HR</button>
                <button class="mock-tab">Technical</button>
                <button class="mock-tab">Behavioral</button>
                <button class="mock-tab">Case Study</button>
              </div>
            </div>

            <!-- Difficulty & Experience -->
            <div class="mock-grid-2-col">
              <div class="mock-form-group">
                <label class="mock-label">Difficulty</label>
                <div class="mock-tab-group">
                  <button class="mock-tab">Easy</button>
                  <button class="mock-tab active mock-purple-tab">Medium</button>
                  <button class="mock-tab">Hard</button>
                </div>
              </div>
              <div class="mock-form-group">
                <label class="mock-label">Experience Level</label>
                <div class="mock-tab-group">
                  <button class="mock-tab active mock-orange-tab">Junior</button>
                  <button class="mock-tab">Mid</button>
                  <button class="mock-tab">Senior</button>
                </div>
              </div>
            </div>

            <!-- Questions Slider -->
            <div class="mock-form-group">
              <div class="mock-slider-header">
                <span class="mock-label">Questions: <strong class="mock-cyan-text">5</strong></span>
              </div>
              <input type="range" min="3" max="15" value="5" class="mock-custom-slider" />
              <div class="mock-slider-labels">
                <span>3 (Quick)</span>
                <span>15 (Full)</span>
              </div>
            </div>

            <!-- Mode & Persona -->
            <div class="mock-grid-2-col">
              <div class="mock-form-group">
                <label class="mock-label">Mode</label>
                <div class="mock-card-options">
                  <div class="mock-opt-card">Single Round<br><small>Quick practice</small></div>
                  <div class="mock-opt-card active mock-blue-card">Multi-Round<br><small>Full experience</small></div>
                </div>
              </div>
              <div class="mock-form-group">
                <label class="mock-label">🎭 Persona</label>
                <div class="mock-card-options mock-3-col">
                  <div class="mock-opt-card active mock-green-card">😄 Friendly</div>
                  <div class="mock-opt-card">😳 Strict</div>
                  <div class="mock-opt-card">👩‍💻 Technical</div>
                </div>
              </div>
            </div>

            <!-- Realism Options -->
            <fieldset class="mock-option-box">
              <legend>🎯 REALISM OPTIONS</legend>
              <div class="mock-checkbox-group">
                <label class="mock-checkbox-label"><input type="checkbox" checked /> Adaptive Difficulty</label>
                <label class="mock-checkbox-label"><input type="checkbox" checked /> Follow-up Questions</label>
                <label class="mock-checkbox-label"><input type="checkbox" checked /> Interruptions</label>
              </div>
            </fieldset>

            <!-- Interview Mode -->
            <fieldset class="mock-option-box">
              <legend>🎮 INTERVIEW MODE</legend>
              <div class="mock-mode-toggle">
                <div class="mock-mode-card active">
                  <strong>🎯 Exam Mode</strong>
                  <small>No mid-session feedback. Mirrors real interviews.</small>
                </div>
                <div class="mock-mode-card">
                  <strong>🧪 Practice Mode</strong>
                  <small>AI feedback after every answer. Uses AI credits.</small>
                </div>
              </div>
            </fieldset>

            <!-- CTA Button -->
            <button class="mock-btn-start-exam" onclick="navigateTo('screen-language')">
              ▶ 🎯 Start Exam Interview
            </button>
          </div>
        </div>
      </div>
    </section>
"""

css_mock_screen = """
/* Mock Interview Simulator Styles */
.mock-interview-container {
  max-width: 800px;
  margin: 0 auto;
  padding: 20px;
  color: #e2e8f0;
}
.mock-hero-banner {
  text-align: center;
  margin-bottom: 30px;
}
.mock-gradient-title {
  font-size: 2.2rem;
  font-weight: 800;
  background: linear-gradient(90deg, #64f4ff, #c084fc);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  margin-bottom: 4px;
}
.mock-white-title {
  color: #ffffff;
  -webkit-text-fill-color: #ffffff;
  display: block;
}
html[data-theme="light"] .mock-white-title, body.light-theme .mock-white-title {
  color: #0f172a;
  -webkit-text-fill-color: #0f172a;
}
.mock-hero-subtitle {
  color: #94a3b8;
  font-size: 1rem;
  max-width: 600px;
  margin: 0 auto;
}
html[data-theme="light"] .mock-hero-subtitle, body.light-theme .mock-hero-subtitle {
  color: #475569;
}
.mock-highlight-text {
  color: #38bdf8;
  font-weight: 600;
}
html[data-theme="light"] .mock-highlight-text, body.light-theme .mock-highlight-text {
  color: #0ea5e9;
}

.mock-config-card {
  background: #0d1527;
  border: 1px solid #1e293b;
  border-radius: 16px;
  padding: 30px;
  box-shadow: 0 10px 40px rgba(0,0,0,0.4), 0 0 20px rgba(37,99,235,0.1);
}
html[data-theme="light"] .mock-config-card, body.light-theme .mock-config-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  box-shadow: 0 10px 30px rgba(0,0,0,0.05);
}
.mock-config-header {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 24px;
}
.mock-icon-badge {
  width: 40px;
  height: 40px;
  background: linear-gradient(135deg, #0ea5e9, #3b82f6);
  border-radius: 10px;
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 1.2rem;
}
.mock-config-header h2 {
  font-size: 1.25rem;
  font-weight: 700;
  color: #fff;
  margin: 0 0 4px 0;
}
html[data-theme="light"] .mock-config-header h2, body.light-theme .mock-config-header h2 {
  color: #0f172a;
}
.mock-config-header p {
  color: #64748b;
  font-size: 0.9rem;
  margin: 0;
}

.mock-form-group {
  margin-bottom: 24px;
}
.mock-label {
  display: block;
  font-weight: 600;
  color: #94a3b8;
  font-size: 0.85rem;
  margin-bottom: 10px;
}
html[data-theme="light"] .mock-label, body.light-theme .mock-label {
  color: #475569;
}

.mock-tab-group {
  display: flex;
  gap: 8px;
  flex-wrap: wrap;
}
.mock-tab {
  background: #1a243a;
  border: 1px solid #1e293b;
  color: #f1f5f9;
  padding: 8px 16px;
  border-radius: 8px;
  font-size: 0.9rem;
  font-weight: 500;
  cursor: pointer;
  transition: all 0.2s;
}
html[data-theme="light"] .mock-tab, body.light-theme .mock-tab {
  background: #f1f5f9;
  border-color: #cbd5e1;
  color: #334155;
}
.mock-tab.active.mock-cyan-tab {
  background: linear-gradient(135deg, #00b4d8, #2563eb);
  border-color: transparent;
  color: white;
  box-shadow: 0 4px 15px rgba(37,99,235,0.3);
}
.mock-tab.active.mock-purple-tab {
  background: #8b5cf6;
  border-color: transparent;
  color: white;
}
.mock-tab.active.mock-orange-tab {
  background: linear-gradient(135deg, #f59e0b, #ea580c);
  border-color: transparent;
  color: white;
}

.mock-grid-2-col {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 20px;
}
@media (max-width: 640px) {
  .mock-grid-2-col {
    grid-template-columns: 1fr;
    gap: 16px;
  }
}

.mock-slider-header {
  margin-bottom: 12px;
}
.mock-cyan-text {
  color: #38bdf8;
  font-weight: 700;
  font-size: 1rem;
}
html[data-theme="light"] .mock-cyan-text, body.light-theme .mock-cyan-text {
  color: #0284c7;
}
.mock-custom-slider {
  width: 100%;
  appearance: none;
  height: 6px;
  background: #1e293b;
  border-radius: 4px;
  outline: none;
}
html[data-theme="light"] .mock-custom-slider, body.light-theme .mock-custom-slider {
  background: #cbd5e1;
}
.mock-custom-slider::-webkit-slider-thumb {
  appearance: none;
  width: 18px;
  height: 18px;
  border-radius: 50%;
  background: #38bdf8;
  cursor: pointer;
  box-shadow: 0 0 10px rgba(56,189,248,0.5);
}
.mock-slider-labels {
  display: flex;
  justify-content: space-between;
  margin-top: 8px;
  color: #64748b;
  font-size: 0.8rem;
}

.mock-card-options {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 12px;
}
.mock-card-options.mock-3-col {
  grid-template-columns: 1fr 1fr 1fr;
}
.mock-opt-card {
  background: #1a243a;
  border: 1px solid #1e293b;
  border-radius: 10px;
  padding: 12px;
  text-align: center;
  font-size: 0.9rem;
  font-weight: 600;
  color: #f1f5f9;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  justify-content: center;
  gap: 4px;
}
html[data-theme="light"] .mock-opt-card, body.light-theme .mock-opt-card {
  background: #f8fafc;
  border-color: #cbd5e1;
  color: #334155;
}
.mock-opt-card small {
  font-size: 0.75rem;
  color: #94a3b8;
  font-weight: 400;
}
html[data-theme="light"] .mock-opt-card small, body.light-theme .mock-opt-card small {
  color: #64748b;
}
.mock-opt-card.active.mock-blue-card {
  background: linear-gradient(135deg, #3b82f6, #2563eb);
  border-color: transparent;
  color: white;
}
.mock-opt-card.active.mock-blue-card small { color: #bfdbfe; }
.mock-opt-card.active.mock-green-card {
  background: rgba(34, 197, 94, 0.1);
  border: 1px solid #22c55e;
  color: #22c55e;
}
html[data-theme="light"] .mock-opt-card.active.mock-green-card, body.light-theme .mock-opt-card.active.mock-green-card {
  background: rgba(34, 197, 94, 0.1);
  color: #166534;
}

.mock-option-box {
  border: 1px solid #1e293b;
  border-radius: 12px;
  padding: 16px;
  margin-bottom: 24px;
}
html[data-theme="light"] .mock-option-box, body.light-theme .mock-option-box {
  border-color: #e2e8f0;
}
.mock-option-box legend {
  font-size: 0.75rem;
  color: #64748b;
  font-weight: 700;
  padding: 0 8px;
  letter-spacing: 0.5px;
}
.mock-checkbox-group {
  display: flex;
  gap: 20px;
  flex-wrap: wrap;
}
.mock-checkbox-label {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.9rem;
  color: #e2e8f0;
  cursor: pointer;
}
html[data-theme="light"] .mock-checkbox-label, body.light-theme .mock-checkbox-label {
  color: #334155;
}
.mock-checkbox-label input {
  accent-color: #06b6d4;
  width: 16px;
  height: 16px;
}

.mock-mode-toggle {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 16px;
}
.mock-mode-card {
  padding: 16px;
  border: 1px solid #1e293b;
  border-radius: 10px;
  background: #111c35;
  cursor: pointer;
}
html[data-theme="light"] .mock-mode-card, body.light-theme .mock-mode-card {
  background: #f8fafc;
  border-color: #cbd5e1;
}
.mock-mode-card.active {
  background: rgba(14, 165, 233, 0.1);
  border: 1px solid #0ea5e9;
  position: relative;
}
html[data-theme="light"] .mock-mode-card.active, body.light-theme .mock-mode-card.active {
  background: #f0f9ff;
}
.mock-mode-card.active::before {
  content: '';
  position: absolute;
  top: 12px;
  right: 12px;
  width: 8px;
  height: 8px;
  background: #0ea5e9;
  border-radius: 50%;
  box-shadow: 0 0 10px #0ea5e9;
}
.mock-mode-card strong {
  display: block;
  font-size: 1rem;
  color: #f1f5f9;
  margin-bottom: 4px;
}
html[data-theme="light"] .mock-mode-card strong, body.light-theme .mock-mode-card strong {
  color: #0f172a;
}
.mock-mode-card small {
  font-size: 0.8rem;
  color: #94a3b8;
  display: block;
  line-height: 1.4;
}
html[data-theme="light"] .mock-mode-card small, body.light-theme .mock-mode-card small {
  color: #64748b;
}

.mock-btn-start-exam {
  width: 100%;
  background: linear-gradient(135deg, #00b4d8, #2563eb);
  color: white;
  border: none;
  border-radius: 12px;
  padding: 16px;
  font-size: 1.1rem;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.2s;
  box-shadow: 0 4px 15px rgba(37,99,235,0.3);
  margin-top: 10px;
}
.mock-btn-start-exam:hover {
  transform: translateY(-2px);
  box-shadow: 0 6px 20px rgba(37,99,235,0.4);
}
"""

with open(r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Replace the Mock Interview navigation target
content = content.replace("navigateTo('screen-language')", "navigateTo('screen-mock-interview')", 1)

# Append html before the scripts
content = content.replace('<script src="app.js', html_mock_screen + '\\n  <script src="app.js')

with open(r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\index.html", "w", encoding="utf-8") as f:
    f.write(content)

with open(r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\style.css", "a", encoding="utf-8") as f:
    f.write(css_mock_screen)

print("Added screen-mock-interview successfully.")
