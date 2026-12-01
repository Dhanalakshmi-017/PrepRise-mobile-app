import re

with open("index.html", "r", encoding="utf-8") as f:
    content = f.read()

# 1. Update Box 1 and Box 2 in screen-mock-interview to use selectMockTrackOption and have distinct IDs
old_mock_boxes = """        <!-- 2 Interview Boxes (Matching Screenshot Design) -->
        <div class="practice-options">
          <!-- Box 1: HR Interview (Click directly to open HR modules) -->
          <div class="practice-option practice-option--selected mock-track-option" data-track="hr" onclick="openHRTrack()">
            <div class="practice-option__icon practice-option__icon--orange">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                <circle cx="12" cy="7" r="4"/>
              </svg>
            </div>
            <div class="practice-option__content">
              <span class="practice-option__num practice-option__num--orange">01</span>
              <h3 class="practice-option__title">HR Interview</h3>
              <p class="practice-option__desc">Master behavioral questions, cultural fit, situational answers & communication confidence.</p>
            </div>
            <div class="practice-option__check">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                <circle cx="12" cy="12" r="11" fill="#f5a623"/>
                <polyline points="7 12 10.5 15.5 17 8.5" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </div>
          </div>

          <!-- Box 2: Technical Interview (Click directly to open Technical rounds) -->
          <div class="practice-option mock-track-option" data-track="technical" onclick="openTechnicalTrack()">
            <div class="practice-option__icon practice-option__icon--pink">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <polyline points="16 18 22 12 16 6"/>
                <polyline points="8 6 2 12 8 18"/>
              </svg>
            </div>
            <div class="practice-option__content">
              <span class="practice-option__num practice-option__num--pink">02</span>
              <h3 class="practice-option__title">Technical Interview</h3>
              <p class="practice-option__desc">Prepare with real company technical questions, coding problem-solving & live tech rounds.</p>
            </div>
            <div class="practice-option__check">
              <div class="radio-circle-lg"></div>
            </div>
          </div>
        </div>"""

new_mock_boxes = """        <!-- 2 Interview Boxes (Matching Screenshot Design) -->
        <div class="practice-options">
          <!-- Box 1: HR Interview -->
          <div class="practice-option practice-option--selected mock-track-option" id="mock-track-box-hr" data-track="hr" onclick="selectMockTrackOption('hr')">
            <div class="practice-option__icon practice-option__icon--orange">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <path d="M20 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2"/>
                <circle cx="12" cy="7" r="4"/>
              </svg>
            </div>
            <div class="practice-option__content">
              <span class="practice-option__num practice-option__num--orange">01</span>
              <h3 class="practice-option__title">HR Interview</h3>
              <p class="practice-option__desc">Master behavioral questions, cultural fit, situational answers & communication confidence.</p>
            </div>
            <div class="practice-option__check" id="mock-track-check-hr">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
                <circle cx="12" cy="12" r="11" fill="#f5a623"/>
                <polyline points="7 12 10.5 15.5 17 8.5" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
              </svg>
            </div>
          </div>

          <!-- Box 2: Technical Interview -->
          <div class="practice-option mock-track-option" id="mock-track-box-tech" data-track="technical" onclick="selectMockTrackOption('technical')">
            <div class="practice-option__icon practice-option__icon--pink">
              <svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8">
                <polyline points="16 18 22 12 16 6"/>
                <polyline points="8 6 2 12 8 18"/>
              </svg>
            </div>
            <div class="practice-option__content">
              <span class="practice-option__num practice-option__num--pink">02</span>
              <h3 class="practice-option__title">Technical Interview</h3>
              <p class="practice-option__desc">Prepare with real company technical questions, coding problem-solving & live tech rounds.</p>
            </div>
            <div class="practice-option__check" id="mock-track-check-tech">
              <div class="radio-circle-lg"></div>
            </div>
          </div>
        </div>"""

if old_mock_boxes in content:
    content = content.replace(old_mock_boxes, new_mock_boxes)
    print("Updated mock interview boxes in index.html")
else:
    print("Warning: old_mock_boxes not matched exactly, checking regex...")

