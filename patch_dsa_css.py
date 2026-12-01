css_content = """
/* ==========================================
   DSA TRACKER STYLES
   ========================================== */

.screen__content--dsa {
  padding: 40px;
  background-color: #0f172a;
  color: #f8fafc;
}

/* Stats Row */
.dsa-stats-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 20px;
  margin-top: 30px;
  margin-bottom: 30px;
}

.dsa-stat-card {
  background: #1e293b;
  border-radius: 12px;
  padding: 24px;
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.05);
  transition: transform 0.2s, box-shadow 0.2s;
}
.dsa-stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
}

.dsa-stat-card::before {
  content: '';
  position: absolute;
  top: 0; left: 0; right: 0; bottom: 0;
  opacity: 0.1;
  pointer-events: none;
}

.dsa-stat-card--blue::before { background: linear-gradient(135deg, #3b82f6 0%, transparent 100%); }
.dsa-stat-card--purple::before { background: linear-gradient(135deg, #8b5cf6 0%, transparent 100%); }
.dsa-stat-card--orange::before { background: linear-gradient(135deg, #f59e0b 0%, transparent 100%); }
.dsa-stat-card--green::before { background: linear-gradient(135deg, #10b981 0%, transparent 100%); }

.dsa-stat-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 16px;
}

.dsa-stat-icon {
  width: 32px;
  height: 32px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}
.dsa-stat-card--blue .dsa-stat-icon { background: rgba(59, 130, 246, 0.2); color: #3b82f6; }
.dsa-stat-card--purple .dsa-stat-icon { background: rgba(139, 92, 246, 0.2); color: #8b5cf6; }
.dsa-stat-card--orange .dsa-stat-icon { background: rgba(245, 158, 11, 0.2); color: #f59e0b; }
.dsa-stat-card--green .dsa-stat-icon { background: rgba(16, 185, 129, 0.2); color: #10b981; }

.dsa-stat-trend {
  color: #64748b;
}

.dsa-stat-title {
  font-size: 13px;
  font-weight: 500;
  color: #94a3b8;
  margin-bottom: 4px;
}

.dsa-stat-value {
  font-size: 28px;
  font-weight: 700;
  color: #f8fafc;
  margin-bottom: 4px;
}

.dsa-stat-subtitle {
  font-size: 11px;
  color: #64748b;
}

/* Topic Mastery Heatmap */
.dsa-heatmap-container {
  background: #1e293b;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 30px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.dsa-heatmap-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 24px;
}

.dsa-heatmap-title {
  display: flex;
  align-items: center;
  gap: 12px;
}

.dsa-heatmap-icon {
  width: 36px;
  height: 36px;
  border-radius: 10px;
  background: rgba(236, 72, 153, 0.15);
  color: #ec4899;
  display: flex;
  align-items: center;
  justify-content: center;
}

.dsa-heatmap-title h3 {
  font-size: 18px;
  font-weight: 600;
  margin: 0;
  color: #f1f5f9;
}

.dsa-heatmap-count {
  font-size: 13px;
  color: #94a3b8;
}

.dsa-heatmap-grid {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: 16px;
}

.dsa-topic-card {
  background: rgba(15, 23, 42, 0.6);
  border: 1px solid rgba(255, 255, 255, 0.04);
  border-radius: 8px;
  padding: 16px;
  transition: background 0.2s;
}
.dsa-topic-card:hover {
  background: rgba(15, 23, 42, 0.9);
}

.dsa-topic-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 6px;
}

.dsa-topic-name {
  font-size: 14px;
  font-weight: 600;
  color: #e2e8f0;
}

.dsa-topic-percent {
  font-size: 14px;
  font-weight: 600;
  color: #64748b;
}
.dsa-topic-percent.active {
  color: #f59e0b;
}

.dsa-topic-progress-text {
  font-size: 11px;
  color: #64748b;
  margin-bottom: 12px;
}

.dsa-progress-bar-bg {
  height: 6px;
  background: #334155;
  border-radius: 999px;
  overflow: hidden;
}

.dsa-progress-bar-fill {
  height: 100%;
  background: linear-gradient(90deg, #ec4899, #f59e0b);
  border-radius: 999px;
  transition: width 0.5s ease;
}

/* Filter Container */
.dsa-filter-container {
  background: #1e293b;
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 30px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}

.dsa-filter-header {
  margin-bottom: 20px;
}
.dsa-filter-title {
  display: flex;
  align-items: center;
  gap: 10px;
  color: #3b82f6;
}
.dsa-filter-title h3 {
  margin: 0;
  font-size: 16px;
  font-weight: 600;
  color: #f1f5f9;
}

.dsa-search-bar {
  position: relative;
  margin-bottom: 20px;
}
.dsa-search-bar svg {
  position: absolute;
  left: 16px;
  top: 50%;
  transform: translateY(-50%);
  color: #64748b;
}
.dsa-search-bar input {
  width: 100%;
  padding: 14px 16px 14px 44px;
  background: rgba(15, 23, 42, 0.8);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 8px;
  color: #f1f5f9;
  font-family: inherit;
  font-size: 14px;
  outline: none;
  transition: border-color 0.2s;
}
.dsa-search-bar input:focus {
  border-color: #3b82f6;
}

.dsa-dropdowns {
  display: flex;
  gap: 16px;
  margin-bottom: 24px;
}

.dsa-dropdown-group {
  flex: 1;
}

.dsa-dropdown-group label {
  display: block;
  font-size: 12px;
  font-weight: 500;
  color: #94a3b8;
  margin-bottom: 8px;
}

.dsa-dropdown-wrapper {
  position: relative;
}
.dsa-dropdown-wrapper select {
  width: 100%;
  appearance: none;
  background: rgba(15, 23, 42, 0.8);
  border: 1px solid rgba(255, 255, 255, 0.08);
  border-radius: 8px;
  padding: 12px 36px 12px 16px;
  color: #e2e8f0;
  font-size: 13px;
  outline: none;
  cursor: pointer;
}
.dsa-dropdown-wrapper svg {
  position: absolute;
  right: 14px;
  top: 50%;
  transform: translateY(-50%);
  color: #94a3b8;
  pointer-events: none;
}

.dsa-filter-footer {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding-top: 20px;
  border-top: 1px solid rgba(255, 255, 255, 0.05);
}

.dsa-results-count {
  font-size: 13px;
  color: #94a3b8;
}
.dsa-results-count strong {
  color: #f1f5f9;
}

.dsa-view-toggles {
  display: flex;
  gap: 4px;
  background: rgba(15, 23, 42, 0.6);
  padding: 4px;
  border-radius: 6px;
}
.dsa-view-toggle {
  background: transparent;
  border: none;
  color: #94a3b8;
  padding: 6px 12px;
  font-size: 12px;
  border-radius: 4px;
  cursor: pointer;
  transition: all 0.2s;
}
.dsa-view-toggle:hover {
  color: #f1f5f9;
}
.dsa-view-toggle--active {
  background: #3b82f6;
  color: #ffffff;
}

/* Problem Grid */
.dsa-problem-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
  padding-bottom: 60px;
}

.dsa-problem-card {
  background: #1e293b;
  border-radius: 12px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.05);
  display: flex;
  flex-direction: column;
  transition: transform 0.2s, box-shadow 0.2s;
}
.dsa-problem-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px -8px rgba(0, 0, 0, 0.5);
}

.dsa-problem-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}

.dsa-problem-diff {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 11px;
  font-weight: 600;
  padding: 4px 10px;
  border-radius: 100px;
}
.dsa-problem-diff .diff-indicator {
  width: 8px;
  height: 8px;
  border-radius: 50%;
  border: 1px solid currentColor;
}
.diff-easy { color: #10b981; background: rgba(16, 185, 129, 0.1); }
.diff-medium { color: #f59e0b; background: rgba(245, 158, 11, 0.1); }
.diff-hard { color: #ef4444; background: rgba(239, 68, 68, 0.1); }
.diff-easy .diff-indicator { background: #10b981; }
.diff-medium .diff-indicator { background: #f59e0b; }
.diff-hard .diff-indicator { background: #ef4444; }

.dsa-problem-title {
  font-size: 16px;
  font-weight: 600;
  color: #f1f5f9;
  margin: 0 0 12px 0;
  line-height: 1.4;
}

.dsa-problem-tags {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-bottom: 24px;
  flex-grow: 1;
}
.dsa-tag {
  font-size: 11px;
  color: #60a5fa;
  background: rgba(59, 130, 246, 0.1);
  padding: 4px 10px;
  border-radius: 4px;
  border: 1px solid rgba(59, 130, 246, 0.2);
}

.btn-start-solving {
  width: 100%;
  padding: 12px;
  background: #8b5cf6;
  color: white;
  border: none;
  border-radius: 8px;
  font-size: 14px;
  font-weight: 600;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  cursor: pointer;
  transition: background 0.2s;
}
.btn-start-solving:hover {
  background: #7c3aed;
}

/* Responsive Overrides */
@media (max-width: 1024px) {
  .dsa-stats-grid,
  .dsa-heatmap-grid {
    grid-template-columns: repeat(2, 1fr);
  }
}

@media (max-width: 768px) {
  .screen__content--dsa {
    padding: 20px;
  }
  .dsa-stats-grid,
  .dsa-heatmap-grid,
  .dsa-dropdowns {
    grid-template-columns: 1fr;
    flex-direction: column;
  }
  .dsa-dropdown-group {
    width: 100%;
  }
}
"""

with open("style.css", "a", encoding="utf-8") as f:
    f.write("\n" + css_content)

print("Appended DSA css to style.css")