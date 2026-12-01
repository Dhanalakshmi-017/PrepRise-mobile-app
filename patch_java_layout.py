import re

with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

# We need to replace the entire `renderJavaInterviewList` and `filterJavaInterviewList` 
# I will use regex to find the blocks and replace them.

old_render_block_start = "function renderJavaInterviewList() {"
old_filter_block_end = "};\n"

new_functions = """
function renderJavaInterviewList(category = activeJavaInterviewCategory, search = activeJavaInterviewSearch) {
  const container = document.getElementById('java-interview-list');
  if (!container) return;
  
  activeJavaInterviewCategory = category;
  activeJavaInterviewSearch = (search || '').toLowerCase().trim();
  
  const filtered = javaInterviewQuestions.filter(q => {
    const matchesCat = (activeJavaInterviewCategory === 'All' || q.category.toLowerCase() === activeJavaInterviewCategory.toLowerCase());
    const matchesSearch = !activeJavaInterviewSearch || 
           q.title.toLowerCase().includes(activeJavaInterviewSearch) || 
           q.question.toLowerCase().includes(activeJavaInterviewSearch) || 
           q.code.toLowerCase().includes(activeJavaInterviewSearch);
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
  filtered.forEach(q => {
    const cleanTitle = q.title.replace(/^\\d+\\.\\s*/, '');
    html += `
      <div class="interview-card" id="java-interview-card-${q.id}">
        <div class="interview-card__header">
          <div class="interview-card__qnum-title">
            <span class="interview-card__qnum">${q.id}.</span>
            <h3 class="interview-card__title">${escapeHtml(cleanTitle)}</h3>
          </div>
          <span class="interview-card__category">${escapeHtml(q.category)}</span>
        </div>

        <p class="interview-card__statement">${escapeHtml(q.question.replace(/^Question:\\s*/i, ''))}</p>

        <div class="interview-card__answer-section">
          <div class="interview-card__answer-label">ANSWER:</div>
          <p class="interview-card__concept">Below is the complete Java implementation for this problem.</p>

          <div class="interview-code-box">
            <div class="interview-code-header">
              <span class="code-lang-tag">
                <svg width="14" height="14" viewBox="0 0 24 24" fill="currentColor">
                  <path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-1 14h2v2h-2v-2zm0-10h2v8h-2V6z"/>
                </svg>
                Java
              </span>
              <button class="btn-copy-code" onclick="copyJavaInterviewCode(${q.id}, this)" title="Copy Code">
                <svg width="12" height="12" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <rect x="9" y="9" width="13" height="13" rx="2" ry="2"/>
                  <path d="M5 15H4a2 2 0 0 1-2-2V4a2 2 0 0 1 2-2h9a2 2 0 0 1 2 2v1"/>
                </svg>
                <span>Copy</span>
              </button>
            </div>
            <pre class="interview-code-content"><code>${escapeHtml(q.code)}</code></pre>
            ${q.output ? `
              <div class="interview-code-output">
                <span class="output-label">Output:</span> ${escapeHtml(q.output)}
              </div>
            ` : ''}
          </div>
        </div>
      </div>
    `;
  });
  container.innerHTML = html;
}

window.setJavaInterviewCategory = function(cat, btnElement) {
  const pills = document.querySelectorAll('#java-interview-category-pills .cat-pill');
  pills.forEach(p => p.classList.remove('cat-pill--active'));
  if (btnElement) btnElement.classList.add('cat-pill--active');
  
  // Clear search input if any
  const searchInput = document.getElementById('java-interview-search-input');
  if (searchInput) searchInput.value = '';
  
  renderJavaInterviewList(cat, '');
};

window.filterJavaInterviewList = function(query) {
  // Reset category to All visually if searching
  if (query.trim() !== '') {
    activeJavaInterviewCategory = 'All';
    const pills = document.querySelectorAll('#java-interview-category-pills .cat-pill');
    pills.forEach(p => p.classList.remove('cat-pill--active'));
    if (pills[0]) pills[0].classList.add('cat-pill--active');
  }
  renderJavaInterviewList(activeJavaInterviewCategory, query);
};

window.copyJavaInterviewCode = function(qId, btn) {
  const q = javaInterviewQuestions.find(x => x.id === qId);
  if (q) {
    navigator.clipboard.writeText(q.code).then(() => {
      const span = btn.querySelector('span');
      if (span) {
        const originalText = span.innerText;
        span.innerText = "Copied!";
        btn.style.color = "#10b981";
        setTimeout(() => {
          span.innerText = originalText;
          btn.style.color = "";
        }, 2000);
      }
    });
  }
};
"""

# Pattern to replace everything from renderJavaInterviewList to the end of window.filterJavaInterviewList
pattern = r"function renderJavaInterviewList\(\) \{.*?(?=// End of app\.js|$)" # This regex might be too dangerous if it misses the end, let's just split manually.

parts = app_js.split('function renderJavaInterviewList() {')
if len(parts) == 2:
    new_app_js = parts[0] + new_functions
    with open('app.js', 'w', encoding='utf-8') as f:
        f.write(new_app_js)
    print("Replaced java render successfully!")
else:
    print("Could not find the function to replace")

