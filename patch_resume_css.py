css_snippet = """
/* ==========================================================================
   RESUME SCORE SCREEN STYLES
   ========================================================================== */

#screen-resume {
  display: none; /* Managed by switchScreen in JS */
  flex-direction: column;
  align-items: center;
  min-height: 100vh;
  padding-bottom: 60px;
  overflow-y: auto;
}

#screen-resume.screen--active {
  display: flex;
}

.resume-container {
  max-width: 1000px;
  width: 100%;
  padding: 0 20px;
  margin-top: 60px;
  z-index: 10;
}

.resume-header {
  text-align: center;
  margin-bottom: 40px;
}

.resume-title {
  font-family: 'Playfair Display', serif;
  font-size: 3.5rem;
  font-weight: 700;
  margin-bottom: 8px;
  color: #a78bfa;
}

.resume-subtitle {
  font-family: 'Plus Jakarta Sans', sans-serif;
  font-size: 2rem;
  font-weight: 700;
  color: white;
  margin-bottom: 16px;
}

.resume-desc {
  font-size: 1.1rem;
  color: #a0aec0;
  line-height: 1.6;
  max-width: 700px;
  margin: 0 auto;
}

.resume-card {
  background: rgba(17, 24, 39, 0.8);
  border: 1px solid rgba(55, 65, 81, 0.8);
  border-radius: 16px;
  padding: 24px;
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  box-shadow: 0 20px 40px rgba(0,0,0,0.4);
}

.resume-card-header {
  display: flex;
  align-items: center;
  margin-bottom: 24px;
}

.resume-icon {
  background: #3b82f6;
  color: white;
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  margin-right: 12px;
}

.resume-card-title {
  font-size: 1.2rem;
  font-weight: 600;
  color: white;
  margin: 0;
}

.resume-card-subtitle {
  font-size: 0.85rem;
  color: #9ca3af;
  margin: 4px 0 0 0;
}

.resume-inputs {
  display: flex;
  gap: 20px;
  margin-bottom: 24px;
}

.resume-input-group {
  flex: 1;
  display: flex;
  flex-direction: column;
}

.resume-label {
  font-size: 0.9rem;
  color: white;
  margin-bottom: 8px;
  font-weight: 500;
}

.resume-label .required {
  color: #3b82f6;
}

.resume-label .optional {
  color: #6b7280;
  font-size: 0.8rem;
  font-weight: 400;
}

.resume-textarea {
  background: rgba(31, 41, 55, 0.5);
  border: 1px solid rgba(55, 65, 81, 1);
  border-radius: 8px;
  color: white;
  padding: 16px;
  font-family: 'Inter', sans-serif;
  font-size: 0.95rem;
  min-height: 200px;
  resize: vertical;
  transition: border-color 0.2s ease;
}

.resume-textarea:focus {
  outline: none;
  border-color: #3b82f6;
}

.resume-textarea::placeholder {
  color: #6b7280;
}

.resume-actions {
  display: flex;
  justify-content: flex-start;
}

.btn-check-ats {
  display: flex;
  align-items: center;
  gap: 8px;
  background: #3b82f6;
  color: white;
  border: none;
  padding: 12px 24px;
  border-radius: 8px;
  font-size: 1rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}

.btn-check-ats:hover:not(:disabled) {
  background: #2563eb;
  transform: translateY(-1px);
}

.btn-check-ats:disabled {
  background: rgba(55, 65, 81, 0.5);
  color: #6b7280;
  cursor: not-allowed;
  border: 1px solid rgba(75, 85, 99, 0.3);
}

/* --- Results Section --- */
.resume-results {
  margin-top: 32px;
  padding-top: 32px;
  border-top: 1px solid rgba(75, 85, 99, 0.4);
}

.resume-scores {
  display: flex;
  gap: 40px;
  margin-bottom: 32px;
  align-items: center;
  flex-wrap: wrap;
}

.score-circle-wrap {
  display: flex;
  flex-direction: column;
  align-items: center;
}

.score-circle {
  width: 90px;
  height: 90px;
  position: relative;
  display: flex;
  align-items: center;
  justify-content: center;
  border-radius: 50%;
  margin-bottom: 8px;
}

.score-value {
  position: absolute;
  font-size: 1.8rem;
  font-weight: 700;
  color: white;
}

.score-label {
  font-size: 0.9rem;
  font-weight: 600;
}

/* Circular SVG progress */
.circular-chart {
  display: block;
  margin: 0 auto;
  max-width: 100%;
  max-height: 250px;
}

.circle-bg {
  fill: none;
  stroke: rgba(55, 65, 81, 0.5);
  stroke-width: 3.8;
}

.circle-fg {
  fill: none;
  stroke-width: 2.8;
  stroke-linecap: round;
  animation: progress 1s ease-out forwards;
}

.circle-fg.ats { stroke: #ef4444; }
.circle-fg.jd { stroke: #f59e0b; }

@keyframes progress {
  0% { stroke-dasharray: 0 100; }
}

.checklist {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.check-item {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.95rem;
  color: #d1d5db;
}

.check-item svg {
  flex-shrink: 0;
}

.check-item.error svg { color: #ef4444; }
.check-item.success svg { color: #10b981; }

.error-text { color: #ef4444 !important; }
.warning-text { color: #f59e0b !important; }
.success-text { color: #10b981 !important; }

/* Keyword Pills */
.keyword-section {
  margin-bottom: 24px;
}

.keyword-title {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 1rem;
  margin: 0 0 16px 0;
  font-weight: 500;
}

.keyword-title.success { color: #10b981; }
.keyword-title.warning { color: #f59e0b; }
.keyword-title.error { color: #ef4444; }

.keyword-title .arrow-up {
  color: #9ca3af;
  font-size: 0.8rem;
  margin-left: auto;
}

.pill-container {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.pill {
  padding: 4px 12px;
  border-radius: 99px;
  font-size: 0.85rem;
  font-weight: 500;
  border: 1px solid;
}

.pill-success {
  color: #10b981;
  border-color: rgba(16, 185, 129, 0.3);
  background: rgba(16, 185, 129, 0.1);
}

.pill-warning {
  color: #f59e0b;
  border-color: rgba(245, 158, 11, 0.3);
  background: rgba(245, 158, 11, 0.1);
}

.pill-error {
  color: #ef4444;
  border-color: rgba(239, 68, 68, 0.3);
  background: rgba(239, 68, 68, 0.1);
}

/* Quick Fixes */
.quick-fixes {
  border: 1px solid rgba(245, 158, 11, 0.4);
  background: rgba(245, 158, 11, 0.05);
  border-radius: 12px;
  padding: 20px;
  margin-top: 32px;
}

.quick-fixes-title {
  display: flex;
  align-items: center;
  gap: 8px;
  color: #f59e0b;
  margin: 0 0 16px 0;
  font-size: 1rem;
}

.fixes-list {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.fixes-list li {
  display: flex;
  align-items: flex-start;
  gap: 8px;
  color: #d1d5db;
  font-size: 0.95rem;
}

.fixes-list .arrow-right {
  color: #f59e0b;
}

/* Full Analysis Banner */
.full-analysis-banner {
  margin-top: 32px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  background: rgba(31, 41, 55, 0.6);
  border: 1px solid rgba(55, 65, 81, 1);
  padding: 16px 24px;
  border-radius: 12px;
  color: #d1d5db;
  font-size: 0.95rem;
}

.btn-full-analysis {
  background: #3b82f6;
  color: white;
  border: none;
  padding: 10px 20px;
  border-radius: 8px;
  font-weight: 600;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  transition: all 0.2s;
}

.btn-full-analysis:hover {
  background: #2563eb;
}

/* Mobile Responsiveness */
@media (max-width: 768px) {
  .resume-inputs {
    flex-direction: column;
  }
  
  .resume-title {
    font-size: 2.5rem;
  }
  
  .resume-subtitle {
    font-size: 1.5rem;
  }
  
  .resume-scores {
    gap: 24px;
    justify-content: center;
  }
  
  .full-analysis-banner {
    flex-direction: column;
    text-align: center;
    gap: 16px;
  }
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write(css_snippet)

print("Appended CSS to style.css")
