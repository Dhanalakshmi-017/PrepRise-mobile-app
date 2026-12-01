html_content = """
    <!-- ==========================================
         SCREEN: DSA TRACKER
         ========================================== -->
    <section id="screen-dsa" class="screen screen__content screen__content--dsa">
      <div class="nav-header">
        <button class="btn-back" onclick="navigateTo('screen-home', true)">
          <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M15 18l-6-6 6-6"/>
          </svg>
          Home
        </button>
        <div class="header-content">
          <div class="header-icon header-icon--blue">
            <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M18 20V10"/>
              <path d="M12 20V4"/>
              <path d="M6 20v-6"/>
            </svg>
          </div>
          <div>
            <h2>DSA Progress Tracker</h2>
            <p>Master 40 curated problems • Track your journey</p>
          </div>
        </div>
      </div>

      <!-- Stats Row -->
      <div class="dsa-stats-grid">
        <div class="dsa-stat-card dsa-stat-card--blue">
          <div class="dsa-stat-header">
            <div class="dsa-stat-icon">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"/>
                <polyline points="22 4 12 14.01 9 11.01"/>
              </svg>
            </div>
            <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polyline points="22 7 13.5 15.5 8.5 10.5 2 17"/>
              <polyline points="16 7 22 7 22 13"/>
            </svg>
          </div>
          <div class="dsa-stat-title">Problems Solved</div>
          <div class="dsa-stat-value" id="dsa-solved-count">0</div>
          <div class="dsa-stat-subtitle"><span id="dsa-solved-percent">0</span>% of 40</div>
        </div>
        <div class="dsa-stat-card dsa-stat-card--purple">
          <div class="dsa-stat-header">
            <div class="dsa-stat-icon">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polygon points="12 2 15.09 8.26 22 9.27 17 14.14 18.18 21.02 12 17.77 5.82 21.02 7 14.14 2 9.27 8.91 8.26 12 2"/>
              </svg>
            </div>
            <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M6 9H4.5a2.5 2.5 0 0 1 0-5H6"/>
              <path d="M18 9h1.5a2.5 2.5 0 0 0 0-5H18"/>
              <path d="M4 22h16"/>
              <path d="M10 14.66V17c0 .55-.47.98-.97 1.21C7.85 18.75 7 20.24 7 22"/>
              <path d="M14 14.66V17c0 .55.47.98.97 1.21C16.15 18.75 17 20.24 17 22"/>
              <path d="M18 2H6v7a6 6 0 0 0 12 0V2Z"/>
            </svg>
          </div>
          <div class="dsa-stat-title">Mastered</div>
          <div class="dsa-stat-value">0</div>
          <div class="dsa-stat-subtitle">Expert level achieved</div>
        </div>
        <div class="dsa-stat-card dsa-stat-card--orange">
          <div class="dsa-stat-header">
            <div class="dsa-stat-icon">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M8.5 14.5A2.5 2.5 0 0 0 11 12c-2.28 0-3-1.5-3-3s3-5 3-5f-1 1-1 3a2.5 2.5 0 0 0 5-.5c0-.28-.05-.55-.14-.8.8.79 1.14 2 1.14 3.3 0 3-2 5-5 5Z"/>
                <path d="M20 12a8 8 0 1 1-16 0 8 8 0 0 1 16 0Z"/>
              </svg>
            </div>
            <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <rect x="3" y="4" width="18" height="18" rx="2" ry="2"/>
              <line x1="16" y1="2" x2="16" y2="6"/>
              <line x1="8" y1="2" x2="8" y2="6"/>
              <line x1="3" y1="10" x2="21" y2="10"/>
            </svg>
          </div>
          <div class="dsa-stat-title">Current Streak</div>
          <div class="dsa-stat-value">1</div>
          <div class="dsa-stat-subtitle">Best: 1 days 🔥</div>
        </div>
        <div class="dsa-stat-card dsa-stat-card--green">
          <div class="dsa-stat-header">
            <div class="dsa-stat-icon">
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="10"/>
                <circle cx="12" cy="12" r="6"/>
                <circle cx="12" cy="12" r="2"/>
              </svg>
            </div>
            <svg class="dsa-stat-trend" width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polyline points="22 12 18 12 15 21 9 3 6 12 2 12"/>
            </svg>
          </div>
          <div class="dsa-stat-title">Success Rate</div>
          <div class="dsa-stat-value">0%</div>
          <div class="dsa-stat-subtitle">Overall performance</div>
        </div>
      </div>

      <!-- Topic Mastery Heatmap -->
      <div class="dsa-heatmap-container">
        <div class="dsa-heatmap-header">
          <div class="dsa-heatmap-title">
            <div class="dsa-heatmap-icon">
              <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>
                <polyline points="3.27 6.96 12 12.01 20.73 6.96"/>
                <line x1="12" y1="22.08" x2="12" y2="12"/>
              </svg>
            </div>
            <h3>Topic Mastery Heatmap</h3>
          </div>
          <span class="dsa-heatmap-count">8 topics</span>
        </div>
        <div class="dsa-heatmap-grid" id="dsa-heatmap-grid">
          <!-- Populated by JS -->
        </div>
      </div>

      <!-- Search & Filter Section -->
      <div class="dsa-filter-container">
        <div class="dsa-filter-header">
          <div class="dsa-filter-title">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <polygon points="22 3 2 3 10 12.46 10 19 14 21 14 12.46 22 3"/>
            </svg>
            <h3>Search & Filter</h3>
          </div>
        </div>
        <div class="dsa-search-bar">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <circle cx="11" cy="11" r="8"/>
            <line x1="21" y1="21" x2="16.65" y2="16.65"/>
          </svg>
          <input type="text" id="dsa-search-input" placeholder="Search problems or topics..." onkeyup="filterDSAList()">
        </div>
        
        <div class="dsa-dropdowns">
          <div class="dsa-dropdown-group">
            <label>Topic</label>
            <div class="dsa-dropdown-wrapper">
              <select id="dsa-topic-filter" onchange="filterDSAList()">
                <option value="All">All Topics (8)</option>
                <option value="Array">Array</option>
                <option value="String">String</option>
                <option value="Stack">Stack</option>
                <option value="Queue">Queue</option>
                <option value="Linked List">Linked List</option>
                <option value="Tree">Tree</option>
                <option value="Graph">Graph</option>
                <option value="Binary Search">Binary Search</option>
              </select>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="6 9 12 15 18 9"/>
              </svg>
            </div>
          </div>
          
          <div class="dsa-dropdown-group">
            <label>Difficulty</label>
            <div class="dsa-dropdown-wrapper">
              <select id="dsa-difficulty-filter" onchange="filterDSAList()">
                <option value="All">All Levels</option>
                <option value="Easy">Easy</option>
                <option value="Medium">Medium</option>
                <option value="Hard">Hard</option>
              </select>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="6 9 12 15 18 9"/>
              </svg>
            </div>
          </div>

          <div class="dsa-dropdown-group">
            <label>Status</label>
            <div class="dsa-dropdown-wrapper">
              <select id="dsa-status-filter" onchange="filterDSAList()">
                <option value="All">All Status</option>
                <option value="Attempted">Attempted</option>
                <option value="Not Attempted">Not Attempted</option>
              </select>
              <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <polyline points="6 9 12 15 18 9"/>
              </svg>
            </div>
          </div>
        </div>

        <div class="dsa-filter-footer">
          <span class="dsa-results-count">Showing <strong id="dsa-showing-count">40</strong> of 40 problems</span>
          <div class="dsa-view-toggles">
            <button class="dsa-view-toggle dsa-view-toggle--active">Cards</button>
            <button class="dsa-view-toggle">Table</button>
            <button class="dsa-view-toggle">Compact</button>
          </div>
        </div>
      </div>

      <!-- Problem Grid -->
      <div class="dsa-problem-grid" id="dsa-problem-grid">
        <!-- Populated by JS -->
      </div>
    </section>
"""

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

content = content.replace("  </div>\n\n  <script", html_content + "\n  </div>\n\n  <script")
with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)
print("Patched index.html with DSA screen")
