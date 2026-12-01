import os
import sys

APP_JS = "app.js"
STYLE_CSS = "style.css"

with open(APP_JS, "r", encoding="utf-8") as f:
    app_content = f.read()

target_segment = """function handleFileUpload(event) {
  const file = event.target.files[0];
  if (file) {
    document.getElementById('file-upload-status').style.display = 'block';
    document.getElementById('file-upload-status').innerHTML = `File uploaded: <b>${file.name}</b> <span style="margin-left: 10px; cursor:pointer; color: #f43f5e;" onclick="removeFile(event)">Remove</span>`;
    document.getElementById('btn-analyze-basic').disabled = false;
  }
}

function removeFile(event) {
  event.stopPropagation();
  document.getElementById('file-upload').value = '';
  document.getElementById('file-upload-status').style.display = 'none';
  validateAnalyzeBtn();
}

function validateAnalyzeBtn() {
  const text = document.getElementById('basic-resume-text').value;
  const file = document.getElementById('file-upload').files[0];
  document.getElementById('btn-analyze-basic').disabled = (!text.trim() && !file);
}

function validateJDBtn() {
  const res = document.getElementById('jd-matcher-resume').value;
  const jd = document.getElementById('jd-matcher-jd').value;
  document.getElementById('btn-analyze-jd').disabled = (!res.trim() || !jd.trim());
}

function runFullAnalysis() {
  alert("Analyzing resume... This will redirect to the full analysis page.");
}"""

