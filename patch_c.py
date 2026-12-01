import re
import json
import os

with open("raw_c_prompt.txt", "r", encoding="utf-8") as f:
    text = f.read()

questions = []
# Split by numbers followed by dot and space (e.g. "1. ")
parts = re.split(r'\n(\d+)\.\s', text)

# Parts contains: [preamble, "1", "Check Even or Odd\nQuestion...", "2", ...]
for i in range(1, len(parts), 2):
    num = int(parts[i])
    content = parts[i+1]
    
    # Extract Title, Question, Answer
    title_match = re.match(r'(.*?)\n', content)
    title = title_match.group(1).strip() if title_match else ""
    
    q_match = re.search(r'Question:\s*(.*?)\nAnswer:\s*\n(.*)', content, re.DOTALL)
    if q_match:
        question_text = q_match.group(1).strip()
        code_text = q_match.group(2).strip()
    else:
        continue
    
    # Remove section headers like "🔹 Arrays" that might be appended to the code text
    code_text = re.sub(r'\n🔹.*', '', code_text)
    
    questions.append({
        "id": num,
        "title": title,
        "question": question_text,
        "concept": "A C program to solve the problem.",
        "code": code_text,
        "category": "All"
    })

# Now format them into JS code
js_array = "const cInterviewQuestions = [\n"
for q in questions:
    code_escaped = q['code'].replace('`', '\\`')
    js_array += f"""  {{
    id: {q['id']},
    title: "{q['title'].replace('"', '\\"')}",
    question: "{q['question'].replace('"', '\\"')}",
    concept: "C Programming Logic",
    code: `{code_escaped}`,
    category: "Basics"
  }},
"""
js_array += "];\n\n"

# Add the functions to app.js
js_functions = """
let activeCInterviewCategory = 'All';
let activeCInterviewSearch = '';

function renderCInterviewList(category = activeCInterviewCategory, search = activeCInterviewSearch) {
  const container = document.getElementById('c-interview-list');
  if (!container) return;

  activeCInterviewCategory = category;
  activeCInterviewSearch = search.toLowerCase().trim();

  let filtered = cInterviewQuestions.filter(q => {
    const matchesCat = (activeCInterviewCategory === 'All' || q.category.toLowerCase() === activeCInterviewCategory.toLowerCase());
    const matchesSearch = !activeCInterviewSearch || 
      q.title.toLowerCase().includes(activeCInterviewSearch) ||
      q.question.toLowerCase().includes(activeCInterviewSearch) ||
      q.code.toLowerCase().includes(activeCInterviewSearch) ||
      q.concept.toLowerCase().includes(activeCInterviewSearch);
    return matchesCat && matchesSearch;
  });

  if (filtered.length === 0) {
    container.innerHTML = `
      <div style="text-align:center; padding: 40px 20px; color: #94a3b8;">
        <div style="font-size: 32px; margin-bottom: 8px;">🔍</div>
        <div style="font-size: 15px; font-weight: 600; color: #f1f5f9;">No questions found</div>
        <p style="font-size: 12px; margin-top: 4px;">Try searching for another keyword or change the category filter.</p>
      </div>
    `;
    return;
  }

  let html = '';
  filtered.forEach((q) => {
    html += `
      <div class="interview-card" id="c-interview-card-${q.id}">
        <div class="interview-card__header">
          <div class="interview-card__qnum-title">
            <span class="interview-card__qnum">${q.id}.</span>
            <h3 class="interview-card__title">${escapeHtml(q.title)}</h3>
          </div>
          <span class="interview-card__category">${escapeHtml(q.category)}</span>
        </div>

        <p class="interview-card__statement">${escapeHtml(q.question)}</p>

        <div class="interview-card__answer-section">
          <div class="interview-card__answer-label">Answer:</div>
          <p class="interview-card__concept">${escapeHtml(q.concept)}</p>

          <div class="interview-code-box">
            <div class="interview-code-header">
              <span class="code-lang-tag">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14h2v2h-2v-2zm0-10h2v8h-2V6z"/>
                </svg>
                C Language
              </span>
              <button class="btn-copy-code" onclick="copyCInterviewCode(${q.id}, this)" title="Copy Code">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <rect x="9" y="9" width="13" height="13" rx="2" ry="2"/>
                  <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
                </svg>
                <span>Copy</span>
              </button>
            </div>
            <pre class="interview-code-content"><code>${escapeHtml(q.code)}</code></pre>
          </div>
        </div>
      </div>
    `;
  });

  container.innerHTML = html;
}

function setCInterviewCategory(cat, btn) {
  const pills = document.querySelectorAll('#c-interview-category-pills .cat-pill');
  pills.forEach(p => p.classList.remove('cat-pill--active'));
  if (btn) btn.classList.add('cat-pill--active');

  renderCInterviewList(cat, activeCInterviewSearch);
}

function filterCInterviewList(keyword) {
  renderCInterviewList(activeCInterviewCategory, keyword);
}

function copyCInterviewCode(qId, btn) {
  const qData = cInterviewQuestions.find(q => q.id === qId);
  if (!qData) return;

  navigator.clipboard.writeText(qData.code).then(() => {
    const span = btn.querySelector('span');
    if (span) span.innerText = 'Copied! ✓';
    btn.style.borderColor = '#10b981';
    btn.style.color = '#34d399';

    showToast(`Code for Q${qId} copied to clipboard!`);

    setTimeout(() => {
      if (span) span.innerText = 'Copy';
      btn.style.borderColor = '';
      btn.style.color = '';
    }, 2000);
  }).catch(() => {
    showToast('Failed to copy code to clipboard.');
  });
}
"""