# 2. Prepare the 5 Technical Interview Screens HTML
tech_screens_html = '''
    <!-- ========================================================================== -->
    <!-- SCREEN 1: TECHNICAL INTERVIEW TOPIC SELECTION (Choose Your Technical Track) -->
    <!-- ========================================================================== -->
    <section class="screen" id="screen-tech-track">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
        <div class="sparkle sparkle--5">✦</div>
      </div>

      <div class="screen__content screen__content--config">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Toggle Theme" aria-label="Toggle light or dark theme">
              <span class="theme-icon theme-icon--sun">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"></circle></svg>
              </span>
              <span class="theme-icon theme-icon--moon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg>
              </span>
            </button>
            <button class="btn-back" onclick="navigateTo('screen-mock-interview', true)" title="Back to Track Selection">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"/>
                <polyline points="12 19 5 12 12 5"/>
              </svg>
            </button>
          </div>
        </header>

        <!-- Hero Section -->
        <div class="practice-hero" style="padding-bottom: 4px;">
          <div class="tech-track-badge-pill">Technical Interview Track</div>
          <h1 class="practice-hero__title" style="font-size: 26px;">
            Choose Your <span class="gradient-text">Technical Track</span>
          </h1>
          <p class="practice-hero__sub">Select the topics you want to practice for your technical interview.</p>
          <div class="hero__divider" style="margin-top: 8px; margin-bottom: 14px;">
            <span class="divider-line"></span>
            <span class="divider-star">✦</span>
            <span class="divider-line"></span>
          </div>
        </div>

        <!-- Selection Meta Bar -->
        <div class="tech-selection-bar">
          <div class="tech-selection-meta">
            <span class="tech-counter-badge" id="tech-topic-counter-badge">0 Topics Selected</span>
            <span class="tech-counter-hint">Select one or multiple topics</span>
          </div>
          <div class="tech-selection-actions">
            <button type="button" class="tech-quick-select-link" onclick="selectAllTopics(false)">Clear</button>
          </div>
        </div>

        <!-- Full Technical Interview Special Banner -->
        <div class="tech-full-banner-card" id="tech-full-banner-card" onclick="toggleFullTechnicalTrack()">
          <div class="tech-full-banner-glow"></div>
          <div class="tech-full-banner-left">
            <div class="tech-full-badge">⭐ RECOMMENDED FOR FULL PLACEMENT ROUNDS</div>
            <h3 class="tech-full-title">Full Technical Interview</h3>
            <p class="tech-full-desc">Comprehensive round automatically covering multiple technical areas across Programming, DSA, OOP, DBMS, OS, Networks, CS Basics, Coding, and Resume.</p>
          </div>
          <div class="tech-full-banner-check">
            <div class="tech-checkbox-orb" id="tech-full-checkbox-orb">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" class="tech-check-svg">
                <circle cx="12" cy="12" r="11" fill="url(#grad-accent)"/>
                <polyline points="7 12 10.5 15.5 17 8.5" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
                <defs>
                  <linearGradient id="grad-accent" x1="0%" y1="0%" x2="100%" y2="100%">
                    <stop offset="0%" stop-color="#f5a623"/>
                    <stop offset="100%" stop-color="#ff4081"/>
                  </linearGradient>
                </defs>
              </svg>
            </div>
          </div>
        </div>

        <!-- 9 Technical Topic Cards Grid -->
        <div class="tech-topic-grid">
          <!-- 01. Programming -->
          <div class="tech-topic-card" data-topic="programming" onclick="toggleTechTopic('programming')">
            <div class="tech-topic-card__icon tech-topic-card__icon--blue">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="16 18 22 12 16 6"/>
                <polyline points="8 6 2 12 8 18"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">01</div>
              <h3 class="tech-topic-card__title">Programming</h3>
              <p class="tech-topic-card__desc">Programming concepts, logic, syntax, problem solving and fundamentals.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-programming">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 02. Data Structures & Algorithms -->
          <div class="tech-topic-card" data-topic="dsa" onclick="toggleTechTopic('dsa')">
            <div class="tech-topic-card__icon tech-topic-card__icon--purple">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="18" cy="5" r="3"/>
                <circle cx="6" cy="12" r="3"/>
                <circle cx="18" cy="19" r="3"/>
                <line x1="8.59" y1="13.51" x2="15.42" y2="17.49"/>
                <line x1="15.41" y1="6.51" x2="8.59" y2="10.49"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">02</div>
              <h3 class="tech-topic-card__title">Data Structures & Algorithms</h3>
              <p class="tech-topic-card__desc">Arrays, strings, linked lists, stacks, queues, trees, graphs, sorting, searching and complexity.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-dsa">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 03. Object-Oriented Programming -->
          <div class="tech-topic-card" data-topic="oop" onclick="toggleTechTopic('oop')">
            <div class="tech-topic-card__icon tech-topic-card__icon--orange">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M21 16V8a2 2 0 0 0-1-1.73l-7-4a2 2 0 0 0-2 0l-7 4A2 2 0 0 0 3 8v8a2 2 0 0 0 1 1.73l7 4a2 2 0 0 0 2 0l7-4A2 2 0 0 0 21 16z"/>
                <polyline points="3.27 6.96 12 12.01 20.73 6.96"/>
                <line x1="12" y1="22.08" x2="12" y2="12"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">03</div>
              <h3 class="tech-topic-card__title">Object-Oriented Programming</h3>
              <p class="tech-topic-card__desc">Classes, objects, inheritance, polymorphism, abstraction, encapsulation and OOP design.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-oop">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 04. DBMS & SQL -->
          <div class="tech-topic-card" data-topic="dbms" onclick="toggleTechTopic('dbms')">
            <div class="tech-topic-card__icon tech-topic-card__icon--green">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <ellipse cx="12" cy="5" rx="9" ry="3"/>
                <path d="M21 12c0 1.66-4 3-9 3s-9-1.34-9-3"/>
                <path d="M3 5v14c0 1.66 4 3 9 3s9-1.34 9-3V5"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">04</div>
              <h3 class="tech-topic-card__title">DBMS & SQL</h3>
              <p class="tech-topic-card__desc">Database concepts, SQL queries, normalization, joins, keys, transactions and indexing.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-dbms">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 05. Operating Systems -->
          <div class="tech-topic-card" data-topic="os" onclick="toggleTechTopic('os')">
            <div class="tech-topic-card__icon tech-topic-card__icon--teal">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="4" y="4" width="16" height="16" rx="2" ry="2"/>
                <rect x="9" y="9" width="6" height="6"/>
                <line x1="9" y1="1" x2="9" y2="4"/>
                <line x1="15" y1="1" x2="15" y2="4"/>
                <line x1="9" y1="20" x2="9" y2="23"/>
                <line x1="15" y1="20" x2="15" y2="23"/>
                <line x1="20" y1="9" x2="23" y2="9"/>
                <line x1="20" y1="14" x2="23" y2="14"/>
                <line x1="1" y1="9" x2="4" y2="9"/>
                <line x1="1" y1="14" x2="4" y2="14"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">05</div>
              <h3 class="tech-topic-card__title">Operating Systems</h3>
              <p class="tech-topic-card__desc">Processes, threads, scheduling, memory management, deadlocks, synchronization and file systems.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-os">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 06. Computer Networks -->
          <div class="tech-topic-card" data-topic="networks" onclick="toggleTechTopic('networks')">
            <div class="tech-topic-card__icon tech-topic-card__icon--indigo">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <circle cx="12" cy="12" r="10"/>
                <line x1="2" y1="12" x2="22" y2="12"/>
                <path d="M12 2a15.3 15.3 0 0 1 4 10 15.3 15.3 0 0 1-4 10 15.3 15.3 0 0 1-4-10 15.3 15.3 0 0 1 4-10z"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">06</div>
              <h3 class="tech-topic-card__title">Computer Networks</h3>
              <p class="tech-topic-card__desc">OSI, TCP/IP, HTTP, DNS, IP, routing, protocols and networking fundamentals.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-networks">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 07. Computer Science Basics -->
          <div class="tech-topic-card" data-topic="cs_basics" onclick="toggleTechTopic('cs_basics')">
            <div class="tech-topic-card__icon tech-topic-card__icon--rose">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <polyline points="4 17 10 11 4 5"/>
                <line x1="12" y1="19" x2="20" y2="19"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">07</div>
              <h3 class="tech-topic-card__title">Computer Science Basics</h3>
              <p class="tech-topic-card__desc">Core CS concepts, algorithms, complexity, software engineering and fundamental concepts.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-cs_basics">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 08. Coding / Problem Solving -->
          <div class="tech-topic-card" data-topic="coding" onclick="toggleTechTopic('coding')">
            <div class="tech-topic-card__icon tech-topic-card__icon--amber">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <rect x="2" y="3" width="20" height="14" rx="2" ry="2"/>
                <line x1="8" y1="21" x2="16" y2="21"/>
                <line x1="12" y1="17" x2="12" y2="21"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">08</div>
              <h3 class="tech-topic-card__title">Coding / Problem Solving</h3>
              <p class="tech-topic-card__desc">Real coding problems, logic building, debugging and algorithmic problem solving.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-coding">
              <div class="radio-circle-lg"></div>
            </div>
          </div>

          <!-- 09. Project / Resume Based -->
          <div class="tech-topic-card" data-topic="resume_project" onclick="toggleTechTopic('resume_project')">
            <div class="tech-topic-card__icon tech-topic-card__icon--pink">
              <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                <polyline points="14 2 14 8 20 8"/>
                <line x1="16" y1="13" x2="8" y2="13"/>
                <line x1="16" y1="17" x2="8" y2="17"/>
                <polyline points="10 9 9 9 8 9"/>
              </svg>
            </div>
            <div class="tech-topic-card__content">
              <div class="tech-topic-card__num">09</div>
              <h3 class="tech-topic-card__title">Project / Resume Based</h3>
              <p class="tech-topic-card__desc">Technical questions generated directly from the user's resume, projects, skills and technologies.</p>
            </div>
            <div class="tech-topic-card__check" id="tech-check-resume_project">
              <div class="radio-circle-lg"></div>
            </div>
          </div>
        </div>

        <!-- Bottom Continue Action -->
        <div class="tech-action-container">
          <button class="cta-button cta-button--full" id="btn-tech-track-continue" onclick="proceedToTechConfig()">
            <span class="cta-button__text">Continue to Settings</span>
            <span class="cta-button__arrow">→</span>
          </button>
        </div>
      </div>
    </section>

    <!-- ========================================================================== -->
    <!-- SCREEN 2: DIFFICULTY & INTERVIEW CONFIGURATION (Choose Difficulty & Mode)   -->
    <!-- ========================================================================== -->
    <section class="screen" id="screen-tech-config">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
        <div class="sparkle sparkle--5">✦</div>
      </div>

      <div class="screen__content screen__content--config">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Toggle Theme" aria-label="Toggle theme">
              <span class="theme-icon theme-icon--sun"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"></circle></svg></span>
              <span class="theme-icon theme-icon--moon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg></span>
            </button>
            <button class="btn-back" onclick="navigateTo('screen-tech-track', true)" title="Back to Topics">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/>
              </svg>
            </button>
          </div>
        </header>

        <!-- Hero Section -->
        <div class="practice-hero" style="padding-bottom: 2px;">
          <h1 class="practice-hero__title" style="font-size: 26px;">
            Configure Your <span class="gradient-text">Technical Interview</span>
          </h1>
          <p class="practice-hero__sub">Customize difficulty, question count & interview format</p>
          <div class="hero__divider" style="margin-top: 8px; margin-bottom: 12px;">
            <span class="divider-line"></span>
            <span class="divider-star">✦</span>
            <span class="divider-line"></span>
          </div>
        </div>

        <!-- Selected Topics Preview Card -->
        <div class="tech-selected-chips-box">
          <div class="tech-chips-header">
            <span class="tech-chips-label">✦ SELECTED TOPICS FOR THIS SESSION</span>
            <button type="button" class="tech-chips-edit-btn" onclick="navigateTo('screen-tech-track', true)">Edit</button>
          </div>
          <div class="tech-chips-list" id="tech-config-chips-list">
            <!-- Dynamically populated -->
          </div>
        </div>

        <!-- Configuration Card Box -->
        <div class="config-card-box">
          <!-- 1. Difficulty Selection -->
          <div class="config-group">
            <label class="config-group__label">Choose Difficulty</label>
            <div class="tech-diff-cards-grid">
              <!-- Easy -->
              <div class="tech-diff-card" id="tech-diff-card-easy" data-diff="easy" onclick="setTechDifficulty('easy')">
                <div class="tech-diff-card__header">
                  <span class="tech-diff-name">Easy</span>
                  <span class="tech-diff-badge tech-diff-badge--easy">Beginner</span>
                </div>
                <ul class="tech-diff-points">
                  <li>Basic definitions & syntax</li>
                  <li>Fundamental concepts & examples</li>
                  <li>Beginner-friendly questions</li>
                </ul>
              </div>

              <!-- Medium (Default) -->
              <div class="tech-diff-card tech-diff-card--active" id="tech-diff-card-medium" data-diff="medium" onclick="setTechDifficulty('medium')">
                <div class="tech-diff-card__header">
                  <span class="tech-diff-name">Medium</span>
                  <span class="tech-diff-badge tech-diff-badge--medium">Standard</span>
                </div>
                <ul class="tech-diff-points">
                  <li>Conceptual understanding</li>
                  <li>Practical implementation situations</li>
                  <li>Interview-level problem solving</li>
                </ul>
              </div>

              <!-- Hard -->
              <div class="tech-diff-card" id="tech-diff-card-hard" data-diff="hard" onclick="setTechDifficulty('hard')">
                <div class="tech-diff-card__header">
                  <span class="tech-diff-name">Hard</span>
                  <span class="tech-diff-badge tech-diff-badge--hard">Advanced</span>
                </div>
                <ul class="tech-diff-points">
                  <li>Advanced architecture & internals</li>
                  <li>Complex problem solving & optimization</li>
                  <li>Real interview-level scenarios</li>
                </ul>
              </div>

              <!-- Adaptive -->
              <div class="tech-diff-card" id="tech-diff-card-adaptive" data-diff="adaptive" onclick="setTechDifficulty('adaptive')">
                <div class="tech-diff-card__header">
                  <span class="tech-diff-name">Adaptive</span>
                  <span class="tech-diff-badge tech-diff-badge--adaptive">AI Dynamic ⚡</span>
                </div>
                <ul class="tech-diff-points">
                  <li>AI auto-adjusts based on your answers</li>
                  <li>Performs well → increases difficulty</li>
                  <li>Struggles → gentler foundational questions</li>
                </ul>
              </div>
            </div>
          </div>

          <!-- 2. Number of Questions & Estimated Duration -->
          <div class="config-group">
            <div class="config-group-row">
              <label class="config-group__label" style="margin-bottom:0;">Number of Questions</label>
              <span class="tech-est-badge" id="tech-est-duration-badge">⏱ ~10-20 min</span>
            </div>
            <div class="config-pill-grid config-pill-grid--4" id="tech-qcount-pill-group">
              <button type="button" class="config-pill-btn" data-qcount="5" onclick="setTechQuestionCount(5, this)">
                <span class="pill-title">Quick</span>
                <span class="pill-sub">5 Qs (~5-10m)</span>
              </button>
              <button type="button" class="config-pill-btn config-pill-btn--active" data-qcount="10" onclick="setTechQuestionCount(10, this)">
                <span class="pill-title">Standard</span>
                <span class="pill-sub">10 Qs (~10-20m)</span>
              </button>
              <button type="button" class="config-pill-btn" data-qcount="15" onclick="setTechQuestionCount(15, this)">
                <span class="pill-title">Deep</span>
                <span class="pill-sub">15 Qs (~20-30m)</span>
              </button>
              <button type="button" class="config-pill-btn" data-qcount="custom" id="tech-btn-custom-q" onclick="toggleTechCustomQInput(this)">
                <span class="pill-title">Custom</span>
                <span class="pill-sub" id="tech-custom-q-label">Select</span>
              </button>
            </div>
            <!-- Custom Questions Stepper (Hidden by default) -->
            <div class="tech-custom-stepper" id="tech-custom-stepper" style="display:none; margin-top: 10px;">
              <button type="button" class="tech-stepper-btn" onclick="adjustCustomQ(-1)">−</button>
              <span class="tech-stepper-val" id="tech-stepper-val">8 Questions</span>
              <button type="button" class="tech-stepper-btn" onclick="adjustCustomQ(1)">+</button>
              <span class="tech-stepper-duration" id="tech-stepper-duration">~8-16 min</span>
            </div>
          </div>

          <!-- 3. Interview Mode (TEXT, VOICE, VIDEO) -->
          <div class="config-group">
            <label class="config-group__label">Interview Mode</label>
            <div class="config-mode-grid" id="tech-mode-card-group">
              <!-- Text Mode -->
              <div class="config-mode-card" data-mode="text" onclick="setTechAnswerMode('text', this)">
                <div class="config-mode-card__icon">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/>
                    <polyline points="14 2 14 8 20 8"/>
                    <line x1="16" y1="13" x2="8" y2="13"/>
                    <line x1="16" y1="17" x2="8" y2="17"/>
                  </svg>
                </div>
                <span class="config-mode-card__name">Text</span>
                <span class="config-mode-card__desc">Type your answers</span>
              </div>

              <!-- Voice Mode (Default) -->
              <div class="config-mode-card config-mode-card--active" data-mode="voice" onclick="setTechAnswerMode('voice', this)">
                <div class="config-mode-card__icon">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/>
                    <path d="M19 10v2a7 7 0 0 1-14 0v-2"/>
                    <line x1="12" y1="19" x2="12" y2="23"/>
                    <line x1="8" y1="23" x2="16" y2="23"/>
                  </svg>
                </div>
                <span class="config-mode-card__name">Voice</span>
                <span class="config-mode-card__desc">Speech-to-text audio</span>
              </div>

              <!-- Video Mode -->
              <div class="config-mode-card" data-mode="video" onclick="setTechAnswerMode('video', this)">
                <div class="config-mode-card__icon">
                  <svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                    <polygon points="23 7 16 12 23 17 23 7"/>
                    <rect x="1" y="5" width="15" height="14" rx="2" ry="2"/>
                  </svg>
                </div>
                <span class="config-mode-card__name">Video</span>
                <span class="config-mode-card__desc">Camera & audio stream</span>
              </div>
            </div>
          </div>

          <!-- 4. Resume Integration Card -->
          <div class="tech-resume-context-card" id="tech-resume-context-box">
            <div class="tech-resume-header">
              <div class="tech-resume-title-wrap">
                <span class="tech-resume-icon">📄</span>
                <div>
                  <h4 class="tech-resume-title" id="tech-resume-status-title">Resume Integration</h4>
                  <p class="tech-resume-subtitle" id="tech-resume-status-desc">Use candidate resume context for project & tech stack questions</p>
                </div>
              </div>
              <div class="tech-resume-status-pill" id="tech-resume-status-pill">Checking...</div>
            </div>
            <div class="tech-resume-content" id="tech-resume-details-content">
              <!-- Injected dynamically -->
            </div>
          </div>

          <!-- 5. Optional Timer per Question & Realistic Mode -->
          <div class="config-group">
            <label class="config-group__label">Timer per Question (Optional)</label>
            <div class="config-pill-grid config-pill-grid--4" id="tech-timer-pill-group">
              <button type="button" class="config-pill-btn config-pill-btn--active" data-timer="0" onclick="setTechTimer(0, this)">No Timer</button>
              <button type="button" class="config-pill-btn" data-timer="60" onclick="setTechTimer(60, this)">60s</button>
              <button type="button" class="config-pill-btn" data-timer="90" onclick="setTechTimer(90, this)">90s</button>
              <button type="button" class="config-pill-btn" data-timer="120" onclick="setTechTimer(120, this)">120s</button>
            </div>
          </div>

          <div class="config-adaptive-group">
            <div class="config-adaptive-header">
              <div>
                <label class="config-group__label" style="margin-bottom: 2px;">Realistic Interview Mode</label>
                <p class="config-adaptive-desc">Hide intermediate scores until the final comprehensive report</p>
              </div>
              <label class="switch-toggle" title="Toggle Realistic Mode">
                <input type="checkbox" id="tech-realistic-mode-toggle" onchange="toggleTechRealisticMode(this.checked)">
                <span class="switch-slider"></span>
              </label>
            </div>
          </div>

          <!-- Continue CTA Button -->
          <button class="cta-button cta-button--full" onclick="proceedToTechReady()">
            <span class="cta-button__text">Review & Start</span>
            <span class="cta-button__arrow">→</span>
          </button>
        </div>
      </div>
    </section>

    <!-- ========================================================================== -->
    <!-- SCREEN 3: INTERVIEW READY SCREEN (Your Technical Interview is Ready)        -->
    <!-- ========================================================================== -->
    <section class="screen" id="screen-tech-ready">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
        <div class="sparkle sparkle--5">✦</div>
      </div>

      <div class="screen__content screen__content--config">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Toggle Theme" aria-label="Toggle theme">
              <span class="theme-icon theme-icon--sun"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"></circle></svg></span>
              <span class="theme-icon theme-icon--moon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg></span>
            </button>
            <button class="btn-back" onclick="navigateTo('screen-tech-config', true)" title="Back to Settings">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/>
              </svg>
            </button>
          </div>
        </header>

        <!-- Hero Section -->
        <div class="practice-hero" style="padding-bottom: 6px;">
          <div class="tech-track-badge-pill">Session Ready</div>
          <h1 class="practice-hero__title" style="font-size: 26px;">
            Your Technical Interview is <span class="gradient-text">Ready</span>
          </h1>
          <p class="practice-hero__sub">Review your setup before beginning your live session with the AI interviewer.</p>
          <div class="hero__divider" style="margin-top: 8px; margin-bottom: 14px;">
            <span class="divider-line"></span>
            <span class="divider-star">✦</span>
            <span class="divider-line"></span>
          </div>
        </div>

        <!-- Ready Specs Card -->
        <div class="tech-ready-card">
          <div class="tech-ready-grid">
            <div class="tech-ready-item">
              <span class="tech-ready-label">Track</span>
              <span class="tech-ready-value" id="ready-val-track">Data Structures & Algorithms</span>
            </div>
            <div class="tech-ready-item">
              <span class="tech-ready-label">Difficulty</span>
              <span class="tech-ready-value" id="ready-val-diff">Medium</span>
            </div>
            <div class="tech-ready-item">
              <span class="tech-ready-label">Questions</span>
              <span class="tech-ready-value" id="ready-val-qcount">10 Questions (~10-20 min)</span>
            </div>
            <div class="tech-ready-item">
              <span class="tech-ready-label">Mode</span>
              <span class="tech-ready-value" id="ready-val-mode">Voice Mode 🎙</span>
            </div>
            <div class="tech-ready-item">
              <span class="tech-ready-label">Resume</span>
              <span class="tech-ready-value" id="ready-val-resume">Uploaded ✓</span>
            </div>
            <div class="tech-ready-item">
              <span class="tech-ready-label">AI Engine</span>
              <span class="tech-ready-value" style="color:#10b981;">Multi-Rubric Adaptive ✦</span>
            </div>
          </div>

          <!-- Interview Advice & Rules -->
          <div class="tech-ready-rules">
            <div class="tech-rule-item">
              <span class="tech-rule-icon">💡</span>
              <p class="tech-rule-text"><b>Adaptive AI Evaluation:</b> Questions dynamically adapt depending on your technical depth, accuracy, and previous answers.</p>
            </div>
            <div class="tech-rule-item">
              <span class="tech-rule-icon">🎙</span>
              <p class="tech-rule-text"><b>Speak or Type clearly:</b> Unpack core definitions, underlying principles, time complexity, and practical trade-offs.</p>
            </div>
            <div class="tech-rule-item">
              <span class="tech-rule-icon">💻</span>
              <p class="tech-rule-text"><b>Coding questions:</b> Write, run against test cases, and submit code in Python, JavaScript, Java, C, or C++.</p>
            </div>
          </div>

          <!-- Actions -->
          <div class="tech-ready-actions">
            <button class="cta-button cta-button--full" onclick="startLiveTechnicalInterview()">
              <span class="cta-button__text">Start Interview →</span>
            </button>
            <button type="button" class="tech-btn-secondary" onclick="navigateTo('screen-tech-config', true)">
              ← Back & Edit Setup
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- ========================================================================== -->
    <!-- SCREEN 4: LIVE TECHNICAL INTERVIEW SCREEN (The Real Interview Session)     -->
    <!-- ========================================================================== -->
    <section class="screen" id="screen-tech-session">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
        <div class="sparkle sparkle--5">✦</div>
      </div>

      <div class="screen__content screen__content--interview">
        <!-- Header -->
        <header class="header header--inner">
          <button class="btn-back" onclick="confirmExitTechInterview()" title="Exit Technical Interview">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/>
            </svg>
          </button>
          <div class="session-header-title">
            <span class="logo__name">Technical Interview</span>
            <span class="session-tag" id="tech-session-diff-badge">MEDIUM</span>
            <span class="session-tag session-tag--mode" id="tech-session-mode-badge">VOICE</span>
          </div>
          <button class="theme-toggle-btn" onclick="toggleTheme()" title="Toggle Theme" aria-label="Toggle theme">
            <span class="theme-icon theme-icon--sun"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"></circle></svg></span>
            <span class="theme-icon theme-icon--moon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg></span>
          </button>
        </header>

        <!-- Progress Tracker Bar -->
        <div class="hr-progress-container">
          <div class="hr-progress-meta">
            <span class="hr-q-counter" id="tech-live-q-counter">Question 1 of 10</span>
            <div class="tech-progress-right">
              <span class="tech-live-timer-badge" id="tech-session-timer" style="display:none;">01:30</span>
              <span class="hr-progress-pct" id="tech-live-pct">10%</span>
            </div>
          </div>
          <div class="hr-progress-track">
            <div class="hr-progress-fill" id="tech-live-progress-fill" style="width: 10%;"></div>
          </div>
        </div>

        <!-- AI Interviewer Box & Question Presentation -->
        <div class="tech-question-box">
          <div class="tech-interviewer-header">
            <!-- AI Avatar Orb with Speaking Animation -->
            <div class="tech-ai-avatar-wrap">
              <div class="tech-ai-avatar" id="tech-ai-avatar-orb">
                <span class="tech-avatar-icon">✦</span>
              </div>
              <div class="tech-ai-sound-ripples" id="tech-ai-ripples">
                <span></span><span></span><span></span>
              </div>
            </div>
            <div class="tech-interviewer-meta">
              <div class="tech-ai-title-row">
                <span class="tech-ai-name">PrepRise AI Interviewer</span>
                <span class="tech-ai-status" id="tech-ai-status-text">Speaking question...</span>
              </div>
              <div class="tech-question-meta-pills">
                <span class="tech-q-pill tech-q-pill--topic" id="tech-live-topic-pill">DATA STRUCTURES & ALGORITHMS</span>
                <span class="tech-q-pill tech-q-pill--subtopic" id="tech-live-subtopic-pill">Stacks & Queues</span>
                <span class="tech-q-pill tech-q-pill--adaptive" id="tech-live-adaptive-badge" style="display:none;">⚡ ADAPTIVE FOLLOW-UP</span>
              </div>
            </div>
          </div>

          <!-- Question Content -->
          <h2 class="tech-question-title" id="tech-live-question-text">
            What is the difference between an array and a linked list in terms of memory layout and complexity?
          </h2>

          <!-- Replay Audio & Request Hint Controls -->
          <div class="tech-question-aux-actions">
            <button type="button" class="tech-aux-btn" id="btn-replay-speech" onclick="replayTechQuestionTTS()">
              <svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="11 5 6 9 2 9 2 15 6 15 11 19 11 5"/><path d="M19.07 4.93a10 10 0 0 1 0 14.14M15.54 8.46a5 5 0 0 1 0 7.07"/></svg>
              <span>Replay Question</span>
            </button>
            <button type="button" class="tech-aux-btn" id="btn-request-hint" onclick="requestTechHint()">
              <span>💡 Request Hint</span>
            </button>
          </div>

          <!-- Hint Drawer (Hidden until explicitly asked) -->
          <div class="tech-hint-box" id="tech-hint-box" style="display:none;">
            <div class="tech-hint-header">
              <span>💡 Interviewer Hint</span>
              <button type="button" class="tech-hint-close" onclick="document.getElementById('tech-hint-box').style.display='none'">✕</button>
            </div>
            <p class="tech-hint-text" id="tech-hint-text">Think about contiguous versus scattered pointer-based heap node memory allocation.</p>
          </div>
        </div>

        <!-- Mode Selector Tabs (Allows candidate to switch if microphone or camera fails) -->
        <div class="hr-mode-tabs" id="tech-session-mode-tabs">
          <button type="button" class="hr-mode-tab" data-mode="text" onclick="switchTechSessionMode('text')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><polyline points="14 2 14 8 20 8"/><line x1="16" y1="13" x2="8" y2="13"/><line x1="16" y1="17" x2="8" y2="17"/></svg>
            <span>Text</span>
          </button>
          <button type="button" class="hr-mode-tab hr-mode-tab--active" data-mode="voice" onclick="switchTechSessionMode('voice')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/><path d="M19 10v2a7 7 0 0 1-14 0v-2"/><line x1="12" y1="19" x2="12" y2="23"/><line x1="8" y1="23" x2="16" y2="23"/></svg>
            <span>Voice</span>
          </button>
          <button type="button" class="hr-mode-tab" data-mode="video" onclick="switchTechSessionMode('video')">
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2" ry="2"/></svg>
            <span>Video</span>
          </button>
        </div>

        <!-- ==================== ANSWER CONTAINER 1: TEXT ==================== -->
        <div class="tech-answer-panel" id="tech-panel-text" style="display:none;">
          <div class="hr-textarea-wrapper">
            <textarea class="hr-textarea" id="tech-text-input" placeholder="Type your technical explanation here (e.g. definition, internal mechanics, code syntax or real-world trade-offs)..." oninput="onTechTextChange()"></textarea>
          </div>
          <div class="hr-panel-footer">
            <div class="hr-stats-badges">
              <span class="hr-stat-badge">Words: <b id="tech-word-count">0</b></span>
              <span class="hr-stat-badge">Characters: <b id="tech-char-count">0</b></span>
            </div>
            <button type="button" class="cta-button cta-button--analyze" id="tech-btn-submit-text" onclick="submitTechAnswer()">
              <span class="cta-button__text">Submit Answer</span>
              <span class="cta-button__arrow">→</span>
            </button>
          </div>
        </div>

        <!-- ==================== ANSWER CONTAINER 2: VOICE ==================== -->
        <div class="tech-answer-panel" id="tech-panel-voice">
          <div class="hr-voice-recorder-card">
            <!-- Pulsing Mic Orb -->
            <div class="hr-mic-orb-container">
              <div class="hr-mic-orb" id="tech-mic-orb">
                <svg width="32" height="32" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                  <path d="M12 1a3 3 0 0 0-3 3v8a3 3 0 0 0 6 0V4a3 3 0 0 0-3-3z"/>
                  <path d="M19 10v2a7 7 0 0 1-14 0v-2"/>
                  <line x1="12" y1="19" x2="12" y2="23"/>
                  <line x1="8" y1="23" x2="16" y2="23"/>
                </svg>
              </div>
              <div class="hr-sound-waves" id="tech-voice-waves">
                <span class="hr-wave-bar"></span>
                <span class="hr-wave-bar"></span>
                <span class="hr-wave-bar"></span>
                <span class="hr-wave-bar"></span>
                <span class="hr-wave-bar"></span>
              </div>
            </div>

            <div class="hr-recording-status" id="tech-voice-status">Ready to speak your answer</div>
            <div class="hr-recording-timer" id="tech-voice-timer">00:00</div>

            <!-- Voice Controls -->
            <div class="hr-rec-actions">
              <button type="button" class="hr-rec-btn hr-rec-btn--start" id="tech-btn-voice-start" onclick="startTechVoiceRecording()">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="8"/></svg>
                <span>Start Recording</span>
              </button>
              <button type="button" class="hr-rec-btn hr-rec-btn--stop" id="tech-btn-voice-stop" style="display:none;" onclick="stopTechVoiceRecording()">
                <div class="hr-stop-square"></div>
                <span>Stop Recording</span>
              </button>
            </div>

            <!-- Real-time Speech Transcription (Editable by Candidate) -->
            <div class="tech-transcript-box">
              <div class="tech-transcript-header">
                <span class="tech-transcript-label">Transcribed Answer (Editable):</span>
                <span class="tech-transcript-hint">Edit any misheard technical words before submitting</span>
              </div>
              <textarea class="tech-transcript-textarea" id="tech-voice-transcript" placeholder="Your speech will appear here automatically. You can edit this text anytime before submitting..." oninput="onTechVoiceTranscriptChange()"></textarea>
            </div>

            <!-- Submit Voice Answer CTA -->
            <div class="tech-voice-footer">
              <button type="button" class="cta-button cta-button--analyze" id="tech-btn-submit-voice" onclick="submitTechAnswer()">
                <span class="cta-button__text">Submit Answer</span>
                <span class="cta-button__arrow">→</span>
              </button>
            </div>
          </div>
        </div>

        <!-- ==================== ANSWER CONTAINER 3: VIDEO ==================== -->
        <div class="tech-answer-panel" id="tech-panel-video" style="display:none;">
          <div class="tech-video-layout">
            <!-- Video Grid -->
            <div class="tech-video-streams-grid">
              <!-- AI Interviewer Box -->
              <div class="tech-stream-box tech-stream-box--ai">
                <div class="tech-ai-video-avatar">
                  <div class="tech-ai-orb-lg" id="tech-video-ai-orb">✦</div>
                  <div class="tech-ai-video-waves" id="tech-video-ai-waves">
                    <span></span><span></span><span></span><span></span><span></span>
                  </div>
                </div>
                <div class="tech-stream-tag">AI Technical Interviewer</div>
              </div>

              <!-- Candidate Camera Stream -->
              <div class="tech-stream-box tech-stream-box--user">
                <video id="tech-user-webcam" autoplay playsinline muted class="tech-webcam-element"></video>
                <div class="tech-webcam-placeholder" id="tech-webcam-placeholder">
                  <svg width="42" height="42" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.6"><polygon points="23 7 16 12 23 17 23 7"/><rect x="1" y="5" width="15" height="14" rx="2" ry="2"/></svg>
                  <p>Click "Start Video Answer" to activate camera</p>
                </div>
                <div class="tech-stream-tag">Candidate Feed</div>
                <div class="tech-stream-indicators">
                  <span class="tech-ind-dot tech-ind-dot--cam" id="tech-ind-cam">CAM</span>
                  <span class="tech-ind-dot tech-ind-dot--mic" id="tech-ind-mic">MIC</span>
                </div>
              </div>
            </div>

            <!-- Error fallback banner -->
            <div class="tech-perm-error-card" id="tech-video-perm-error" style="display:none;">
              <p>Camera or microphone permission was denied. You can switch to Voice or Text mode without losing your progress.</p>
              <button type="button" class="tech-btn-switch-text" onclick="switchTechSessionMode('text')">Switch to Text Mode</button>
            </div>

            <!-- Controls & Video Transcript -->
            <div class="tech-video-controls-row">
              <div class="hr-rec-actions">
                <button type="button" class="hr-rec-btn hr-rec-btn--start" id="tech-btn-video-start" onclick="startTechVideoRecording()">
                  <svg width="18" height="18" viewBox="0 0 24 24" fill="currentColor"><circle cx="12" cy="12" r="8"/></svg>
                  <span>Start Video Answer</span>
                </button>
                <button type="button" class="hr-rec-btn hr-rec-btn--stop" id="tech-btn-video-stop" style="display:none;" onclick="stopTechVideoRecording()">
                  <div class="hr-stop-square"></div>
                  <span>Stop Recording</span>
                </button>
              </div>
              <div class="tech-recording-timer" id="tech-video-timer">00:00</div>
            </div>

            <div class="tech-transcript-box">
              <div class="tech-transcript-header">
                <span class="tech-transcript-label">Transcribed Video Answer (Editable):</span>
              </div>
              <textarea class="tech-transcript-textarea" id="tech-video-transcript" placeholder="Transcribed speech from video answer will appear here..." oninput="onTechVideoTranscriptChange()"></textarea>
            </div>

            <div class="tech-voice-footer">
              <button type="button" class="cta-button cta-button--analyze" id="tech-btn-submit-video" onclick="submitTechAnswer()">
                <span class="cta-button__text">Submit Answer</span>
                <span class="cta-button__arrow">→</span>
              </button>
            </div>
          </div>
        </div>

        <!-- ==================== ANSWER CONTAINER 4: CODING QUESTIONS ==================== -->
        <div class="tech-answer-panel" id="tech-panel-coding" style="display:none;">
          <div class="tech-coding-layout">
            <!-- Problem Description Card -->
            <div class="tech-problem-card">
              <div class="tech-problem-header">
                <h3 class="tech-problem-title" id="tech-problem-title">Find Second Largest Element</h3>
                <span class="tech-problem-diff" id="tech-problem-diff">Easy</span>
              </div>
              <div class="tech-problem-body" id="tech-problem-body">
                <p id="tech-problem-statement">Given an array of integers `nums`, find and return the second largest distinct element.</p>
                
                <div class="tech-problem-sec">
                  <span class="tech-sec-title">Input Format:</span>
                  <p id="tech-problem-input-fmt">An array of integers `nums`.</p>
                </div>
                <div class="tech-problem-sec">
                  <span class="tech-sec-title">Output Format:</span>
                  <p id="tech-problem-output-fmt">An integer representing the second largest distinct number, or -1.</p>
                </div>
                <div class="tech-problem-sec">
                  <span class="tech-sec-title">Example:</span>
                  <pre class="tech-code-snippet" id="tech-problem-example">Input: nums = [12, 35, 1, 10, 34, 1]\nOutput: 34</pre>
                </div>
                <div class="tech-problem-sec">
                  <span class="tech-sec-title">Constraints:</span>
                  <p id="tech-problem-constraints">2 &lt;= nums.length &lt;= 10^5</p>
                </div>
              </div>
            </div>

            <!-- Code Editor & Execution Panel -->
            <div class="tech-editor-card">
              <!-- Editor Header: Language selector & Actions -->
              <div class="tech-editor-header">
                <div class="tech-editor-lang-wrap">
                  <label for="tech-code-lang" class="tech-lang-label">Language:</label>
                  <select id="tech-code-lang" class="tech-lang-select" onchange="onTechCodeLangChange(this.value)">
                    <option value="python" selected>Python 3</option>
                    <option value="javascript">JavaScript (Node.js)</option>
                    <option value="java">Java</option>
                    <option value="c">C</option>
                    <option value="cpp">C++</option>
                  </select>
                </div>
                <button type="button" class="tech-editor-reset-btn" onclick="resetTechCodeTemplate()" title="Reset Starter Code">↺ Reset Code</button>
              </div>

              <!-- Interactive Code Editor -->
              <div class="tech-editor-wrap">
                <div class="tech-editor-gutter" id="tech-editor-gutter">1<br>2<br>3<br>4<br>5</div>
                <textarea class="tech-code-textarea" id="tech-code-editor" spellcheck="false" placeholder="// Write your solution here..." onkeydown="handleCodeEditorKey(event)" oninput="updateEditorGutter()"></textarea>
              </div>

              <!-- Test Cases & Output Drawer -->
              <div class="tech-test-drawer">
                <div class="tech-test-tabs" id="tech-test-tabs">
                  <button type="button" class="tech-test-tab tech-test-tab--active" onclick="switchTestCaseTab(0)">Test Case 1</button>
                  <button type="button" class="tech-test-tab" onclick="switchTestCaseTab(1)">Test Case 2</button>
                  <button type="button" class="tech-test-tab" onclick="switchTestCaseTab(2)">Test Case 3</button>
                </div>
                <div class="tech-test-content" id="tech-test-content">
                  <!-- Injected dynamically -->
                </div>
              </div>

              <!-- Code Action Buttons -->
              <div class="tech-editor-actions">
                <button type="button" class="tech-btn-run" id="btn-run-code" onclick="runTechCodeEvaluation()">
                  <svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"/></svg>
                  <span>Run Code</span>
                </button>
                <button type="button" class="cta-button cta-button--analyze" id="btn-submit-code" onclick="submitTechCodeAnswer()">
                  <span class="cta-button__text">Submit Code</span>
                  <span class="cta-button__arrow">✦</span>
                </button>
              </div>
            </div>
          </div>
        </div>

        <!-- ==================== FEEDBACK CARD AFTER EACH ANSWER (Section 13) ==================== -->
        <div class="tech-feedback-card" id="tech-feedback-card" style="display:none;">
          <div class="tech-feedback-header">
            <div class="tech-feedback-score-pill">
              <span class="tech-fb-score-label">Answer Score:</span>
              <b class="tech-fb-score-val" id="tech-fb-score-val">7.5 / 10</b>
            </div>
            <div class="tech-fb-auto-advance" id="tech-fb-countdown-text">Next question in 5s...</div>
          </div>

          <div class="tech-fb-sections">
            <div class="tech-fb-sec tech-fb-sec--well">
              <span class="tech-fb-sec-title">✓ What you did well:</span>
              <ul class="tech-fb-list" id="tech-fb-well-list">
                <li>Correctly articulated core concepts.</li>
              </ul>
            </div>
            <div class="tech-fb-sec tech-fb-sec--improve">
              <span class="tech-fb-sec-title">⚠ What can be improved:</span>
              <ul class="tech-fb-list" id="tech-fb-improve-list">
                <li>Provide concrete real-world engineering examples.</li>
              </ul>
            </div>
            <div class="tech-fb-sec tech-fb-sec--approach">
              <span class="tech-fb-sec-title">💡 Better approach:</span>
              <p class="tech-fb-approach-text" id="tech-fb-approach-text">Start with a concise definition, explain the internal mechanism, and wrap up with runtime trade-offs.</p>
            </div>
          </div>

          <div class="tech-fb-footer">
            <button type="button" class="cta-button cta-button--full" onclick="proceedToNextTechQuestion()">
              <span class="cta-button__text">Next Question →</span>
            </button>
          </div>
        </div>
      </div>
    </section>

    <!-- ========================================================================== -->
    <!-- SCREEN 5: FINAL REPORT SCREEN (Technical Interview Complete 🎉)            -->
    <!-- ========================================================================== -->
    <section class="screen" id="screen-tech-report">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
        <div class="sparkle sparkle--5">✦</div>
      </div>

      <div class="screen__content screen__content--report">
        <!-- Header -->
        <header class="header header--inner">
          <div class="logo">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Toggle Theme" aria-label="Toggle theme">
              <span class="theme-icon theme-icon--sun"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><circle cx="12" cy="12" r="5"></circle></svg></span>
              <span class="theme-icon theme-icon--moon"><svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path></svg></span>
            </button>
            <button class="btn-back" onclick="navigateTo('screen-tech-track', true)" title="Back to Tracks">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2"><line x1="19" y1="12" x2="5" y2="12"/><polyline points="12 19 5 12 12 5"/></svg>
            </button>
          </div>
        </header>

        <!-- Final Report Hero Card -->
        <div class="hr-report-hero">
          <div class="hr-report-confetti">🎉</div>
          <h1 class="hr-report-title">Technical Interview <span class="gradient-text">Complete!</span></h1>
          <p class="hr-report-subtitle">Your comprehensive AI technical competency & placement readiness report</p>
        </div>

        <!-- Overall Score Card -->
        <div class="hr-score-card">
          <div class="hr-score-circle">
            <span class="hr-score-number" id="tech-final-score-num">82</span>
            <span class="hr-score-denom">/ 100</span>
          </div>
          <div class="hr-score-meta">
            <div class="hr-score-grade" id="tech-final-grade">GRADE A</div>
            <div class="hr-score-verdict" id="tech-final-verdict">Interview Ready • High Placement Probability</div>
            <div class="hr-score-tags">
              <span class="hr-tag" id="tech-final-tag-track">DSA & Programming</span>
              <span class="hr-tag" id="tech-final-tag-diff">Medium</span>
              <span class="hr-tag" id="tech-final-tag-count">10 Questions</span>
              <span class="hr-tag" id="tech-final-tag-mode">Voice Mode</span>
            </div>
          </div>
        </div>

        <!-- Domain Competency Breakdown (Section 14) -->
        <div class="hr-report-card">
          <h3 class="hr-card-title">Domain Competency Breakdown</h3>
          <div class="hr-report-metrics-grid">
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Technical Knowledge</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-knowledge-bar" style="width: 82%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-knowledge-val">82 / 100</span>
            </div>
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Problem Solving</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-problem-bar" style="width: 80%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-problem-val">80 / 100</span>
            </div>
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Conceptual Understanding</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-conceptual-bar" style="width: 84%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-conceptual-val">84 / 100</span>
            </div>
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Coding Ability</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-coding-bar" style="width: 85%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-coding-val">85 / 100</span>
            </div>
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Communication</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-comm-bar" style="width: 82%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-comm-val">82 / 100</span>
            </div>
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Answer Relevance</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-relevance-bar" style="width: 88%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-relevance-val">88 / 100</span>
            </div>
            <div class="hr-rep-metric">
              <span class="hr-rep-label">Resume / Project Knowledge</span>
              <div class="hr-rep-bar-wrap"><div class="hr-rep-bar-fill" id="tech-domain-resume-bar" style="width: 85%;"></div></div>
              <span class="hr-rep-val" id="tech-domain-resume-val">85 / 100</span>
            </div>
          </div>
        </div>

        <!-- Topic-Wise Performance (Section 15) -->
        <div class="hr-report-card">
          <h3 class="hr-card-title">Topic-wise Performance</h3>
          <p class="hr-card-sub" style="font-size:12.5px; color:#94a3b8; margin-top:-4px; margin-bottom:12px;">Accuracy calculated from technical questions evaluated across your chosen topics</p>
          <div class="tech-topic-metrics-grid" id="tech-report-topics-grid">
            <!-- Dynamically populated -->
          </div>
        </div>

        <!-- Strengths, Improvements & Recommended Practice (Section 16) -->
        <div class="hr-report-feedback-grid">
          <!-- Strong Areas -->
          <div class="hr-fb-card hr-fb-card--strengths">
            <div class="hr-fb-header">
              <span class="hr-fb-icon">🌟</span>
              <h4 class="hr-fb-title">Your Strong Areas</h4>
            </div>
            <ul class="hr-fb-list" id="tech-report-strengths-list">
              <li>Strong understanding of OOP principles and design patterns.</li>
              <li>Accurate explanation of contiguous memory layout in array structures.</li>
            </ul>
          </div>

          <!-- Areas to Improve -->
          <div class="hr-fb-card hr-fb-card--improve">
            <div class="hr-fb-header">
              <span class="hr-fb-icon">⚠️</span>
              <h4 class="hr-fb-title">Areas to Improve</h4>
            </div>
            <ul class="hr-fb-list" id="tech-report-improve-list">
              <li>Practice multi-table SQL joins and transaction isolation levels.</li>
              <li>Analyze auxiliary space complexity explicitly when discussing tree traversals.</li>
            </ul>
          </div>
        </div>

        <!-- Recommended Topics to Practice -->
        <div class="hr-report-card">
          <h3 class="hr-card-title">Recommended Topics to Practice</h3>
          <div class="tech-rec-topics-pills" id="tech-report-rec-pills">
            <span class="tech-rec-pill">B+ Tree Database Indexing</span>
            <span class="tech-rec-pill">Process Synchronization & Semaphores</span>
            <span class="tech-rec-pill">Dynamic Programming Memoization</span>
          </div>
        </div>

        <!-- Personalized Interview Tips (3-5 tips) -->
        <div class="hr-report-card">
          <h3 class="hr-card-title">Personalized Interview Tips</h3>
          <div class="tech-tips-list" id="tech-report-tips-list">
            <!-- Dynamically populated -->
          </div>
        </div>

        <!-- Question Review Accordion -->
        <div class="hr-report-card">
          <h3 class="hr-card-title">Question-by-Question Review</h3>
          <p class="hr-card-sub" style="font-size:12.5px; color:#94a3b8; margin-top:-4px; margin-bottom:12px;">Click any question to view your response, evaluation score, and ideal answer.</p>
          <div class="tech-questions-accordion" id="tech-report-questions-accordion">
            <!-- Dynamically populated -->
          </div>
        </div>

        <!-- Report Bottom Actions -->
        <div class="hr-report-actions">
          <button type="button" class="cta-button cta-button--full" onclick="restartTechnicalInterview()">
            <span class="cta-button__text">Practice Again</span>
            <span class="cta-button__arrow">↺</span>
          </button>
          <button type="button" class="tech-btn-secondary" onclick="navigateTo('screen-mock-interview')">
            Back to Interview Tracks
          </button>
        </div>
      </div>
    </section>
'''

# Insert tech_screens_html right after the closing tag of screen-mock-interview: </section>
target_marker = '    </section>\n\n    <!-- ==================== SCREEN: HR INTERVIEW MODULES ===================='
if target_marker in content:
    content = content.replace(target_marker, '    </section>\n' + tech_screens_html + '\n    <!-- ==================== SCREEN: HR INTERVIEW MODULES ====================')
    print("Injected 5 Technical Interview screens after screen-mock-interview")
else:
    print("Could not find target_marker, searching alternative...")
    idx = content.find('id="screen-hr-interview"')
    if idx != -1:
        sec_start = content.rfind('<section class="screen"', 0, idx)
        content = content[:sec_start] + tech_screens_html + '\n    ' + content[sec_start:]
        print("Injected 5 Technical Interview screens before screen-hr-interview")

with open("index.html", "w", encoding="utf-8") as f:
    f.write(content)

print("index.html updated successfully!")
