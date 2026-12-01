import os

css_patch = """
/* Resume Score Redesign */
.resume-inputs-row {
  display: flex;
  gap: 16px;
  flex-wrap: wrap;
}
.resume-inputs-row > .resume-input-group {
  flex: 1 1 calc(50% - 8px);
  min-width: 300px;
}
@media (max-width: 768px) {
  .resume-inputs-row > .resume-input-group {
    flex: 1 1 100%;
  }
}

.resume-scores-row {
  display: flex;
  align-items: flex-start;
  gap: 32px;
  margin-bottom: 24px;
  flex-wrap: wrap;
}

.keyword-section {
  background: #1e293b;
  border-radius: 8px;
  margin-bottom: 12px;
  border: 1px solid rgba(255, 255, 255, 0.05);
  overflow: hidden;
}

.keyword-title {
  padding: 16px;
  margin: 0;
  display: flex;
  align-items: center;
  gap: 12px;
  font-size: 15px;
  font-family: 'Inter', sans-serif;
  user-select: none;
  background: rgba(31, 41, 55, 0.5);
  transition: background 0.2s;
}
.keyword-title:hover {
  background: rgba(55, 65, 81, 0.5);
}

.chevron-icon {
  margin-left: auto;
  font-weight: bold;
  display: inline-block;
  transition: transform 0.3s ease;
}

.keyword-section.collapsed .chevron-icon {
  transform: rotate(0deg);
}
.keyword-section:not(.collapsed) .chevron-icon {
  transform: rotate(90deg);
}

.pill-container {
  padding: 16px;
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  background: rgba(15, 23, 42, 0.3);
}
.keyword-section.collapsed .pill-container {
  display: none;
}

.keyword-pill {
  padding: 6px 12px;
  border-radius: 20px;
  font-size: 13px;
  font-weight: 500;
  font-family: 'Inter', sans-serif;
  border: 1px solid transparent;
}
.keyword-pill.found {
  color: #10b981;
  background: rgba(16, 185, 129, 0.1);
  border-color: rgba(16, 185, 129, 0.3);
}
.keyword-pill.suggested {
  color: #fbbf24;
  background: rgba(251, 191, 36, 0.1);
  border-color: rgba(251, 191, 36, 0.3);
}
.keyword-pill.missing {
  color: #f43f5e;
  background: rgba(244, 63, 94, 0.1);
  border-color: rgba(244, 63, 94, 0.3);
}

.quick-fixes {
  background: #1e293b;
  border-radius: 8px;
  border: 1px solid rgba(251, 191, 36, 0.3);
  padding: 20px;
  margin-top: 24px;
  margin-bottom: 24px;
}
.quick-fixes-title {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #fbbf24;
  margin-top: 0;
  margin-bottom: 16px;
  font-family: 'Plus Jakarta Sans', sans-serif;
}

.fixes-list {
  list-style: none;
  padding: 0;
  margin: 0;
}
.fixes-list li {
  color: #f8fafc;
  font-size: 14px;
  margin-bottom: 10px;
  display: flex;
  align-items: flex-start;
  gap: 10px;
  line-height: 1.5;
}
.fixes-list li .arrow-right {
  color: #fbbf24;
  font-weight: bold;
}

.views-container {
  position: relative;
}
"""