with open("app.js", "a", encoding="utf-8") as f:
    f.write("\n// --- C INTERVIEW QUESTIONS ---\n")
    f.write(js_array)
    f.write(js_functions)

print("Added C interview stuff to app.js")

# Modify app.js navigateToMCQ function
with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

app_js = app_js.replace(
"""function navigateToMCQ() {
  if (selectedPractice === 'interview') {
    if (selectedLanguage === 'python') {
      navigateTo('screen-python-interview');
    } else {
      showToast(`${selectedLanguage.toUpperCase()} Interview Questions coming soon! Showing Python Interview Questions.`);
      navigateTo('screen-python-interview');
    }
  }""",
"""function navigateToMCQ() {
  if (selectedPractice === 'interview') {
    if (selectedLanguage === 'python') {
      navigateTo('screen-python-interview');
    } else if (selectedLanguage === 'c') {
      navigateTo('screen-c-interview');
    } else {
      showToast(`${selectedLanguage.toUpperCase()} Interview Questions coming soon! Showing Python Interview Questions.`);
      navigateTo('screen-python-interview');
    }
  }"""
)

with open("app.js", "w", encoding="utf-8") as f:
    f.write(app_js)


html_c_interview = """
    <!-- ==================== SCREEN 7: C INTERVIEW QUESTIONS ==================== -->
    <section class="screen" id="screen-c-interview">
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
          <button class="btn-back" onclick="goBack()" title="Back">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="19" y1="12" x2="5" y2="12"/>
              <polyline points="12 19 5 12 12 5"/>
            </svg>
          </button>
        </header>

        <!-- Hero Banner Matching Screenshot 1 but for C -->
        <div class="interview-hero">
          <div class="interview-hero__content">
            <div class="interview-hero__meta">
              <span class="interview-date-tag">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
                  <line x1="16" y1="2" x2="16" y2="6"/>
                  <line x1="8" y1="2" x2="8" y2="6"/>
                  <line x1="3" y1="10" x2="21" y2="10"/>
                </svg>
                26 December, 2024 (Last Updated)
              </span>
              <span class="interview-count-badge">25 Programs</span>
            </div>
            <h1 class="interview-hero__title">Top C Programming Interview Questions for Freshers</h1>
            <p class="interview-hero__sub">Practice top asked C interview coding questions and answers with complete solutions.</p>
          </div>
          <div class="interview-hero__badge">
            <div class="interview-logo-badge">
              <svg width="60" height="60" viewBox="0 0 64 64" fill="none">
                <!-- Outer glow circle -->
                <circle cx="32" cy="32" r="30" fill="rgba(16, 185, 129, 0.2)" stroke="#10b981" stroke-width="1.5"/>
                
                <!-- Back Bubble C -->
                <circle cx="28" cy="28" r="16" fill="#10b981"/>
                <!-- Tail for C Bubble -->
                <path d="M 28 44 Q 18 44 14 50 Q 16 40 28 44" fill="#10b981"/>
                <text x="28" y="34" font-family="'Plus Jakarta Sans', sans-serif" font-weight="900" font-size="20" fill="#020204" text-anchor="middle">C</text>
                
                <!-- Front Bubble </> -->
                <circle cx="42" cy="42" r="14" fill="#10b981"/>
                <!-- Tail for </> Bubble -->
                <path d="M 42 56 Q 34 56 30 60 Q 32 52 42 56" fill="#10b981"/>
                <text x="42" y="46" font-family="monospace" font-weight="900" font-size="14" fill="#020204" text-anchor="middle">&lt;/&gt;</text>
              </svg>
            </div>
          </div>
        </div>

        <!-- Filter & Search Bar -->
        <div class="interview-control-bar">
          <div class="interview-search-wrapper">
            <svg class="search-icon" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="11" cy="11" r="8"/>
              <line x1="21" y1="21" x2="16.65" y2="16.65"/>
            </svg>
            <input type="text" id="c-interview-search-input" placeholder="Search 25 interview questions..." oninput="filterCInterviewList(this.value)">
          </div>
          <div class="interview-category-pills" id="c-interview-category-pills">
            <button class="cat-pill cat-pill--active" onclick="setCInterviewCategory('All', this)">All (25)</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Basics', this)">Basics</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Strings', this)">Strings</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Functions', this)">Functions</button>
          </div>
        </div>

        <!-- 25 Interview Questions List -->
        <div class="interview-list" id="c-interview-list">
          <!-- Dynamically populated from cInterviewQuestions dataset -->
        </div>

        <!-- End of Practice Set Footer -->
        <div class="mcq-footer">
          <p class="mcq-footer__reach">You've reached the end of the C Interview Questions!</p>
          <p class="mcq-footer__cheer">Great job! <span class="text-orange">Keep practicing</span> to master your interviews.</p>
          <button class="cta-button cta-button--full" onclick="document.getElementById('screen-c-interview').scrollTo({top: 0, behavior: 'smooth'});">
            <span class="cta-button__text">Back to Top</span>
            <span class="cta-button__arrow">↑</span>
          </button>
        </div>
      </div>
    </section>
"""

with open("index.html", "r", encoding="utf-8") as f:
    html_content = f.read()

# Insert before closing main div wrapper
html_content = html_content.replace("  </div>\n\n  <script src=\"app.js?v=6\"></script>", html_c_interview + "\n  </div>\n\n  <script src=\"app.js?v=6\"></script>")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html_content)

print("Added C interview HTML to index.html")
