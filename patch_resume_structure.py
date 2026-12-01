import re
import os

filepath = r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\index.html"

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

# We will replace everything from <!-- ==================== SCREEN: RESUME SCORE ==================== -->
# to the end of that section </section>

new_section = """    <!-- ==================== SCREEN: RESUME SCORE ==================== -->
    <section class="screen" id="screen-resume">
      <!-- Cosmic background (optional, or solid color) -->
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
      </div>
      
      <div class="screen__content">
        <!-- Go Back Header -->
        <header class="header">
          <div class="logo">
            <span class="logo__star">✦</span>
            <div class="logo__text">
              <span class="logo__name" style="cursor: pointer" onclick="navigateTo('screen-home')">PrepRise</span>
            </div>
          </div>
          <div class="header__actions">
            <button class="btn-back-circle" onclick="navigateTo('screen-home')">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M19 12H5M12 19l-7-7 7-7"/>
              </svg>
            </button>
          </div>
        </header>

        <div class="resume-container">
          <div class="resume-header">
            <h1 class="resume-title"><span class="gradient-text" style="white-space: nowrap;">Resume Score</span></h1>
            <h2 class="resume-subtitle">AI-Powered Analysis</h2>
            <p class="resume-desc">
              Get instant AI-powered feedback on your resume, including ATS keywords, structure, and job-description matching.
            </p>
          </div>

          <!-- Quick ATS Keyword Check Card -->
          <div class="resume-card" id="ats-check-card">
            <div class="resume-card-header">
              <div class="resume-icon" style="background: rgba(14, 165, 233, 0.2); color: #38bdf8;">
                <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <circle cx="11" cy="11" r="8"/>
                  <line x1="21" y1="21" x2="16.65" y2="16.65"/>
                </svg>
              </div>
              <div class="resume-card-title-wrap">
                <h3 class="resume-card-title">Quick ATS Keyword Check</h3>
                <p class="resume-card-subtitle">Instant scan — no upload required.</p>
              </div>
            </div>

            <!-- Inputs for Quick ATS -->
            <div class="resume-inputs-row">
              <div class="resume-input-group">
                <label class="resume-label">Resume text <span class="required">*</span></label>
                <textarea class="resume-textarea" id="resume-text-input" placeholder="Paste your resume content here..." oninput="checkResumeInput()"></textarea>
              </div>
              <div class="resume-input-group">
                <label class="resume-label">Job description <span class="optional">(Optional — for JD match score)</span></label>
                <textarea class="resume-textarea" id="jd-text-input" placeholder="Paste the job description here for a match score..."></textarea>
              </div>
            </div>

            <div class="resume-actions" style="margin-top: 16px;">
              <button class="btn-check-ats" id="btn-check-ats" disabled onclick="runATSCheck()">
                <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
                </svg>
                Check ATS Keywords
              </button>
            </div>

            <!-- Results Area (Hidden initially) -->
            <div class="resume-results" id="resume-results" style="display: none; opacity: 0; transition: opacity 0.4s ease;">
              
              <div class="resume-scores-row">
                <div class="score-circle-wrap">
                  <div class="score-circle ats-score">
                    <svg viewBox="0 0 36 36" class="circular-chart">
                      <path class="circle-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
                      <path class="circle-fg ats" stroke-dasharray="0, 100" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
                    </svg>
                    <span class="score-value error-text" id="dynamic-ats-score">0</span>
                  </div>
                  <span class="score-label error-text">ATS Score</span>
                </div>
                
                <div class="score-circle-wrap">
                  <div class="score-circle jd-match">
                    <svg viewBox="0 0 36 36" class="circular-chart">
                      <path class="circle-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
                      <path class="circle-fg jd" stroke-dasharray="0, 100" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"/>
                    </svg>
                    <span class="score-value warning-text" id="dynamic-jd-score">0</span>
                  </div>
                  <span class="score-label warning-text">JD Match</span>
                </div>

                <div class="checklist" id="dynamic-checklist">
                  <!-- Generated dynamically -->
                </div>
              </div>

              <!-- Keyword Lists -->
              <div class="keyword-section collapsed">
                <h4 class="keyword-title success" onclick="toggleKeywordSection(this)" style="cursor: pointer;">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                  Keywords Found (<span id="dynamic-found-count">0</span>)
                  <span class="chevron-icon">></span>
                </h4>
                <div class="pill-container" id="dynamic-keywords-found"></div>
              </div>

              <div class="keyword-section collapsed">
                <h4 class="keyword-title warning" onclick="toggleKeywordSection(this)" style="cursor: pointer;">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                  Suggested Keywords to Add (<span id="dynamic-suggested-count">0</span>)
                  <span class="chevron-icon">></span>
                </h4>
                <div class="pill-container" id="dynamic-suggested-keywords"></div>
              </div>

              <div class="keyword-section collapsed">
                <h4 class="keyword-title error-text" onclick="toggleKeywordSection(this)" style="cursor: pointer;">
                  <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg>
                  Job Description Terms Not in Resume (<span id="dynamic-missing-count">0</span>)
                  <span class="chevron-icon">></span>
                </h4>
                <div class="pill-container" id="dynamic-missing-terms"></div>
              </div>
              
              <div class="quick-fixes">
                <h4 class="quick-fixes-title">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#fbbf24" stroke-width="2">
                    <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
                  </svg>
                  Quick Fixes (<span id="dynamic-fixes-count">0</span>)
                </h4>
                <ul class="fixes-list" id="dynamic-fixes-list">
                </ul>
              </div>

              <div class="full-analysis-banner" style="margin-bottom: 24px;">
                <span>Want the full breakdown — scores, benchmark, skills gap, improvement roadmap?</span>
                <button class="btn-full-analysis" onclick="document.querySelector('.basic-tab').click(); document.getElementById('ats-check-card').scrollIntoView({behavior:'smooth'});">Run Full Analysis <span class="arrow-right">→</span></button>
              </div>

              <!-- Toggle Tabs -->
              <div class="resume-tabs-container">
                <button class="resume-tab basic-tab active" onclick="switchResumeView('basic', this)">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <circle cx="12" cy="12" r="10"/>
                    <circle cx="12" cy="12" r="6"/>
                    <circle cx="12" cy="12" r="2"/>
                  </svg>
                  Basic Score
                </button>
                <button class="resume-tab jd-tab" onclick="switchResumeView('jd', this)">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M6 3v12"/>
                    <circle cx="6" cy="18" r="3"/>
                    <path d="M6 9h12v-3"/>
                    <circle cx="18" cy="3" r="3"/>
                  </svg>
                  JD Matcher
                </button>
              </div>

              <!-- Views container -->
              <div class="views-container" style="margin-top: 16px;">
                <!-- Basic Score View -->
                <div id="view-basic-score" class="resume-view active">
                  <div class="resume-card" style="margin: 0; padding: 24px;">
                    <h3 class="upload-heading">
                      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
                      Upload Your Resume
                    </h3>
                    
                    <div class="resume-input-group">
                      <label class="resume-label">
                        <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#f43f5e" stroke-width="2"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
                        Target Role <span class="optional">(for personalized analysis)</span>
                      </label>
                      <div class="custom-select-wrapper" id="target-role-wrapper">
                        <div class="custom-select-trigger" onclick="toggleCustomSelect(this)">
                          <span class="custom-select-value">General</span>
                          <svg class="custom-select-icon" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
                            <polyline points="6 9 12 15 18 9"></polyline>
                          </svg>
                        </div>
                        <div class="custom-select-options">
                          <div class="custom-select-option selected" data-value="General" onclick="selectCustomOption(this)">General</div>
                          <div class="custom-select-option" data-value="Software Engineering" onclick="selectCustomOption(this)">Software Engineering</div>
                          <div class="custom-select-option" data-value="Data Science" onclick="selectCustomOption(this)">Data Science</div>
                          <div class="custom-select-option" data-value="Frontend Developer" onclick="selectCustomOption(this)">Frontend Developer</div>
                          <div class="custom-select-option" data-value="Backend Developer" onclick="selectCustomOption(this)">Backend Developer</div>
                          <div class="custom-select-option" data-value="Product Management" onclick="selectCustomOption(this)">Product Management</div>
                        </div>
                        <input type="hidden" id="target-role-select" value="General">
                      </div>
                      <p class="select-hint">
                        <span style="color: #fbbf24;">💡</span> Selecting your target role provides industry-specific scoring and skills gap analysis
                      </p>
                    </div>

                    <div class="resume-dropzone" id="resume-dropzone" onclick="document.getElementById('file-upload').click()">
                      <div class="dropzone-icon">
                        <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="white" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/><polyline points="10 9 9 9 8 9"/></svg>
                      </div>
                      <h4 class="dropzone-title">Drop your resume here or click to browse</h4>
                      <p class="dropzone-subtitle">Supports PDF and TXT files (up to 5MB)</p>
                      <input type="file" id="file-upload" accept=".pdf,.txt" style="display: none;" onchange="handleFileUpload(event)">
                    </div>
                    <div id="file-upload-status" style="display:none; color: #10b981; font-size: 14px; margin-top: 10px; text-align: center;"></div>

                    <div class="divider-or">
                      <span>OR</span>
                    </div>

                    <div class="resume-input-group" style="margin-bottom: 20px;">
                      <textarea class="resume-textarea" id="basic-resume-text" placeholder="Paste your resume content here..." style="min-height: 120px;" oninput="validateAnalyzeBtn()"></textarea>
                    </div>

                    <div class="resume-actions">
                      <button class="btn-analyze-resume" id="btn-analyze-basic" disabled onclick="runFullAnalysis()">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg>
                        Analyze Resume
                      </button>
                    </div>
                  </div>
                </div>

                <!-- JD Matcher View -->
                <div id="view-jd-matcher" class="resume-view" style="display: none;">
                  <div class="resume-card" style="margin: 0; padding: 24px;">
                    <h3 class="upload-heading">
                      <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2"><path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><polyline points="17 8 12 3 7 8"/><line x1="12" y1="3" x2="12" y2="15"/></svg>
                      JD Matcher Analysis
                    </h3>
                    
                    <div class="resume-input-group">
                      <label class="resume-label">Resume text <span class="required">*</span></label>
                      <textarea class="resume-textarea" id="jd-matcher-resume" placeholder="Paste your resume content here..." oninput="validateJDBtn()"></textarea>
                    </div>
                    <div class="resume-input-group">
                      <label class="resume-label">Job description <span class="required">*</span></label>
                      <textarea class="resume-textarea" id="jd-matcher-jd" placeholder="Paste the job description here..." oninput="validateJDBtn()"></textarea>
                    </div>

                    <div class="resume-actions">
                      <button class="btn-analyze-resume" id="btn-analyze-jd" disabled onclick="runJDAnalysis()">
                        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                          <polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/>
                        </svg>
                        Run JD Match
                      </button>
                    </div>
                  </div>
                </div>
              </div>
            </div> <!-- End results -->
          </div>
        </div>
      </div>
    </section>
"""

# Extract the part to replace
start_comment = "<!-- ==================== SCREEN: RESUME SCORE ==================== -->"
pattern = re.compile(f"{start_comment}.*?</section>", re.DOTALL)
new_content = pattern.sub(new_section.replace('\\', '\\\\'), content, count=1)

with open(filepath, 'w', encoding='utf-8') as f:
    f.write(new_content)

print("index.html structure updated successfully.")
