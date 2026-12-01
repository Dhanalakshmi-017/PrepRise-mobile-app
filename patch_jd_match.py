import os

def update_index_html():
    with open('index.html', 'r', encoding='utf-8') as f:
        html = f.read()

    jd_results_html = """
                    <!-- JD Results Area (Hidden initially) -->
                    <div id="jd-matcher-results" style="display: none; opacity: 0; transition: opacity 0.4s ease; margin-top: 24px;">
                      
                      <!-- Header -->
                      <div style="display: flex; align-items: center; gap: 8px; margin-bottom: 24px;">
                        <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="#60a5fa" stroke-width="2">
                          <polyline points="22 7 13.5 15.5 8.5 10.5 2 17"></polyline>
                          <polyline points="16 7 22 7 22 13"></polyline>
                        </svg>
                        <h3 style="font-size: 20px; font-weight: 700; margin: 0;">Match Results</h3>
                      </div>

                      <!-- 67% Circular Score -->
                      <div style="text-align: center; margin-bottom: 32px;">
                        <div class="score-circle-wrap" style="display: inline-flex; flex-direction: column; align-items: center;">
                          <div class="score-circle jd-match" style="width: 120px; height: 120px; margin-bottom: 12px; position: relative;">
                            <svg viewBox="0 0 36 36" class="circular-chart" style="width: 100%; height: 100%;">
                              <path class="circle-bg" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="rgba(255,255,255,0.1)" stroke-width="2.5"></path>
                              <path class="circle-fg jd" stroke-dasharray="67, 100" d="M18 2.0845 a 15.9155 15.9155 0 0 1 0 31.831 a 15.9155 15.9155 0 0 1 0 -31.831" fill="none" stroke="#eab308" stroke-width="2.5" stroke-linecap="round"></path>
                            </svg>
                            <span class="score-value" style="font-size: 28px; color: #eab308; font-weight: 700; position: absolute; top: 50%; left: 50%; transform: translate(-50%, -50%);">67%</span>
                          </div>
                          <h2 style="font-size: 24px; font-weight: 700; color: #eab308; margin: 0 0 4px 0;">67% Match</h2>
                          <p style="color: #94a3b8; font-size: 14px; margin: 0;">Good Match</p>
                        </div>
                      </div>

                      <!-- 4 Grid Cards -->
                      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin-bottom: 24px;">
                        
                        <!-- Keyword Match -->
                        <div style="background: rgba(15, 23, 42, 0.4); border-radius: 12px; padding: 20px; border: 1px solid rgba(255,255,255,0.05);">
                          <h4 style="font-size: 16px; font-weight: 700; color: #38bdf8; margin: 0 0 16px 0;">Keyword Match: 43%</h4>
                          
                          <div style="margin-bottom: 12px;">
                            <div style="color: #10b981; font-size: 13px; font-weight: 600; margin-bottom: 8px;">✓ Matched (13)</div>
                            <p style="color: #cbd5e1; font-size: 13px; line-height: 1.5; margin: 0;">software, motivated, technology, strong, programming,, problem, develop, applications, using, python</p>
                          </div>
                          
                          <div>
                            <div style="color: #ef4444; font-size: 13px; font-weight: 600; margin-bottom: 8px;">✗ Missing (17)</div>
                            <p style="color: #cbd5e1; font-size: 13px; line-height: 1.5; margin: 0;">title:, developer, intern, description, looking, join, team., candidate, should, foundation</p>
                          </div>
                        </div>

                        <!-- Skills Match -->
                        <div style="background: rgba(15, 23, 42, 0.4); border-radius: 12px; padding: 20px; border: 1px solid rgba(255,255,255,0.05);">
                          <h4 style="font-size: 16px; font-weight: 700; color: #38bdf8; margin: 0 0 16px 0;">Skills Match: 100%</h4>
                          
                          <div style="margin-bottom: 12px;">
                            <div style="color: #10b981; font-size: 13px; font-weight: 600; margin-bottom: 8px;">✓ Matched (7)</div>
                            <p style="color: #cbd5e1; font-size: 13px; line-height: 1.5; margin: 0;">python, java, javascript, react, sql, machine learning, git</p>
                          </div>
                          
                          <div>
                            <div style="color: #ef4444; font-size: 13px; font-weight: 600; margin-bottom: 8px;">✗ Missing (0)</div>
                            <p style="color: #cbd5e1; font-size: 13px; line-height: 1.5; margin: 0;">None</p>
                          </div>
                        </div>

                        <!-- Experience Requirements -->
                        <div style="background: rgba(15, 23, 42, 0.4); border-radius: 12px; padding: 20px; border: 1px solid rgba(255,255,255,0.05);">
                          <h4 style="font-size: 16px; font-weight: 700; color: #38bdf8; margin: 0 0 16px 0;">Experience Requirements</h4>
                          <p style="color: #cbd5e1; font-size: 13px; margin: 0 0 4px 0;">Required: 0 years</p>
                          <p style="color: #cbd5e1; font-size: 13px; margin: 0 0 12px 0;">Found: 0 years</p>
                          <div style="color: #10b981; font-size: 13px; font-weight: 600;">✓ Meets Requirements</div>
                        </div>

                        <!-- Education Requirements -->
                        <div style="background: rgba(15, 23, 42, 0.4); border-radius: 12px; padding: 20px; border: 1px solid rgba(255,255,255,0.05);">
                          <h4 style="font-size: 16px; font-weight: 700; color: #38bdf8; margin: 0 0 16px 0;">Education Requirements</h4>
                          <p style="color: #cbd5e1; font-size: 13px; margin: 0 0 4px 0;">Required: bachelor, degree</p>
                          <p style="color: #cbd5e1; font-size: 13px; margin: 0 0 12px 0;">Found: b.tech</p>
                          <div style="color: #ef4444; font-size: 13px; font-weight: 600;">✗ Check Requirements</div>
                        </div>

                      </div>

                      <!-- Recommendations -->
                      <div style="margin-bottom: 24px;">
                        <h4 style="font-size: 16px; font-weight: 700; color: #38bdf8; margin: 0 0 16px 0; display: flex; align-items: center; gap: 8px;">
                          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <path d="M13 2L3 14h9l-1 8 10-12h-9l1-8z"></path>
                          </svg>
                          Recommendations
                        </h4>
                        
                        <div style="background: rgba(15, 23, 42, 0.4); border: 1px solid rgba(234, 179, 8, 0.3); border-radius: 8px; padding: 12px 16px; display: flex; align-items: flex-start; gap: 12px; margin-bottom: 12px;">
                          <div style="color: #eab308; margin-top: 2px;">
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                          </div>
                          <div style="color: #e2e8f0; font-size: 13px; font-weight: 500;">Add these keywords from the job description: title:, developer, intern, description, looking</div>
                        </div>

                        <div style="background: rgba(15, 23, 42, 0.4); border: 1px solid rgba(234, 179, 8, 0.3); border-radius: 8px; padding: 12px 16px; display: flex; align-items: flex-start; gap: 12px;">
                          <div style="color: #eab308; margin-top: 2px;">
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                          </div>
                          <div style="color: #e2e8f0; font-size: 13px; font-weight: 500;">Ensure your educational qualifications are clearly stated</div>
                        </div>
                      </div>

                      <!-- Critical Gaps -->
                      <div>
                        <h4 style="font-size: 16px; font-weight: 700; color: #ef4444; margin: 0 0 16px 0; display: flex; align-items: center; gap: 8px;">
                          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                            <circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/>
                          </svg>
                          Critical Gaps
                        </h4>
                        
                        <div style="background: rgba(15, 23, 42, 0.4); border: 1px solid rgba(239, 68, 68, 0.3); border-radius: 8px; padding: 12px 16px; display: flex; align-items: flex-start; gap: 12px;">
                          <div style="color: #ef4444; margin-top: 2px;">
                            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="10"/><line x1="12" y1="8" x2="12" y2="12"/><line x1="12" y1="16" x2="12.01" y2="16"/></svg>
                          </div>
                          <div style="color: #e2e8f0; font-size: 13px; font-weight: 600;">Education requirements not met</div>
                        </div>
                      </div>
                      
                      <div style="margin-top: 24px; display: flex; justify-content: center;">
                        <button class="btn-analyze-resume" onclick="resetJDAnalysis()" style="background: rgba(255,255,255,0.1); border: 1px solid rgba(255,255,255,0.2); color: white;">
                          <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/><path d="M3 3v5h5"/></svg>
                          Test Another JD
                        </button>
                      </div>

                    </div>
"""
    
    target_str = """                        Run JD Match
                      </button>
                    </div>"""
    
    if target_str in html and "id=\"jd-matcher-results\"" not in html:
        html = html.replace(target_str, target_str + "\n" + jd_results_html)
        with open('index.html', 'w', encoding='utf-8') as f:
            f.write(html)
        print("Updated index.html")
    else:
        print("Could not find target string in index.html, or already updated.")

