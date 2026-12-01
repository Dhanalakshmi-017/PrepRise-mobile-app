js_snippet = """
/* ==========================================================================
   RESUME SCORE LOGIC
   ========================================================================== */

function checkResumeInput() {
  const resumeText = document.getElementById('resume-text-input').value;
  const btn = document.getElementById('btn-check-ats');
  
  if (resumeText.trim().length > 10) {
    btn.removeAttribute('disabled');
  } else {
    btn.setAttribute('disabled', 'true');
  }
}

function runATSCheck() {
  const btn = document.getElementById('btn-check-ats');
  const resultsDiv = document.getElementById('resume-results');
  
  // Disable button and show loading state
  btn.setAttribute('disabled', 'true');
  btn.innerHTML = 'Analyzing...';
  
  // Simulate API calculation delay
  setTimeout(() => {
    resultsDiv.style.display = 'block';
    
    // Slight delay to allow CSS transitions to trigger
    setTimeout(() => {
      resultsDiv.style.opacity = '1';
      
      // Restore button state
      btn.innerHTML = '<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="13 2 3 14 12 14 11 22 21 10 12 10 13 2"/></svg> Check ATS Keywords';
      btn.removeAttribute('disabled');
      
      // Smooth scroll to results
      resultsDiv.scrollIntoView({ behavior: 'smooth', block: 'start' });
    }, 50);
  }, 800);
}
"""

with open("app.js", "a", encoding="utf-8") as f:
    f.write(js_snippet)

print("Appended JS to app.js")