replacement_segment = """// ============================================
// COMPLETE RESUME ANALYSIS (BASIC SCORE TAB)
// ============================================
let currentUploadedResumeFile = null;

function escapeHtml(str) {
  if (str === null || str === undefined) return '';
  return String(str)
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;')
    .replace(/"/g, '&quot;')
    .replace(/'/g, '&#39;');
}

function handleFileUpload(event) {
  const file = event.target.files && event.target.files[0];
  if (file) {
    setUploadedResumeFile(file);
  }
}

function handleBasicResumeDragOver(e) {
  e.preventDefault();
  e.stopPropagation();
  const dz = document.getElementById('basic-resume-dropzone');
  if (dz) dz.classList.add('resume-dropzone--dragover');
}

function handleBasicResumeDragLeave(e) {
  e.preventDefault();
  e.stopPropagation();
  const dz = document.getElementById('basic-resume-dropzone');
  if (dz) dz.classList.remove('resume-dropzone--dragover');
}

function handleBasicResumeDrop(e) {
  e.preventDefault();
  e.stopPropagation();
  const dz = document.getElementById('basic-resume-dropzone');
  if (dz) dz.classList.remove('resume-dropzone--dragover');
  if (e.dataTransfer && e.dataTransfer.files && e.dataTransfer.files.length > 0) {
    setUploadedResumeFile(e.dataTransfer.files[0]);
  }
}

function setUploadedResumeFile(file) {
  currentUploadedResumeFile = file;
  const statusEl = document.getElementById('file-upload-status');
  if (statusEl) {
    const sizeKB = (file.size / 1024).toFixed(1);
    statusEl.style.display = 'block';
    statusEl.innerHTML = `<span style="display: inline-flex; align-items: center; gap: 6px; color: #10b981; font-weight: 600;">
      <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
      File uploaded: <b>${escapeHtml(file.name)}</b> <span style="font-size: 12px; opacity: 0.85;">(${sizeKB} KB)</span>
    </span>
    <button type="button" onclick="removeFile(event)" style="background: none; border: none; margin-left: 12px; cursor: pointer; color: #f43f5e; font-weight: 600; text-decoration: underline;">Remove</button>`;
  }
  validateAnalyzeBtn();
}

function removeFile(event) {
  if (event) event.stopPropagation();
  currentUploadedResumeFile = null;
  const fileInput = document.getElementById('file-upload');
  if (fileInput) fileInput.value = '';
  const statusEl = document.getElementById('file-upload-status');
  if (statusEl) statusEl.style.display = 'none';
  validateAnalyzeBtn();
}

function validateAnalyzeBtn() {
  const textInput = document.getElementById('basic-resume-text');
  const text = textInput ? textInput.value : '';
  const btn = document.getElementById('btn-analyze-basic');
  if (btn) {
    btn.disabled = (!text.trim() && !currentUploadedResumeFile);
  }
}

function validateJDBtn() {
  const res = document.getElementById('jd-matcher-resume').value;
  const jd = document.getElementById('jd-matcher-jd').value;
  document.getElementById('btn-analyze-jd').disabled = (!res.trim() || !jd.trim());
}

function readFileAsBase64(file) {
  return new Promise((resolve, reject) => {
    const reader = new FileReader();
    reader.onload = () => resolve(reader.result);
    reader.onerror = error => reject(error);
    reader.readAsDataURL(file);
  });
}

async function runFullAnalysis() {
  const btn = document.getElementById('btn-analyze-basic');
  const textInput = document.getElementById('basic-resume-text');
  const text = textInput ? textInput.value.trim() : '';
  const roleSelect = document.getElementById('target-role-select');
  const targetRole = (roleSelect && roleSelect.value) ? roleSelect.value : 'General';

  if (!currentUploadedResumeFile && !text) {
    alert("Please select a resume file (PDF, DOCX, TXT) or paste your resume content.");
    return;
  }

  // Loading state on button
  if (btn) {
    btn.disabled = true;
    btn.innerHTML = `<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="spin"><path d="M21 12a9 9 0 1 1-6.219-8.56"/></svg> <span>Analyzing Resume with AI...</span>`;
  }

  try {
    let payload = {
      target_role: targetRole
    };

    if (currentUploadedResumeFile) {
      payload.filename = currentUploadedResumeFile.name;
      const base64Data = await readFileAsBase64(currentUploadedResumeFile);
      payload.file_base64 = base64Data;
    } else {
      payload.filename = "resume.txt";
      payload.resume_text = text;
    }

    const res = await fetch('/api/upload-resume', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });

    const data = await res.json();
    if (!res.ok || data.status === 'error') {
      throw new Error(data.message || 'Failed to analyze resume.');
    }

    // Save profile globally for mock interview integration
    window.lastAnalyzedResumeData = data;
    if (data.profile) {
      window.activeResumeProfile = data.profile;
      window.currentResumeProfile = data.profile;
      window.currentResumeFile = currentUploadedResumeFile;
    }

    renderBasicResumeAnalysis(data);

  } catch (err) {
    console.error("[Resume Analysis Error]:", err);
    alert("Resume Analysis Error: " + (err.message || "Failed to process resume. Please ensure file is a valid PDF or text document."));
  } finally {
    if (btn) {
      btn.disabled = false;
      btn.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/></svg> Analyze Resume`;
    }
  }
}

function renderBasicResumeAnalysis(data) {
  const analysis = data.analysis || {};
  const profile = data.profile || {};
  const filename = data.filename || (currentUploadedResumeFile ? currentUploadedResumeFile.name : 'Resume');
  const targetRole = analysis.target_role || data.target_role || 'General';
  const atsScore = Math.round(analysis.ats_score || 78);
  const scoreGrade = analysis.score_grade || (atsScore >= 80 ? 'Exceptional' : (atsScore >= 65 ? 'Strong' : 'Moderate'));
  const gradeColor = analysis.grade_color || (atsScore >= 80 ? '#10b981' : (atsScore >= 65 ? '#06b6d4' : '#eab308'));
  const roleMatchPct = Math.round(analysis.role_match_pct || 75);
  const candidateName = profile.name || 'Candidate';
  const verdict = analysis.verdict || `Resume demonstrates strong foundational credentials for ${targetRole} opportunities.`;
  const metrics = analysis.metrics || {};
  const contact = analysis.contact_info || {};
  const catSkills = analysis.categorized_skills || {};
  const roleMatching = analysis.role_matching || {};
  const matchedKw = roleMatching.matched_keywords || [];
  const missingKw = roleMatching.missing_keywords || [];
  const strengths = analysis.strengths || [];
  const fixes = analysis.actionable_fixes || [];
  const projects = profile.projects || [];
  const education = profile.education || [];

  const resultsContainer = document.getElementById('basic-analysis-results');
  const inputsContainer = document.getElementById('basic-upload-inputs-container');

  if (!resultsContainer) return;

  const languages = catSkills.languages || [];
  const frameworks = catSkills.frameworks || [];
  const databases = catSkills.databases || [];
  const tools = catSkills.tools || [];
  const allSkills = catSkills.all || profile.skills || [];

  let html = `
    <div class="resume-report-wrapper">
      <!-- Report Header -->
      <div class="resume-report-header">
        <div class="report-header-left">
          <div class="report-badge">✦ AI RESUME AUDIT COMPLETE</div>
          <h2 class="report-title">Comprehensive ATS & Role Evaluation</h2>
          <div class="report-meta-tags">
            <span class="report-meta-chip">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/><circle cx="12" cy="7" r="4"/></svg>
              <b>${escapeHtml(candidateName)}</b>
            </span>
            <span class="report-meta-chip role-chip">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><circle cx="12" cy="12" r="6"/><circle cx="12" cy="12" r="2"/></svg>
              Target: <b>${escapeHtml(targetRole)}</b>
            </span>
            <span class="report-meta-chip">
              <svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/></svg>
              ${escapeHtml(filename)}
            </span>
          </div>
        </div>
        <div class="report-header-right">
          <button class="btn-reupload-ghost" onclick="resetBasicResumeAnalysis()">
            <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>
            Re-Analyze Another
          </button>
        </div>
      </div>

      <!-- Hero Score & Verdict Card -->
      <div class="resume-report-hero-card">
        <div class="hero-gauge-col">
          <div class="hero-circular-gauge">
            <svg viewBox="0 0 36 36" class="circular-chart">
              <path class="circle-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" stroke="rgba(255,255,255,0.1)"></path>
              <path class="circle-fg" stroke="${gradeColor}" stroke-dasharray="${atsScore}, 100" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831"></path>
            </svg>
            <div class="gauge-center-content">
              <span class="gauge-score-num" style="color: ${gradeColor};">${atsScore}</span>
              <span class="gauge-score-sub">/ 100</span>
            </div>
          </div>
          <div class="report-grade-pill" style="background: ${gradeColor}22; color: ${gradeColor}; border-color: ${gradeColor}55;">
            ${scoreGrade} Match
          </div>
          <span class="gauge-caption">Overall ATS Rating</span>
        </div>

        <div class="hero-details-col">
          <!-- Role match meter -->
          <div class="role-match-meter-wrap">
            <div class="meter-labels">
              <span class="meter-title">
                <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg>
                Role Alignment: <b>${escapeHtml(targetRole)}</b>
              </span>
              <span class="meter-val" style="color: #38bdf8;">${roleMatchPct}% Match</span>
            </div>
            <div class="report-meter-track">
              <div class="report-meter-bar" style="width: ${roleMatchPct}%;"></div>
            </div>
          </div>

          <!-- Contact Signals -->
          <div class="contact-signals-row">
            <div class="contact-signal ${contact.email ? 'signal--valid' : 'signal--missing'}">
              <span>${contact.email ? '✓' : '✗'}</span>
              <span>Email ${contact.email ? 'Verified' : 'Missing'}</span>
            </div>
            <div class="contact-signal ${contact.phone ? 'signal--valid' : 'signal--missing'}">
              <span>${contact.phone ? '✓' : '✗'}</span>
              <span>Phone ${contact.phone ? 'Verified' : 'Missing'}</span>
            </div>
            <div class="contact-signal ${contact.has_linkedin ? 'signal--valid' : 'signal--missing'}">
              <span>${contact.has_linkedin ? '✓' : '✗'}</span>
              <span>LinkedIn ${contact.has_linkedin ? 'Found' : 'Not Linked'}</span>
            </div>
            <div class="contact-signal ${contact.has_github ? 'signal--valid' : 'signal--missing'}">
              <span>${contact.has_github ? '✓' : '✗'}</span>
              <span>GitHub ${contact.has_github ? 'Found' : 'Not Linked'}</span>
            </div>
          </div>

          <!-- Executive AI Verdict -->
          <div class="report-verdict-box">
            <div class="verdict-icon">✦</div>
            <div class="verdict-body">
              <div class="verdict-heading">AI Executive Summary</div>
              <p class="verdict-text">${escapeHtml(verdict)}</p>
            </div>
          </div>
        </div>
      </div>

      <!-- 4 Core Pillars of Assessment -->
      <div class="pillars-section-title">
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2"><rect x="3" y="3" width="18" height="18" rx="2" ry="2"/><line x1="3" y1="9" x2="21" y2="9"/><line x1="9" y1="21" x2="9" y2="9"/></svg>
        <span>Evaluation Breakdown Across Core Pillars</span>
      </div>

      <div class="pillars-grid">
        <!-- ATS Compatibility -->
        <div class="pillar-card">
          <div class="pillar-header">
            <span class="pillar-icon">📑</span>
            <div class="pillar-score-badge" style="background: rgba(16,185,129,0.15); color: #10b981;">
              ${metrics.ats_compatibility ? metrics.ats_compatibility.score : 85}%
            </div>
          </div>
          <h4 class="pillar-name">ATS Compatibility</h4>
          <p class="pillar-rating">${metrics.ats_compatibility ? metrics.ats_compatibility.rating : 'ATS Optimized'}</p>
          <div class="pillar-detail">Document structure, headers, and bullet formatting align with scanner parser requirements.</div>
        </div>

        <!-- Skills Depth -->
        <div class="pillar-card">
          <div class="pillar-header">
            <span class="pillar-icon">⚡</span>
            <div class="pillar-score-badge" style="background: rgba(56,189,248,0.15); color: #38bdf8;">
              ${metrics.skills_depth ? metrics.skills_depth.score : 80}%
            </div>
          </div>
          <h4 class="pillar-name">Skills Depth</h4>
          <p class="pillar-rating">${allSkills.length} Technical Skills Found</p>
          <div class="pillar-detail">Evaluates breadth across programming languages, database systems, and modern libraries.</div>
        </div>

        <!-- Experience & Impact -->
        <div class="pillar-card">
          <div class="pillar-header">
            <span class="pillar-icon">💼</span>
            <div class="pillar-score-badge" style="background: rgba(245,158,11,0.15); color: #f59e0b;">
              ${metrics.experience_impact ? metrics.experience_impact.score : 70}%
            </div>
          </div>
          <h4 class="pillar-name">Experience & Impact</h4>
          <p class="pillar-rating">${projects.length + (profile.internships ? profile.internships.length : 0)} Practical Works</p>
          <div class="pillar-detail">Measures hands-on software development, real-world project scope, and quantified metrics.</div>
        </div>

        <!-- Education Credentials -->
        <div class="pillar-card">
          <div class="pillar-header">
            <span class="pillar-icon">🎓</span>
            <div class="pillar-score-badge" style="background: rgba(168,85,247,0.15); color: #c084fc;">
              ${metrics.education_strength ? metrics.education_strength.score : 90}%
            </div>
          </div>
          <h4 class="pillar-name">Education & Pedigree</h4>
          <p class="pillar-rating">${education.length > 0 ? (education[0].degree || 'Degree Verified') : 'Academic Record'}</p>
          <div class="pillar-detail">${education.length > 0 && education[0].institution ? education[0].institution : 'Accredited coursework identified.'}</div>
        </div>
      </div>

      <!-- Target Role Keywords Grid -->
      <div class="role-keywords-card">
        <div class="card-section-header">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#f43f5e" stroke-width="2"><circle cx="12" cy="12" r="10"/><path d="M12 8v4"/><path d="M12 16h.01"/></svg>
          <h4>Target Role Keyword Alignment (${escapeHtml(targetRole)})</h4>
        </div>
        <div class="keywords-columns">
          <div class="kw-col">
            <div class="kw-col-label kw-label--matched">
              <span>✓ Matched Keywords in Resume (${matchedKw.length})</span>
            </div>
            <div class="kw-chips-wrap">
              ${matchedKw.length > 0 
                ? matchedKw.map(k => `<span class="kw-chip kw-chip--matched">✓ ${escapeHtml(k)}</span>`).join('') 
                : `<span class="kw-empty-msg">No exact role keywords identified.</span>`}
            </div>
          </div>

          <div class="kw-col">
            <div class="kw-col-label kw-label--missing">
              <span>+ Recommended Keywords to Boost ATS Score (${missingKw.length})</span>
            </div>
            <div class="kw-chips-wrap">
              ${missingKw.length > 0 
                ? missingKw.map(k => `<span class="kw-chip kw-chip--missing">+ ${escapeHtml(k)}</span>`).join('') 
                : `<span class="kw-empty-msg">All high-priority role keywords detected!</span>`}
            </div>
          </div>
        </div>
      </div>

      <!-- Categorized Skills Cloud -->
      <div class="skills-cloud-card">
        <div class="card-section-header">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#38bdf8" stroke-width="2"><polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/></svg>
          <h4>Extracted Technical Skillset (${allSkills.length})</h4>
        </div>

        <div class="skills-category-groups">
          ${languages.length > 0 ? `
            <div class="skill-cat-row">
              <span class="skill-cat-label">Languages:</span>
              <div class="skill-chips-row">
                ${languages.map(s => `<span class="tech-chip tech-chip--lang">${escapeHtml(s)}</span>`).join('')}
              </div>
            </div>` : ''}

          ${frameworks.length > 0 ? `
            <div class="skill-cat-row">
              <span class="skill-cat-label">Frameworks:</span>
              <div class="skill-chips-row">
                ${frameworks.map(s => `<span class="tech-chip tech-chip--fw">${escapeHtml(s)}</span>`).join('')}
              </div>
            </div>` : ''}

          ${databases.length > 0 ? `
            <div class="skill-cat-row">
              <span class="skill-cat-label">Databases:</span>
              <div class="skill-chips-row">
                ${databases.map(s => `<span class="tech-chip tech-chip--db">${escapeHtml(s)}</span>`).join('')}
              </div>
            </div>` : ''}

          ${tools.length > 0 ? `
            <div class="skill-cat-row">
              <span class="skill-cat-label">Tools & Cloud:</span>
              <div class="skill-chips-row">
                ${tools.map(s => `<span class="tech-chip tech-chip--tool">${escapeHtml(s)}</span>`).join('')}
              </div>
            </div>` : ''}

          ${(languages.length === 0 && frameworks.length === 0 && databases.length === 0 && tools.length === 0 && allSkills.length > 0) ? `
            <div class="skill-cat-row">
              <span class="skill-cat-label">Identified:</span>
              <div class="skill-chips-row">
                ${allSkills.map(s => `<span class="tech-chip">${escapeHtml(s)}</span>`).join('')}
              </div>
            </div>` : ''}
        </div>
      </div>

      <!-- Projects Showcase (if available) -->
      ${projects.length > 0 ? `
        <div class="projects-showcase-card">
          <div class="card-section-header">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#a855f7" stroke-width="2"><path d="M22 19a2 2 0 0 1-2 2H4a2 2 0 0 1-2-2V5a2 2 0 0 1 2-2h5l2 3h9a2 2 0 0 1 2 2z"/></svg>
            <h4>Detected Engineering Projects (${projects.length})</h4>
          </div>
          <div class="projects-list-grid">
            ${projects.map(p => `
              <div class="project-mini-card">
                <div class="project-mini-name">🚀 ${escapeHtml(p.name || 'Technical Project')}</div>
                ${p.description ? `<p class="project-mini-desc">${escapeHtml(p.description)}</p>` : ''}
                ${(p.technologies && p.technologies.length > 0) ? `
                  <div class="project-mini-tags">
                    ${p.technologies.map(t => `<span class="mini-tag">${escapeHtml(t)}</span>`).join('')}
                  </div>` : ''}
              </div>
            `).join('')}
          </div>
        </div>
      ` : ''}

      <!-- Strengths and Actionable Fixes (Comparison Grid) -->
      <div class="insights-dual-grid">
        <!-- Key Strengths -->
        <div class="insights-card strengths-card">
          <div class="insights-card-header">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#10b981" stroke-width="2.5"><polyline points="20 6 9 17 4 12"/></svg>
            <h4>Key Resume Strengths</h4>
          </div>
          <ul class="insights-list">
            ${strengths.map(s => `
              <li class="insight-item strength-item">
                <span class="insight-dot green">✓</span>
                <span>${escapeHtml(s)}</span>
              </li>
            `).join('')}
          </ul>
        </div>

        <!-- Actionable Fixes -->
        <div class="insights-card fixes-card">
          <div class="insights-card-header">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#f59e0b" stroke-width="2.5"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg>
            <h4>Actionable ATS Improvements</h4>
          </div>
          <ul class="insights-list">
            ${fixes.map(f => `
              <li class="insight-item fix-item">
                <span class="insight-dot amber">▲</span>
                <span>${escapeHtml(f)}</span>
              </li>
            `).join('')}
          </ul>
        </div>
      </div>

      <!-- Action Footer -->
      <div class="report-actions-footer">
        <button class="btn-report-reset" onclick="resetBasicResumeAnalysis()">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>
          Upload Another Resume
        </button>
        <button class="btn-report-interview" onclick="startInterviewFromResumeReport()">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="5 3 19 12 5 21 5 3"/></svg>
          Practice Mock Interview with this Resume
        </button>
      </div>
    </div>
  `;

  resultsContainer.innerHTML = html;

  // Smoothly transition from upload form to complete report
  if (inputsContainer) inputsContainer.style.display = 'none';
  resultsContainer.style.display = 'block';
  setTimeout(() => {
    resultsContainer.style.opacity = '1';
    resultsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
  }, 40);
}

function resetBasicResumeAnalysis() {
  const resultsContainer = document.getElementById('basic-analysis-results');
  const inputsContainer = document.getElementById('basic-upload-inputs-container');
  if (resultsContainer) {
    resultsContainer.style.opacity = '0';
    setTimeout(() => {
      resultsContainer.style.display = 'none';
      if (inputsContainer) {
        inputsContainer.style.display = 'block';
        inputsContainer.scrollIntoView({ behavior: 'smooth', block: 'start' });
      }
    }, 300);
  }
}

function startInterviewFromResumeReport() {
  if (window.activeResumeProfile) {
    window.currentResumeProfile = window.activeResumeProfile;
  }
  if (typeof navigateTo === 'function') {
    navigateTo('screen-resume-upload');
  }
}"""

if target_segment not in app_content:
    print("ERROR: Target segment not found in app.js!")
    sys.exit(1)

new_app_content = app_content.replace(target_segment, replacement_segment, 1)

with open(APP_JS, "w", encoding="utf-8") as f:
    f.write(new_app_content)

print("SUCCESS: app.js patched successfully!")