def update_app_js():
    with open('app.js', 'r', encoding='utf-8') as f:
        js = f.read()

    new_runJDAnalysis = """function runJDAnalysis() {
  const btn = document.getElementById('btn-analyze-jd');
  const results = document.getElementById('jd-matcher-results');
  
  // loading state
  btn.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" class="spin"><path d="M21 12a9 9 0 1 1-6.219-8.56"/></svg> Analyzing...`;
  
  setTimeout(() => {
    // Hide inputs, show results
    document.querySelectorAll('#view-jd-matcher .resume-input-group').forEach(el => el.style.display = 'none');
    document.querySelector('#view-jd-matcher .resume-actions').style.display = 'none';
    
    results.style.display = 'block';
    setTimeout(() => {
      results.style.opacity = '1';
    }, 50);
    
    btn.innerHTML = `<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg> Run JD Match`;
  }, 1000);
}

function resetJDAnalysis() {
  const results = document.getElementById('jd-matcher-results');
  results.style.opacity = '0';
  setTimeout(() => {
    results.style.display = 'none';
    document.querySelectorAll('#view-jd-matcher .resume-input-group').forEach(el => el.style.display = 'block');
    document.querySelector('#view-jd-matcher .resume-actions').style.display = 'flex';
  }, 400);
}
"""
    
    # Replace the existing runJDAnalysis
    import re
    if 'function runJDAnalysis()' in js:
        js = re.sub(r'function runJDAnalysis\(\)\s*\{[\s\S]*?\}', new_runJDAnalysis, js)
        with open('app.js', 'w', encoding='utf-8') as f:
            f.write(js)
        print("Updated app.js")
    else:
        print("Could not find runJDAnalysis in app.js")

if __name__ == '__main__':
    update_index_html()
    update_app_js()
