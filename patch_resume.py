html_snippet = """    <!-- ==================== SCREEN: RESUME SCORE ==================== -->
    <section class="screen" id="screen-resume">
      <!-- Cosmic background (optional, or solid color) -->
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
      </div>
      
      <!-- Go Back Header -->
      <header class="header">
        <div class="logo">
          <span class="logo__star">✦</span>
          <div class="logo__text">
            <span class="logo__name" style="cursor: pointer" onclick="switchScreen('screen-home')">PrepRise</span>
          </div>
        </div>
        <div class="header__actions">
          <button class="btn-ide" onclick="switchScreen('screen-home')">Back to Home</button>
        </div>
      </header>

      <div class="resume-container">
        <div class="resume-header">
          <h1 class="resume-title"><span class="gradient-text">Resume</span> Score</h1>
          <h2 class="resume-subtitle">AI-Powered Analysis</h2>
          <p class="resume-desc">
            Get instant feedback on your resume with our AI-powered scoring system. Analyze keywords,<br>structure, and formatting to maximize your chances of landing interviews.
          </p>
        </div>

        <div class="resume-card">
          <div class="resume-card-header">
            <div class="resume-icon">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="11" cy="11" r="8"/>
                <line x1="21" y1="21" x2="16.65" y2="16.65"/>
              </svg>
            </div>
            <div class="resume-card-title-wrap">
              <h3 class="resume-card-title">Quick ATS Keyword Check</h3>
              <p class="resume-card-subtitle">Instant scan — no upload required. Results in &lt;1 second.</p>
            </div>
          </div>

          <div class="resume-inputs">
            <div class="resume-input-group">
              <label class="resume-label">Resume text <span class="required">*</span></label>
              <textarea class="resume-textarea" id="resume-text-input" placeholder="Paste your resume content here..." oninput="checkResumeInput()"></textarea>
            </div>
            <div class="resume-input-group">
              <label class="resume-label">Job description <span class="optional">(optional — for JD match score)</span></label>
              <textarea class="resume-textarea" id="jd-text-input" placeholder="Paste the job description here for a match score..."></textarea>
            </div>
          </div>

          <div class="resume-actions">
            <button class="btn-check-ats" id="btn-check-ats" disabled onclick="runATSCheck()">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
              </svg>
              Check ATS Keywords
            </button>
          </div>
          
          <!-- Results Area (Hidden initially) -->
          <div class="resume-results" id="resume-results" style="display: none; opacity: 0; transition: opacity 0.4s ease, height 0.4s ease;">
            <div class="resume-scores">
              <div class="score-circle-wrap">
                <div class="score-circle ats-score">
                  <svg viewBox="0 0 36 36" class="circular-chart">
                    <path class="circle-bg"
                      d="M18 2.0845
                        a 15.9155 15.9155 0 0 1 0 31.831
                        a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                    <path class="circle-fg ats"
                      stroke-dasharray="38, 100"
                      d="M18 2.0845
                        a 15.9155 15.9155 0 0 1 0 31.831
                        a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <span class="score-value error-text">38</span>
                </div>
                <span class="score-label error-text">ATS Score</span>
              </div>
              <div class="score-circle-wrap">
                <div class="score-circle jd-match">
                  <svg viewBox="0 0 36 36" class="circular-chart">
                    <path class="circle-bg"
                      d="M18 2.0845
                        a 15.9155 15.9155 0 0 1 0 31.831
                        a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                    <path class="circle-fg jd"
                      stroke-dasharray="53, 100"
                      d="M18 2.0845
                        a 15.9155 15.9155 0 0 1 0 31.831
                        a 15.9155 15.9155 0 0 1 0 -31.831"
                    />
                  </svg>
                  <span class="score-value warning-text">53</span>
                </div>
                <span class="score-label warning-text">JD Match</span>
              </div>
              <div class="checklist">
                <div class="check-item error">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
                  Contact info
                </div>
                <div class="check-item error">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
                  Quantified achievements
                </div>
                <div class="check-item success">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                  Action verbs (4 found)
                </div>
              </div>
            </div>

            <!-- Keyword Lists -->
            <div class="keyword-section">
              <h4 class="keyword-title success">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                Keywords found (20)
              </h4>
              <div class="pill-container">
                <span class="pill pill-success">python</span><span class="pill pill-success">java</span><span class="pill pill-success">javascript</span><span class="pill pill-success">go</span><span class="pill pill-success">r</span><span class="pill pill-success">html</span><span class="pill pill-success">css</span><span class="pill pill-success">react</span><span class="pill pill-success">sql</span><span class="pill pill-success">mysql</span><span class="pill pill-success">machine learning</span><span class="pill pill-success">ai</span><span class="pill pill-success">git</span><span class="pill pill-success">github</span><span class="pill pill-success">rest api</span><span class="pill pill-success">communication</span><span class="pill pill-success">teamwork</span><span class="pill pill-success">problem solving</span><span class="pill pill-success">collaboration</span><span class="pill pill-success">time management</span>
              </div>
            </div>

            <div class="keyword-section">
              <h4 class="keyword-title warning">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                Suggested keywords to add (30) <span class="arrow-up">^</span>
              </h4>
              <div class="pill-container">
                <span class="pill pill-warning">typescript</span><span class="pill pill-warning">c++</span><span class="pill pill-warning">c#</span><span class="pill pill-warning">php</span><span class="pill pill-warning">ruby</span><span class="pill pill-warning">rust</span><span class="pill pill-warning">swift</span><span class="pill pill-warning">kotlin</span><span class="pill pill-warning">scala</span><span class="pill pill-warning">angular</span><span class="pill pill-warning">vue</span><span class="pill pill-warning">node.js</span><span class="pill pill-warning">express</span><span class="pill pill-warning">django</span><span class="pill pill-warning">flask</span><span class="pill pill-warning">next.js</span><span class="pill pill-warning">tailwind</span><span class="pill pill-warning">bootstrap</span><span class="pill pill-warning">postgresql</span><span class="pill pill-warning">mongodb</span><span class="pill pill-warning">redis</span><span class="pill pill-warning">elasticsearch</span><span class="pill pill-warning">oracle</span><span class="pill pill-warning">firebase</span><span class="pill pill-warning">dynamodb</span><span class="pill pill-warning">aws</span><span class="pill pill-warning">azure</span><span class="pill pill-warning">gcp</span><span class="pill pill-warning">docker</span><span class="pill pill-warning">kubernetes</span>
              </div>
            </div>

            <div class="keyword-section">
              <h4 class="keyword-title error-text">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
                JD terms not in resume (20) <span class="arrow-up">^</span>
              </h4>
              <div class="pill-container">
                <span class="pill pill-error">job</span><span class="pill pill-error">title</span><span class="pill pill-error">developer</span><span class="pill pill-error">intern</span><span class="pill pill-error">description</span><span class="pill pill-error">looking</span><span class="pill pill-error">join</span><span class="pill pill-error">candidate</span><span class="pill pill-error">should</span><span class="pill pill-error">foundation</span><span class="pill pill-error">responsibilities</span><span class="pill pill-error">maintain</span><span class="pill pill-error">build</span><span class="pill pill-error">responsive</span><span class="pill pill-error">consume</span><span class="pill pill-error">apis</span><span class="pill pill-error">databases</span><span class="pill pill-error">write</span><span class="pill pill-error">clean</span><span class="pill pill-error">maintainable</span>
              </div>
            </div>
            
            <div class="quick-fixes">
              <h4 class="quick-fixes-title">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fbbf24" stroke-width="2">
                  <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
                </svg>
                Quick fixes (3)
              </h4>
              <ul class="fixes-list">
                <li><span class="arrow-right">→</span> Add a professional email address</li>
                <li><span class="arrow-right">→</span> Add a phone number</li>
                <li><span class="arrow-right">→</span> Add quantified achievements (e.g. "Reduced load time by 40%")</li>
              </ul>
            </div>

            <div class="full-analysis-banner">
              <span>Want the full breakdown — scores, benchmark, skills gap, improvement roadmap?</span>
              <button class="btn-full-analysis">Run Full Analysis <span class="arrow-right">→</span></button>
            </div>
          </div>
        </div>
      </div>
    </section>
"""

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# Insert before the closing </div> of .app-container
insert_pos = content.rfind("  </div>")
if insert_pos != -1:
    new_content = content[:insert_pos] + html_snippet + "\n" + content[insert_pos:]
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(new_content)
    print("Successfully patched index.html with Resume screen")
else:
    print("Could not find insert position")

# Find the end of steps div
steps_end = content.find("</div>", content.find("class=\"steps\""))

# Add it to the header actions next to btn-signup
home_header_actions = content.find('class="header__actions"')
if home_header_actions != -1:
    btn_start = content.find(">", home_header_actions) + 1
    new_btn = '\n            <button class="btn-resume-tool" onclick="switchScreen(\'screen-resume\')" style="margin-right: 12px; background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2); color: white; padding: 10px 20px; border-radius: 8px; font-weight: 600; cursor: pointer;">Resume Check</button>'
    
    with open("index.html", "r", encoding="utf-8") as f:
        content2 = f.read()
    home_header_actions2 = content2.find('class="header__actions"')
    btn_start2 = content2.find(">", home_header_actions2) + 1
    new_content2 = content2[:btn_start2] + new_btn + content2[btn_start2:]
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(new_content2)
    print("Added button to header")