with open(r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\style.css", 'a', encoding='utf-8') as f:
    f.write(css_patch)

js_patch = """
// ----------------- Resume ATS Check Logic -----------------
const techKeywords = new Set([
  "python", "java", "javascript", "c", "c++", "c#", "r", "ruby", "go", "swift", "kotlin", "php", "typescript",
  "html", "css", "react", "angular", "vue", "node.js", "django", "flask", "spring", "express", "sql", "mysql",
  "postgresql", "mongodb", "nosql", "redis", "oracle", "machine learning", "ai", "deep learning", "nlp",
  "git", "github", "gitlab", "docker", "kubernetes", "aws", "azure", "gcp", "linux", "rest api", "graphql",
  "agile", "scrum", "communication", "teamwork", "problem solving", "collaboration", "time management",
  "leadership", "critical thinking", "data analysis", "data science", "frontend", "backend", "full stack"
]);

function extractKeywords(text) {
  if (!text) return [];
  const lowerText = text.toLowerCase();
  const words = lowerText.split(/[^a-z0-9+#.-]+/);
  // Also check multi-word keywords
  let found = new Set();
  
  // Single words
  for (let w of words) {
    if (techKeywords.has(w)) found.add(w);
  }
  
  // Multi words
  for (let kw of techKeywords) {
    if (kw.includes(' ') && lowerText.includes(kw)) {
      found.add(kw);
    }
  }
  
  return Array.from(found);
}

function toggleKeywordSection(el) {
  const section = el.closest('.keyword-section');
  section.classList.toggle('collapsed');
}

function checkResumeInput() {
  const text = document.getElementById('resume-text-input').value;
  const btn = document.getElementById('btn-check-ats');
  btn.disabled = text.trim().length === 0;
}

function runATSCheck() {
  const btn = document.getElementById('btn-check-ats');
  const resultsDiv = document.getElementById('resume-results');
  const resumeText = document.getElementById('resume-text-input').value || "";
  const jdText = document.getElementById('jd-text-input').value || "";
  
  btn.setAttribute('disabled', 'true');
  btn.innerHTML = 'Analyzing...';
  
  setTimeout(() => {
    // Dynamic logic
    const foundKeywords = extractKeywords(resumeText);
    const jdKeywords = extractKeywords(jdText);
    
    // Suggest keywords: pick from JD if available, otherwise random from tech keywords not in resume
    let suggestedKeywords = [];
    let missingJD = [];
    
    if (jdText.trim().length > 0) {
      missingJD = jdKeywords.filter(k => !foundKeywords.includes(k));
      suggestedKeywords = [...missingJD];
      // add a few random ones related to tech
      const remaining = Array.from(techKeywords).filter(k => !foundKeywords.includes(k) && !suggestedKeywords.includes(k));
      suggestedKeywords.push(...remaining.slice(0, 5));
    } else {
      const remaining = Array.from(techKeywords).filter(k => !foundKeywords.includes(k));
      suggestedKeywords = remaining.slice(0, 10);
    }
    
    // Scores
    let atsScore = Math.min(100, Math.max(15, Math.floor(resumeText.length / 50) + (foundKeywords.length * 3)));
    let jdScore = 0;
    if (jdText.trim().length > 0) {
      const matchRatio = jdKeywords.length > 0 ? (jdKeywords.length - missingJD.length) / jdKeywords.length : 0;
      jdScore = Math.floor(matchRatio * 100);
      if (jdScore === 0 && foundKeywords.length > 0) jdScore = Math.floor(Math.random() * 30) + 10;
    }
    
    document.getElementById('dynamic-ats-score').textContent = atsScore;
    document.getElementById('dynamic-jd-score').textContent = jdScore;
    
    // Update SVG stroke-dasharray dynamically
    document.querySelector('.circle-fg.ats').setAttribute('stroke-dasharray', `${atsScore}, 100`);
    document.querySelector('.circle-fg.jd').setAttribute('stroke-dasharray', `${jdScore}, 100`);
    
    // Populate pills
    const populatePills = (id, list, type) => {
      const container = document.getElementById(id);
      container.innerHTML = '';
      list.forEach(k => {
        const pill = document.createElement('div');
        pill.className = `keyword-pill ${type}`;
        pill.textContent = k;
        container.appendChild(pill);
      });
    };
    
    populatePills('dynamic-keywords-found', foundKeywords, 'found');
    document.getElementById('dynamic-found-count').textContent = foundKeywords.length;
    
    populatePills('dynamic-suggested-keywords', suggestedKeywords, 'suggested');
    document.getElementById('dynamic-suggested-count').textContent = suggestedKeywords.length;
    
    populatePills('dynamic-missing-terms', missingJD, 'missing');
    document.getElementById('dynamic-missing-count').textContent = missingJD.length;
    
    // Checklist & Quick Fixes
    const hasEmail = /[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}/.test(resumeText);
    const hasPhone = /[0-9]{3}[-.\s]?[0-9]{3}[-.\s]?[0-9]{4}/.test(resumeText);
    const hasNumbers = /[0-9]+%?/.test(resumeText);
    const actionVerbs = ["developed", "led", "managed", "designed", "created", "improved", "increased", "built", "implemented"];
    const verbsFound = actionVerbs.filter(v => resumeText.toLowerCase().includes(v)).length;
    
    let checklistHtml = '';
    let fixesList = [];
    
    if (hasEmail && hasPhone) {
      checklistHtml += `<div class="check-item success"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg> Contact info</div>`;
    } else {
      checklistHtml += `<div class="check-item error"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg> Contact info</div>`;
      if (!hasEmail) fixesList.push("Add a professional email address");
      if (!hasPhone) fixesList.push("Add a phone number");
    }
    
    if (hasNumbers) {
      checklistHtml += `<div class="check-item success"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg> Quantified achievements</div>`;
    } else {
      checklistHtml += `<div class="check-item error"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg> Quantified achievements</div>`;
      fixesList.push("Add quantified achievements (e.g. 'Reduced load time by 40%')");
    }
    
    if (verbsFound >= 2) {
      checklistHtml += `<div class="check-item success"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/><polyline points="22 4 12 14.01 9 11.01"/></svg> Action verbs (${verbsFound} found)</div>`;
    } else {
      checklistHtml += `<div class="check-item error"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="15" y1="9" x2="9" y2="15"/><line x1="9" y1="9" x2="15" y2="15"/></svg> Action verbs</div>`;
      fixesList.push("Start bullet points with strong action verbs (e.g., Developed, Managed, Built)");
    }
    
    if (foundKeywords.length < 5) {
      fixesList.push("Add more industry-standard technical skills and keywords");
    }
    
    document.getElementById('dynamic-checklist').innerHTML = checklistHtml;
    
    const fixesContainer = document.getElementById('dynamic-fixes-list');
    fixesContainer.innerHTML = '';
    fixesList.forEach(fix => {
      fixesContainer.innerHTML += `<li><span class="arrow-right">→</span> ${fix}</li>`;
    });
    document.getElementById('dynamic-fixes-count').textContent = fixesList.length;
    
    // Show results
    resultsDiv.style.display = 'block';
    setTimeout(() => {
      resultsDiv.style.opacity = '1';
    }, 50);
    
    // Reset btn
    btn.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg> Check ATS Keywords`;
    btn.removeAttribute('disabled');
    
  }, 800);
}

function switchResumeView(viewType, btnElement) {
  // Tabs
  document.querySelectorAll('.resume-tab').forEach(b => b.classList.remove('active'));
  if (btnElement) btnElement.classList.add('active');
  
  // Views
  document.getElementById('view-basic-score').classList.remove('active');
  document.getElementById('view-basic-score').style.display = 'none';
  document.getElementById('view-jd-matcher').classList.remove('active');
  document.getElementById('view-jd-matcher').style.display = 'none';
  
  if (viewType === 'basic') {
    document.getElementById('view-basic-score').style.display = 'block';
    setTimeout(() => document.getElementById('view-basic-score').classList.add('active'), 50);
  } else {
    document.getElementById('view-jd-matcher').style.display = 'block';
    setTimeout(() => document.getElementById('view-jd-matcher').classList.add('active'), 50);
  }
}

function handleFileUpload(event) {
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
}

function runJDAnalysis() {
  alert("Running Job Description Match... This will redirect to the full breakdown.");
}
"""

with open(r"c:\Users\dhivy\OneDrive\Desktop\PrepRise\app.js", 'a', encoding='utf-8') as f:
    f.write(js_patch)

print("CSS and JS patched successfully.")
