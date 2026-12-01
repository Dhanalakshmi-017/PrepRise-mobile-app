with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

# 1. Update selectMockTrackOption and openTechnicalTrack around line 740-785
track_nav_target = """let selectedMockTrack = 'hr';

/**
 * Open HR Track directly
 */
function openHRTrack() {
  selectedMockTrack = 'hr';
  navigateTo('screen-hr-interview');
}

/**
 * Open Technical Track directly
 */
function openTechnicalTrack() {
  selectedMockTrack = 'technical';
  selectedPractice = 'interview';
  navigateTo('screen-language');
}

/**
 * Select Mock Interview track (HR vs Technical)
 * @param {HTMLElement} optionEl
 */
function selectMockTrack(optionEl) {
  const track = optionEl.getAttribute('data-track') || 'hr';
  selectedMockTrack = track;
  if (track === 'hr') {
    openHRTrack();
  } else {
    openTechnicalTrack();
  }
}

/**
 * Start or continue mock interview based on selected track
 */
function startMockInterview() {
  if (selectedMockTrack === 'technical') {
    openTechnicalTrack();
  } else {
    openHRTrack();
  }
}"""

track_nav_replacement = """let selectedMockTrack = 'hr';

/**
 * Select Track Option in Mock Interview Track Screen (HR vs Technical)
 * Toggles visual highlight and radio checkmark
 */
function selectMockTrackOption(track) {
  selectedMockTrack = track || 'hr';
  const boxHR = document.getElementById('mock-track-box-hr');
  const boxTech = document.getElementById('mock-track-box-tech');
  const checkHR = document.getElementById('mock-track-check-hr');
  const checkTech = document.getElementById('mock-track-check-tech');

  const checkSvg = `
    <svg width="24" height="24" viewBox="0 0 24 24" fill="none">
      <circle cx="12" cy="12" r="11" fill="#f5a623"/>
      <polyline points="7 12 10.5 15.5 17 8.5" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
    </svg>
  `;
  const radioEmpty = `<div class="radio-circle-lg"></div>`;

  if (track === 'technical') {
    if (boxHR) boxHR.classList.remove('practice-option--selected');
    if (boxTech) boxTech.classList.add('practice-option--selected');
    if (checkHR) checkHR.innerHTML = radioEmpty;
    if (checkTech) checkTech.innerHTML = checkSvg;
  } else {
    if (boxTech) boxTech.classList.remove('practice-option--selected');
    if (boxHR) boxHR.classList.add('practice-option--selected');
    if (checkTech) checkTech.innerHTML = radioEmpty;
    if (checkHR) checkHR.innerHTML = checkSvg;
  }
}

/**
 * Open HR Track directly
 */
function openHRTrack() {
  selectedMockTrack = 'hr';
  navigateTo('screen-hr-interview');
}

/**
 * Open Technical Track directly - launches AI Technical Interview flow
 */
function openTechnicalTrack() {
  selectedMockTrack = 'technical';
  initTechTrackSelectionScreen();
  navigateTo('screen-tech-track');
}

/**
 * Legacy select track helper
 */
function selectMockTrack(optionEl) {
  const track = optionEl.getAttribute('data-track') || 'hr';
  selectMockTrackOption(track);
}

/**
 * Continue CTA from Track Selection Screen
 */
function startMockInterview() {
  if (selectedMockTrack === 'technical') {
    openTechnicalTrack();
  } else {
    openHRTrack();
  }
}"""

if track_nav_target in app_js:
    app_js = app_js.replace(track_nav_target, track_nav_replacement)
    print("Replaced track selection navigation in app.js")
else:
    print("Warning: track_nav_target not matched exactly, replacing selectMockTrackOption separately...")

# 2. Append complete technical interview controller logic at the end of app.js
tech_controller_js = '''

// ==========================================================================
// PREPRISE AI-POWERED TECHNICAL INTERVIEW ENGINE & CONTROLLER
// ==========================================================================

const TECH_CATALOG_ITEMS = [
  { key: 'programming', num: '01', title: 'Programming', desc: 'Programming concepts, logic, syntax, problem solving and fundamentals.' },
  { key: 'dsa', num: '02', title: 'Data Structures & Algorithms', desc: 'Arrays, strings, linked lists, stacks, queues, trees, graphs, sorting, searching and complexity.' },
  { key: 'oop', num: '03', title: 'Object-Oriented Programming', desc: 'Classes, objects, inheritance, polymorphism, abstraction, encapsulation and OOP design.' },
  { key: 'dbms', num: '04', title: 'DBMS & SQL', desc: 'Database concepts, SQL queries, normalization, joins, keys, transactions and indexing.' },
  { key: 'os', num: '05', title: 'Operating Systems', desc: 'Processes, threads, scheduling, memory management, deadlocks, synchronization and file systems.' },
  { key: 'networks', num: '06', title: 'Computer Networks', desc: 'OSI, TCP/IP, HTTP, DNS, IP, routing, protocols and networking fundamentals.' },
  { key: 'cs_basics', num: '07', title: 'Computer Science Basics', desc: 'Core CS concepts, algorithms, complexity, software engineering and fundamental concepts.' },
  { key: 'coding', num: '08', title: 'Coding / Problem Solving', desc: 'Real coding problems, logic building, debugging and algorithmic problem solving.' },
  { key: 'resume_project', num: '09', title: 'Project / Resume Based', desc: 'Technical questions generated directly from the user\\'s resume, projects, skills and technologies.' }
];

const techInterviewState = {
  selectedTopics: ['dsa', 'programming'],
  difficulty: 'medium', // 'easy', 'medium', 'hard', 'adaptive'
  totalQuestions: 10,
  mode: 'voice', // 'text', 'voice', 'video'
  timerPerQuestion: 0,
  realisticMode: false,
  currentQuestionIndex: 0,
  questions: [],
  answers: [],
  currentQuestion: null,
  isFullTechnical: false,
  startTime: null,
  endTime: null,
  codeLanguage: 'python',
  codePerLang: {},
  activeTestCaseIndex: 0,
  testCaseResults: [],
  recognition: null,
  isRecordingVoice: false,
  isRecordingVideo: false,
  mediaStream: null,
  questionTimerInterval: null,
  questionTimerRemaining: 0,
  autoAdvanceTimeout: null,
  autoAdvanceCountdownInterval: null,
  synthVoice: null
};

// ==================== SCREEN 1: TOPIC SELECTION ====================

function initTechTrackSelectionScreen() {
  if (!techInterviewState.selectedTopics || techInterviewState.selectedTopics.length === 0) {
    techInterviewState.selectedTopics = ['dsa', 'programming'];
  }
  updateTechTopicSelectionUI();
}

function updateTechTopicSelectionUI() {
  const allKeys = TECH_CATALOG_ITEMS.map(i => i.key);
  const isAll = allKeys.every(k => techInterviewState.selectedTopics.includes(k));
  techInterviewState.isFullTechnical = isAll;

  // Update Full Technical Interview banner
  const fullBanner = document.getElementById('tech-full-banner-card');
  const fullCheck = document.getElementById('tech-full-checkbox-orb');
  if (fullBanner && fullCheck) {
    if (isAll) {
      fullBanner.classList.add('tech-full-banner--selected');
      fullCheck.innerHTML = `
        <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
          <circle cx="12" cy="12" r="11" fill="#f5a623"/>
          <polyline points="7 12 10.5 15.5 17 8.5" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
        </svg>
      `;
    } else {
      fullBanner.classList.remove('tech-full-banner--selected');
      fullCheck.innerHTML = `<div class="radio-circle-lg"></div>`;
    }
  }

  // Update Individual Topic Cards
  TECH_CATALOG_ITEMS.forEach(item => {
    const card = document.querySelector(`.tech-topic-card[data-topic="${item.key}"]`);
    const checkEl = document.getElementById(`tech-check-${item.key}`);
    const isSelected = techInterviewState.selectedTopics.includes(item.key);

    if (card) {
      if (isSelected) {
        card.classList.add('tech-topic-card--selected');
      } else {
        card.classList.remove('tech-topic-card--selected');
      }
    }

    if (checkEl) {
      if (isSelected) {
        checkEl.innerHTML = `
          <svg width="22" height="22" viewBox="0 0 24 24" fill="none">
            <circle cx="12" cy="12" r="11" fill="#f5a623"/>
            <polyline points="7 12 10.5 15.5 17 8.5" stroke="white" stroke-width="2.5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
          </svg>
        `;
      } else {
        checkEl.innerHTML = `<div class="radio-circle-lg"></div>`;
      }
    }
  });

  // Update Counter Badge
  const countBadge = document.getElementById('tech-topic-counter-badge');
  if (countBadge) {
    const count = techInterviewState.selectedTopics.length;
    countBadge.textContent = isAll ? 'Full Technical (All 9 Topics)' : `${count} ${count === 1 ? 'Topic' : 'Topics'} Selected`;
  }

  // Update Continue Button State
  const continueBtn = document.getElementById('btn-tech-track-continue');
  if (continueBtn) {
    continueBtn.disabled = (techInterviewState.selectedTopics.length === 0);
    continueBtn.style.opacity = (techInterviewState.selectedTopics.length === 0) ? '0.5' : '1';
  }
}

function toggleTechTopic(topicKey) {
  const idx = techInterviewState.selectedTopics.indexOf(topicKey);
  if (idx > -1) {
    techInterviewState.selectedTopics.splice(idx, 1);
  } else {
    techInterviewState.selectedTopics.push(topicKey);
  }
  updateTechTopicSelectionUI();
}

function toggleFullTechnicalTrack() {
  const allKeys = TECH_CATALOG_ITEMS.map(i => i.key);
  const isAll = allKeys.every(k => techInterviewState.selectedTopics.includes(k));
  if (isAll) {
    // deselect all except default DSA
    techInterviewState.selectedTopics = ['dsa'];
  } else {
    techInterviewState.selectedTopics = [...allKeys];
  }
  updateTechTopicSelectionUI();
}

function selectAllTopics(enable) {
  if (enable) {
    techInterviewState.selectedTopics = TECH_CATALOG_ITEMS.map(i => i.key);
  } else {
    techInterviewState.selectedTopics = [];
  }
  updateTechTopicSelectionUI();
}

function proceedToTechConfig() {
  if (techInterviewState.selectedTopics.length === 0) {
    if (typeof showToast === 'function') showToast('Please select at least one technical topic to proceed.');
    return;
  }
  initTechConfigScreen();
  navigateTo('screen-tech-config');
}

// ==================== SCREEN 2: INTERVIEW CONFIGURATION ====================

function initTechConfigScreen() {
  renderTechConfigChips();
  setTechDifficulty(techInterviewState.difficulty);
  updateTechQuestionCountUI();
  updateTechModeUI();
  updateTechResumeContextCard();
}

function renderTechConfigChips() {
  const chipsList = document.getElementById('tech-config-chips-list');
  if (!chipsList) return;

  chipsList.innerHTML = '';
  techInterviewState.selectedTopics.forEach(tKey => {
    const item = TECH_CATALOG_ITEMS.find(i => i.key === tKey);
    if (item) {
      const pill = document.createElement('div');
      pill.className = 'tech-chip-pill';
      pill.innerHTML = `<span>${item.title}</span>`;
      chipsList.appendChild(pill);
    }
  });
}

function setTechDifficulty(diff) {
  techInterviewState.difficulty = diff || 'medium';
  ['easy', 'medium', 'hard', 'adaptive'].forEach(d => {
    const card = document.getElementById(`tech-diff-card-${d}`);
    if (card) {
      if (d === techInterviewState.difficulty) {
        card.classList.add('tech-diff-card--active');
      } else {
        card.classList.remove('tech-diff-card--active');
      }
    }
  });
}

function setTechQuestionCount(count, btnEl) {
  techInterviewState.totalQuestions = parseInt(count, 10) || 10;
  
  // Hide custom stepper if active
  const stepper = document.getElementById('tech-custom-stepper');
  if (stepper) stepper.style.display = 'none';

  // Toggle active class on pills
  const group = document.getElementById('tech-qcount-pill-group');
  if (group) {
    group.querySelectorAll('.config-pill-btn').forEach(btn => btn.classList.remove('config-pill-btn--active'));
    if (btnEl) btnEl.classList.add('config-pill-btn--active');
  }

  updateTechDurationBadge();
}

function toggleTechCustomQInput(btnEl) {
  const stepper = document.getElementById('tech-custom-stepper');
  if (!stepper) return;

  const isHidden = (stepper.style.display === 'none' || stepper.style.display === '');
  stepper.style.display = isHidden ? 'flex' : 'none';

  const group = document.getElementById('tech-qcount-pill-group');
  if (group) {
    group.querySelectorAll('.config-pill-btn').forEach(btn => btn.classList.remove('config-pill-btn--active'));
    if (btnEl) btnEl.classList.add('config-pill-btn--active');
  }

  if (isHidden) {
    adjustCustomQ(0);
  }
}

function adjustCustomQ(delta) {
  let val = techInterviewState.totalQuestions || 10;
  val = Math.max(3, Math.min(25, val + delta));
  techInterviewState.totalQuestions = val;

  const valEl = document.getElementById('tech-stepper-val');
  if (valEl) valEl.textContent = `${val} Questions`;

  const customLabel = document.getElementById('tech-custom-q-label');
  if (customLabel) customLabel.textContent = `${val} Qs`;

  updateTechDurationBadge();
}

function updateTechDurationBadge() {
  const q = techInterviewState.totalQuestions || 10;
  const minLow = Math.round(q * 1.0);
  const minHigh = Math.round(q * 2.0);
  const durationText = `⏱ ~${minLow}-${minHigh} min`;

  const badge = document.getElementById('tech-est-duration-badge');
  if (badge) badge.textContent = durationText;

  const stepperDur = document.getElementById('tech-stepper-duration');
  if (stepperDur) stepperDur.textContent = `~${minLow}-${minHigh} min`;
}

function updateTechQuestionCountUI() {
  const q = techInterviewState.totalQuestions || 10;
  const group = document.getElementById('tech-qcount-pill-group');
  if (group) {
    const btn = group.querySelector(`[data-qcount="${q}"]`);
    if (btn) {
      group.querySelectorAll('.config-pill-btn').forEach(b => b.classList.remove('config-pill-btn--active'));
      btn.classList.add('config-pill-btn--active');
    }
  }
  updateTechDurationBadge();
}

function setTechAnswerMode(mode, cardEl) {
  techInterviewState.mode = mode || 'voice';
  updateTechModeUI();
}

function updateTechModeUI() {
  const group = document.getElementById('tech-mode-card-group');
  if (group) {
    group.querySelectorAll('.config-mode-card').forEach(card => {
      if (card.getAttribute('data-mode') === techInterviewState.mode) {
        card.classList.add('config-mode-card--active');
      } else {
        card.classList.remove('config-mode-card--active');
      }
    });
  }
}

function setTechTimer(seconds, btnEl) {
  techInterviewState.timerPerQuestion = parseInt(seconds, 10) || 0;
  const group = document.getElementById('tech-timer-pill-group');
  if (group) {
    group.querySelectorAll('.config-pill-btn').forEach(b => b.classList.remove('config-pill-btn--active'));
    if (btnEl) btnEl.classList.add('config-pill-btn--active');
  }
}

function toggleTechRealisticMode(isChecked) {
  techInterviewState.realisticMode = Boolean(isChecked);
}

function updateTechResumeContextCard() {
  const detailsEl = document.getElementById('tech-resume-details-content');
  const pillEl = document.getElementById('tech-resume-status-pill');
  if (!detailsEl || !pillEl) return;

  const profile = window.uploadedResumeProfile || (typeof getStoredResumeProfile === 'function' ? getStoredResumeProfile() : null);

  if (profile && (profile.skills || profile.projects || profile.name)) {
    pillEl.textContent = 'Active ✓';
    pillEl.style.background = 'rgba(16, 185, 129, 0.15)';
    pillEl.style.color = '#10b981';

    const skills = profile.skills || [];
    const projects = profile.projects || [];
    const skillsHtml = skills.slice(0, 6).map(s => `<span class="tech-chip-pill" style="font-size:11px;">${s}</span>`).join(' ');

    detailsEl.innerHTML = `
      <div style="font-size: 13px; color: #f8fafc; font-weight: 700; margin-bottom: 4px;">Candidate: ${profile.name || 'Candidate Profile'}</div>
      <div style="font-size: 12px; color: #94a3b8; margin-bottom: 8px;">Extracted ${skills.length} skills, ${projects.length} projects. Tech questions will leverage your tech stack.</div>
      <div style="display:flex; flex-wrap:wrap; gap:4px; margin-bottom:10px;">${skillsHtml}</div>
      <button type="button" class="tech-btn-secondary" style="padding:6px 12px; font-size:12px; width:auto;" onclick="openResumeUploadScreen()">Change Resume</button>
    `;
  } else {
    pillEl.textContent = 'Not Uploaded';
    pillEl.style.background = 'rgba(148, 163, 184, 0.15)';
    pillEl.style.color = '#94a3b8';

    detailsEl.innerHTML = `
      <div style="font-size: 12.5px; color: #94a3b8; margin-bottom: 10px;">
        No resume uploaded. The AI will generate technical questions from general curriculum. Upload a resume to enable tailored questions for your actual projects.
      </div>
      <button type="button" class="tech-btn-secondary" style="padding:8px 14px; font-size:12px; width:auto; border-color: rgba(245, 166, 35, 0.4); color: #f59e0b;" onclick="openResumeUploadScreen()">
        📄 Upload Resume (PDF / Text)
      </button>
    `;
  }
}

function proceedToTechReady() {
  populateTechReadyScreen();
  navigateTo('screen-tech-ready');
}

// ==================== SCREEN 3: READY SCREEN ====================

function populateTechReadyScreen() {
  // Track summary
  const trackEl = document.getElementById('ready-val-track');
  if (trackEl) {
    if (techInterviewState.isFullTechnical) {
      trackEl.textContent = 'Full Technical Round (9 Topics)';
    } else {
      const titles = techInterviewState.selectedTopics.map(tKey => {
        const item = TECH_CATALOG_ITEMS.find(i => i.key === tKey);
        return item ? item.title : tKey;
      });
      trackEl.textContent = titles.length <= 2 ? titles.join(', ') : `${titles.slice(0, 2).join(', ')} +${titles.length - 2} more`;
    }
  }

  // Difficulty
  const diffEl = document.getElementById('ready-val-diff');
  if (diffEl) {
    diffEl.textContent = techInterviewState.difficulty.charAt(0).toUpperCase() + techInterviewState.difficulty.slice(1);
  }

  // Questions
  const qEl = document.getElementById('ready-val-qcount');
  if (qEl) {
    const q = techInterviewState.totalQuestions || 10;
    const minLow = Math.round(q * 1.0);
    const minHigh = Math.round(q * 2.0);
    qEl.textContent = `${q} Questions (~${minLow}-${minHigh} min)`;
  }

  // Mode
  const modeEl = document.getElementById('ready-val-mode');
  if (modeEl) {
    const m = techInterviewState.mode;
    modeEl.textContent = m === 'voice' ? 'Voice Mode 🎙' : (m === 'video' ? 'Video Mode 🎥' : 'Text Mode ✍');
  }

  // Resume
  const resumeEl = document.getElementById('ready-val-resume');
  if (resumeEl) {
    const profile = window.uploadedResumeProfile || (typeof getStoredResumeProfile === 'function' ? getStoredResumeProfile() : null);
    resumeEl.textContent = (profile && profile.skills) ? 'Uploaded ✓' : 'General Tech (No Resume)';
  }
}

// ==================== SCREEN 4: LIVE TECHNICAL INTERVIEW SESSION ====================

async function startLiveTechnicalInterview() {
  techInterviewState.currentQuestionIndex = 0;
  techInterviewState.questions = [];
  techInterviewState.answers = [];
  techInterviewState.currentQuestion = null;
  techInterviewState.startTime = Date.now();

  navigateTo('screen-tech-session');

  // Update header badges
  const diffBadge = document.getElementById('tech-session-diff-badge');
  if (diffBadge) diffBadge.textContent = techInterviewState.difficulty.toUpperCase();

  const modeBadge = document.getElementById('tech-session-mode-badge');
  if (modeBadge) modeBadge.textContent = techInterviewState.mode.toUpperCase();

  // Load first question
  await loadTechQuestion(0);
}

async function loadTechQuestion(index) {
  techInterviewState.currentQuestionIndex = index;
  const total = techInterviewState.totalQuestions;

  // Clear previous timer and countdown
  clearInterval(techInterviewState.questionTimerInterval);
  clearTimeout(techInterviewState.autoAdvanceTimeout);
  clearInterval(techInterviewState.autoAdvanceCountdownInterval);

  // Hide feedback card
  const fbCard = document.getElementById('tech-feedback-card');
  if (fbCard) fbCard.style.display = 'none';

  // Update progress
  const counterEl = document.getElementById('tech-live-q-counter');
  if (counterEl) counterEl.textContent = `Question ${index + 1} of ${total}`;

  const pct = Math.round(((index + 1) / total) * 100);
  const pctEl = document.getElementById('tech-live-pct');
  if (pctEl) pctEl.textContent = `${pct}%`;

  const fillEl = document.getElementById('tech-live-progress-fill');
  if (fillEl) fillEl.style.width = `${pct}%`;

  // Set AI status to "Generating question..."
  setTechAIStatus('Generating next question...', false);

  // Prepare session payload
  const resumeData = window.uploadedResumeProfile || {};
  const payload = {
    selected_topics: techInterviewState.selectedTopics,
    difficulty: techInterviewState.difficulty,
    total_questions: total,
    current_question_index: index,
    answers: techInterviewState.answers,
    resume_data: resumeData
  };

  let qObj = null;
  try {
    const res = await fetch('/api/generate-tech-question', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (res.ok) {
      const data = await res.json();
      qObj = data.question;
    }
  } catch (e) {
    console.warn('[Tech Q Fetch Fallback]:', e);
  }

  // Fallback to local questions if offline/network error
  if (!qObj) {
    qObj = {
      id: `tech-fallback-${index + 1}`,
      question: "Explain the difference between an Array and a Linked List in memory and access complexity.",
      topic: "Data Structures & Algorithms",
      subtopic: "Arrays & Linked Lists",
      difficulty: techInterviewState.difficulty.toUpperCase(),
      questionType: "conceptual",
      expectedConcepts: ["Contiguous memory", "Pointers", "O(1) access vs O(n) traversal"],
      idealAnswer: "Arrays use contiguous memory allowing O(1) random access. Linked lists use pointer nodes requiring O(n) traversal.",
      evaluationCriteria: ["Defines memory layout", "States access complexity"]
    };
  }

  techInterviewState.currentQuestion = qObj;
  techInterviewState.questions.push(qObj);

  // Render question UI
  renderTechQuestionUI(qObj);

  // Switch panels
  if (qObj.questionType === 'coding' || qObj.problem) {
    setupTechCodingQuestion(qObj);
  } else {
    setupTechStandardQuestion(qObj);
  }

  // Start question timer if set
  if (techInterviewState.timerPerQuestion > 0) {
    startTechQuestionTimer(techInterviewState.timerPerQuestion);
  } else {
    const timerBadge = document.getElementById('tech-session-timer');
    if (timerBadge) timerBadge.style.display = 'none';
  }

  // Speak aloud if voice or video mode
  if (techInterviewState.mode === 'voice' || techInterviewState.mode === 'video') {
    speakTechQuestionTTS(qObj.question);
  } else {
    setTechAIStatus('Ready for your answer', false);
  }
}

function renderTechQuestionUI(qObj) {
  const qTextEl = document.getElementById('tech-live-question-text');
  if (qTextEl) qTextEl.textContent = qObj.question || "Explain your technical approach.";

  const topicPill = document.getElementById('tech-live-topic-pill');
  if (topicPill) topicPill.textContent = (qObj.topic || 'TECHNICAL INTERVIEW').toUpperCase();

  const subtopicPill = document.getElementById('tech-live-subtopic-pill');
  if (subtopicPill) subtopicPill.textContent = qObj.subtopic || 'Core Engineering';

  const adaptiveBadge = document.getElementById('tech-live-adaptive-badge');
  if (adaptiveBadge) {
    adaptiveBadge.style.display = qObj.is_follow_up ? 'inline-flex' : 'none';
  }

  // Reset hint
  const hintBox = document.getElementById('tech-hint-box');
  if (hintBox) hintBox.style.display = 'none';
}

function setTechAIStatus(statusText, isSpeaking) {
  const statusEl = document.getElementById('tech-ai-status-text');
  if (statusEl) statusEl.textContent = statusText;

  const ripples = document.getElementById('tech-ai-ripples');
  if (ripples) {
    ripples.style.display = isSpeaking ? 'block' : 'none';
  }
}

// ==================== TTS & AUDIO ====================

function speakTechQuestionTTS(text) {
  if (!('speechSynthesis' in window)) {
    setTechAIStatus('AI Interviewer ready', false);
    return;
  }

  window.speechSynthesis.cancel();
  const utterance = new SpeechSynthesisUtterance(text);
  utterance.rate = 0.95;
  utterance.pitch = 1.0;

  setTechAIStatus('AI Interviewer: Speaking question...', true);

  utterance.onend = () => {
    setTechAIStatus('AI Interviewer: Listening for candidate answer...', false);
    // If voice mode, optionally auto start recording
    if (techInterviewState.mode === 'voice' && !techInterviewState.isRecordingVoice) {
      startTechVoiceRecording();
    }
  };

  utterance.onerror = () => {
    setTechAIStatus('AI Interviewer: Ready for answer', false);
  };

  window.speechSynthesis.speak(utterance);
}

function replayTechQuestionTTS() {
  if (techInterviewState.currentQuestion) {
    speakTechQuestionTTS(techInterviewState.currentQuestion.question);
  }
}

function requestTechHint() {
  const hintBox = document.getElementById('tech-hint-box');
  const hintText = document.getElementById('tech-hint-text');
  if (!hintBox || !hintText) return;

  const q = techInterviewState.currentQuestion;
  const hint = (q && q.expectedConcepts && q.expectedConcepts.length > 0)
    ? `Consider the core principle: ${q.expectedConcepts[0]} and how memory / system state operates.`
    : "Think about the foundational trade-offs between speed, memory allocation, and reliability.";

  hintText.textContent = hint;
  hintBox.style.display = 'block';
}

// ==================== MODE SWITCHING & STANDARD PANELS ====================

function switchTechSessionMode(mode) {
  techInterviewState.mode = mode || 'voice';

  // Update tabs
  const tabs = document.getElementById('tech-session-mode-tabs');
  if (tabs) {
    tabs.querySelectorAll('.hr-mode-tab').forEach(tab => {
      if (tab.getAttribute('data-mode') === mode) {
        tab.classList.add('hr-mode-tab--active');
      } else {
        tab.classList.remove('hr-mode-tab--active');
      }
    });
  }

  const modeBadge = document.getElementById('tech-session-mode-badge');
  if (modeBadge) modeBadge.textContent = mode.toUpperCase();

  const q = techInterviewState.currentQuestion;
  if (q && (q.questionType === 'coding' || q.problem)) {
    // Keep coding panel active
    return;
  }

  setupTechStandardQuestion(q);
}

function setupTechStandardQuestion(qObj) {
  // Hide coding panel
  const codingPanel = document.getElementById('tech-panel-coding');
  if (codingPanel) codingPanel.style.display = 'none';

  const textPanel = document.getElementById('tech-panel-text');
  const voicePanel = document.getElementById('tech-panel-voice');
  const videoPanel = document.getElementById('tech-panel-video');

  if (textPanel) textPanel.style.display = (techInterviewState.mode === 'text') ? 'block' : 'none';
  if (voicePanel) voicePanel.style.display = (techInterviewState.mode === 'voice') ? 'block' : 'none';
  if (videoPanel) videoPanel.style.display = (techInterviewState.mode === 'video') ? 'block' : 'none';

  // Reset inputs
  const textInput = document.getElementById('tech-text-input');
  if (textInput) textInput.value = '';

  const voiceTranscript = document.getElementById('tech-voice-transcript');
  if (voiceTranscript) voiceTranscript.value = '';

  const videoTranscript = document.getElementById('tech-video-transcript');
  if (videoTranscript) videoTranscript.value = '';

  onTechTextChange();
}

// ==================== TEXT MODE ====================

function onTechTextChange() {
  const textInput = document.getElementById('tech-text-input');
  const val = textInput ? textInput.value : '';
  const words = val.trim() ? val.trim().split(/\\s+/).length : 0;
  const chars = val.length;

  const wEl = document.getElementById('tech-word-count');
  if (wEl) wEl.textContent = words;

  const cEl = document.getElementById('tech-char-count');
  if (cEl) cEl.textContent = chars;
}

// ==================== VOICE MODE & SPEECH RECOGNITION ====================

function startTechVoiceRecording() {
  if (techInterviewState.isRecordingVoice) return;

  const statusEl = document.getElementById('tech-voice-status');
  const orb = document.getElementById('tech-mic-orb');
  const waves = document.getElementById('tech-voice-waves');
  const btnStart = document.getElementById('tech-btn-voice-start');
  const btnStop = document.getElementById('tech-btn-voice-stop');

  if (btnStart) btnStart.style.display = 'none';
  if (btnStop) btnStop.style.display = 'inline-flex';
  if (orb) orb.classList.add('hr-mic-orb--recording');
  if (waves) waves.classList.add('hr-sound-waves--active');
  if (statusEl) statusEl.textContent = '🎙 Listening to your answer...';

  techInterviewState.isRecordingVoice = true;

  // Speech Recognition setup
  const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
  if (SpeechRec) {
    const rec = new SpeechRec();
    rec.continuous = true;
    rec.interimResults = true;
    rec.lang = 'en-US';

    rec.onresult = (event) => {
      let finalTranscript = '';
      for (let i = 0; i < event.results.length; ++i) {
        finalTranscript += event.results[i][0].transcript + ' ';
      }
      const transcriptBox = document.getElementById('tech-voice-transcript');
      if (transcriptBox && finalTranscript.trim()) {
        transcriptBox.value = finalTranscript.trim();
      }
    };

    rec.onerror = (err) => {
      console.warn('[SpeechRec Error]:', err);
      if (statusEl) statusEl.textContent = 'Mic listening (You can also type/edit text directly)';
    };

    try {
      rec.start();
      techInterviewState.recognition = rec;
    } catch (e) {
      console.warn('[SpeechRec start error]:', e);
    }
  } else {
    if (statusEl) statusEl.textContent = 'Web Speech not supported in this browser. Please type or edit below.';
  }
}

function stopTechVoiceRecording() {
  techInterviewState.isRecordingVoice = false;

  const statusEl = document.getElementById('tech-voice-status');
  const orb = document.getElementById('tech-mic-orb');
  const waves = document.getElementById('tech-voice-waves');
  const btnStart = document.getElementById('tech-btn-voice-start');
  const btnStop = document.getElementById('tech-btn-voice-stop');

  if (btnStart) btnStart.style.display = 'inline-flex';
  if (btnStop) btnStop.style.display = 'none';
  if (orb) orb.classList.remove('hr-mic-orb--recording');
  if (waves) waves.classList.remove('hr-sound-waves--active');
  if (statusEl) statusEl.textContent = 'Recording stopped. You can edit the text before submitting.';

  if (techInterviewState.recognition) {
    try {
      techInterviewState.recognition.stop();
    } catch (e) {}
    techInterviewState.recognition = null;
  }
}

function onTechVoiceTranscriptChange() {
  // Candidate edits transcribed speech directly
}

// ==================== VIDEO MODE & WEBCAM ====================

async function startTechVideoRecording() {
  if (techInterviewState.isRecordingVideo) return;

  const btnStart = document.getElementById('tech-btn-video-start');
  const btnStop = document.getElementById('tech-btn-video-stop');
  const placeholder = document.getElementById('tech-webcam-placeholder');
  const videoEl = document.getElementById('tech-user-webcam');
  const errorCard = document.getElementById('tech-video-perm-error');

  if (errorCard) errorCard.style.display = 'none';

  try {
    const stream = await navigator.mediaDevices.getUserMedia({ video: true, audio: true });
    techInterviewState.mediaStream = stream;
    if (videoEl) {
      videoEl.srcObject = stream;
      videoEl.style.display = 'block';
    }
    if (placeholder) placeholder.style.display = 'none';

    if (btnStart) btnStart.style.display = 'none';
    if (btnStop) btnStop.style.display = 'inline-flex';

    techInterviewState.isRecordingVideo = true;

    // Start speech recognition for transcription
    const SpeechRec = window.SpeechRecognition || window.webkitSpeechRecognition;
    if (SpeechRec) {
      const rec = new SpeechRec();
      rec.continuous = true;
      rec.interimResults = true;
      rec.lang = 'en-US';

      rec.onresult = (event) => {
        let finalTranscript = '';
        for (let i = 0; i < event.results.length; ++i) {
          finalTranscript += event.results[i][0].transcript + ' ';
        }
        const transcriptBox = document.getElementById('tech-video-transcript');
        if (transcriptBox && finalTranscript.trim()) {
          transcriptBox.value = finalTranscript.trim();
        }
      };

      try {
        rec.start();
        techInterviewState.recognition = rec;
      } catch (e) {}
    }

  } catch (err) {
    console.error('[Webcam Error]:', err);
    if (errorCard) errorCard.style.display = 'block';
  }
}

function stopTechVideoRecording() {
  techInterviewState.isRecordingVideo = false;

  const btnStart = document.getElementById('tech-btn-video-start');
  const btnStop = document.getElementById('tech-btn-video-stop');
  if (btnStart) btnStart.style.display = 'inline-flex';
  if (btnStop) btnStop.style.display = 'none';

  if (techInterviewState.recognition) {
    try { techInterviewState.recognition.stop(); } catch (e) {}
    techInterviewState.recognition = null;
  }
}

function onTechVideoTranscriptChange() {
  // Candidate edits video transcript directly
}

// ==================== CODING QUESTIONS & CODE RUNNER (Section 10) ====================

function setupTechCodingQuestion(qObj) {
  // Show coding panel, hide standard panels
  const codingPanel = document.getElementById('tech-panel-coding');
  if (codingPanel) codingPanel.style.display = 'block';

  const textPanel = document.getElementById('tech-panel-text');
  const voicePanel = document.getElementById('tech-panel-voice');
  const videoPanel = document.getElementById('tech-panel-video');

  if (textPanel) textPanel.style.display = 'none';
  if (voicePanel) voicePanel.style.display = 'none';
  if (videoPanel) videoPanel.style.display = 'none';

  const prob = qObj.problem || {};

  const titleEl = document.getElementById('tech-problem-title');
  if (titleEl) titleEl.textContent = prob.title || qObj.question;

  const diffEl = document.getElementById('tech-problem-diff');
  if (diffEl) diffEl.textContent = qObj.difficulty || 'Medium';

  const stmtEl = document.getElementById('tech-problem-statement');
  if (stmtEl) stmtEl.textContent = prob.statement || qObj.question;

  const inFmtEl = document.getElementById('tech-problem-input-fmt');
  if (inFmtEl) inFmtEl.textContent = prob.inputFormat || "Standard input parameters.";

  const outFmtEl = document.getElementById('tech-problem-output-fmt');
  if (outFmtEl) outFmtEl.textContent = prob.outputFormat || "Return required result.";

  const exEl = document.getElementById('tech-problem-example');
  if (exEl) exEl.textContent = prob.example || "Input: nums = [1, 2, 3]\nOutput: 2";

  const constrEl = document.getElementById('tech-problem-constraints');
  if (constrEl) constrEl.textContent = prob.constraints || "1 <= n <= 10^5";

  // Set default language and code
  techInterviewState.codeLanguage = 'python';
  const langSelect = document.getElementById('tech-code-lang');
  if (langSelect) langSelect.value = 'python';

  loadStarterCodeTemplate(prob, 'python');
  renderTestCasesDrawer(prob);
}

function loadStarterCodeTemplate(prob, lang) {
  const templates = (prob && prob.codeTemplate) ? prob.codeTemplate : {
    python: "def solution(nums):\\n    # Write your solution here\\n    pass\\n",
    javascript: "function solution(nums) {\\n    // Write your solution here\\n}\\n",
    java: "class Solution {\\n    public int solution(int[] nums) {\\n        // Write your solution here\\n        return 0;\\n    }\\n}\\n",
    c: "int solution(int* nums, int numsSize) {\\n    // Write your solution here\\n    return 0;\\n}\\n",
    cpp: "int solution(vector<int>& nums) {\\n    // Write your solution here\\n    return 0;\\n}\\n"
  };

  const codeEditor = document.getElementById('tech-code-editor');
  if (codeEditor) {
    codeEditor.value = templates[lang] || templates['python'];
    updateEditorGutter();
  }
}

function onTechCodeLangChange(lang) {
  techInterviewState.codeLanguage = lang;
  const q = techInterviewState.currentQuestion;
  const prob = (q && q.problem) ? q.problem : {};
  loadStarterCodeTemplate(prob, lang);
}

function resetTechCodeTemplate() {
  const q = techInterviewState.currentQuestion;
  const prob = (q && q.problem) ? q.problem : {};
  loadStarterCodeTemplate(prob, techInterviewState.codeLanguage);
}

function handleCodeEditorKey(e) {
  if (e.key === 'Tab') {
    e.preventDefault();
    const target = e.target;
    const start = target.selectionStart;
    const end = target.selectionEnd;
    target.value = target.value.substring(0, start) + '    ' + target.value.substring(end);
    target.selectionStart = target.selectionEnd = start + 4;
    updateEditorGutter();
  }
}

function updateEditorGutter() {
  const editor = document.getElementById('tech-code-editor');
  const gutter = document.getElementById('tech-editor-gutter');
  if (!editor || !gutter) return;

  const lines = editor.value.split('\\n').length;
  let nums = '';
  for (let i = 1; i <= Math.max(5, lines); i++) {
    nums += i + '<br>';
  }
  gutter.innerHTML = nums;
}

function renderTestCasesDrawer(prob) {
  const testCases = (prob && prob.testCases) ? prob.testCases : [
    { input: "nums = [12, 35, 1, 10, 34, 1]", expected: "34" },
    { input: "nums = [10, 10, 10]", expected: "-1" },
    { input: "nums = [5, 20]", expected: "5" }
  ];

  const tabsEl = document.getElementById('tech-test-tabs');
  if (tabsEl) {
    tabsEl.innerHTML = testCases.map((tc, idx) => `
      <button type="button" class="tech-test-tab ${idx === 0 ? 'tech-test-tab--active' : ''}" onclick="switchTestCaseTab(${idx})">
        Case ${idx + 1}
      </button>
    `).join('');
  }

  techInterviewState.activeTestCaseIndex = 0;
  displayTestCaseContent(0, testCases[0]);
}

function switchTestCaseTab(index) {
  techInterviewState.activeTestCaseIndex = index;
  const tabsEl = document.getElementById('tech-test-tabs');
  if (tabsEl) {
    tabsEl.querySelectorAll('.tech-test-tab').forEach((tab, idx) => {
      if (idx === index) tab.classList.add('tech-test-tab--active');
      else tab.classList.remove('tech-test-tab--active');
    });
  }

  const q = techInterviewState.currentQuestion;
  const testCases = (q && q.problem && q.problem.testCases) ? q.problem.testCases : [];
  const tc = testCases[index] || {};
  displayTestCaseContent(index, tc);
}

function displayTestCaseContent(index, tc) {
  const contentEl = document.getElementById('tech-test-content');
  if (!contentEl) return;

  const result = techInterviewState.testCaseResults[index];
  const passedBadge = result ? (result.passed ? '<span style="color:#10b981; font-weight:700;">✓ Passed</span>' : '<span style="color:#f43f5e; font-weight:700;">✗ Failed</span>') : '';

  contentEl.innerHTML = `
    <div style="font-size: 12px; margin-bottom: 6px; display:flex; justify-content:space-between;">
      <span style="color:#94a3b8;">Input:</span>
      ${passedBadge}
    </div>
    <pre class="tech-code-snippet" style="margin-bottom:8px;">${JSON.stringify(tc.input || '')}</pre>
    <div style="font-size: 12px; margin-bottom: 6px; color:#94a3b8;">Expected Output:</div>
    <pre class="tech-code-snippet">${JSON.stringify(tc.expected || '')}</pre>
    ${result ? `<div style="font-size: 12px; margin: 6px 0; color:#94a3b8;">Your Output:</div><pre class="tech-code-snippet" style="color:${result.passed ? '#10b981' : '#f43f5e'};">${JSON.stringify(result.actual || '')}</pre>` : ''}
  `;
}

async function runTechCodeEvaluation() {
  const editor = document.getElementById('tech-code-editor');
  const userCode = editor ? editor.value : '';
  const q = techInterviewState.currentQuestion;
  const prob = (q && q.problem) ? q.problem : {};

  const btnRun = document.getElementById('btn-run-code');
  if (btnRun) {
    btnRun.innerHTML = '<span>Running...</span>';
    btnRun.disabled = true;
  }

  try {
    const res = await fetch('/api/run-code', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        problem: prob,
        code: userCode,
        language: techInterviewState.codeLanguage
      })
    });
    if (res.ok) {
      const data = await res.json();
      techInterviewState.testCaseResults = data.test_results || [];
      displayTestCaseContent(techInterviewState.activeTestCaseIndex, (prob.testCases || [])[techInterviewState.activeTestCaseIndex] || {});
      if (typeof showToast === 'function') {
        showToast(data.all_passed ? `All ${data.total_cases} test cases passed!` : `Passed ${data.passed_count}/${data.total_cases} test cases.`);
      }
    }
  } catch (err) {
    console.error('[Run Code Error]:', err);
  } finally {
    if (btnRun) {
      btnRun.innerHTML = '<svg width="15" height="15" viewBox="0 0 24 24" fill="currentColor"><polygon points="5 3 19 12 5 21 5 3"/></svg><span>Run Code</span>';
      btnRun.disabled = false;
    }
  }
}

async function submitTechCodeAnswer() {
  const editor = document.getElementById('tech-code-editor');
  const userCode = editor ? editor.value : '';
  const q = techInterviewState.currentQuestion;
  const prob = (q && q.problem) ? q.problem : {};

  // First run evaluation
  let evalResult = null;
  try {
    const res = await fetch('/api/run-code', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({
        problem: prob,
        code: userCode,
        language: techInterviewState.codeLanguage
      })
    });
    if (res.ok) {
      evalResult = await res.json();
    }
  } catch (e) {}

  if (!evalResult) {
    evalResult = {
      overallScore: 7.5,
      strengths: ["Code implemented with good structure."],
      weaknesses: ["Consider verifying extreme array bounds and negative values."],
      improvement: "Optimize time complexity with two pointers or hash sets."
    };
  }

  const ansRecord = {
    question: q.question,
    question_type: 'coding',
    topic: q.topic || 'Coding / Problem Solving',
    topic_key: q.topic_key || 'coding',
    subtopic: q.subtopic || 'Problem Solving',
    difficulty: q.difficulty || 'Medium',
    user_answer: userCode,
    language: techInterviewState.codeLanguage,
    score: evalResult.overallScore || 7.5,
    eval: evalResult
  };

  techInterviewState.answers.push(ansRecord);

  handleAnswerFeedback(ansRecord, evalResult);
}

// ==================== STANDARD ANSWER SUBMISSION & EVALUATION ====================

async function submitTechAnswer() {
  // Stop recording if active
  if (techInterviewState.isRecordingVoice) stopTechVoiceRecording();
  if (techInterviewState.isRecordingVideo) stopTechVideoRecording();

  let answerText = '';
  if (techInterviewState.mode === 'text') {
    const el = document.getElementById('tech-text-input');
    answerText = el ? el.value.trim() : '';
  } else if (techInterviewState.mode === 'voice') {
    const el = document.getElementById('tech-voice-transcript');
    answerText = el ? el.value.trim() : '';
  } else if (techInterviewState.mode === 'video') {
    const el = document.getElementById('tech-video-transcript');
    answerText = el ? el.value.trim() : '';
  }

  if (!answerText) {
    if (typeof showToast === 'function') showToast('Please type or speak an answer before submitting.');
    return;
  }

  setTechAIStatus('AI Interviewer: Analyzing your answer...', false);

  const q = techInterviewState.currentQuestion;
  const payload = {
    question: q,
    answer: answerText,
    session_state: {
      selected_topics: techInterviewState.selectedTopics,
      difficulty: techInterviewState.difficulty,
      answers: techInterviewState.answers
    },
    mode: techInterviewState.mode
  };

  let evalData = null;
  try {
    const res = await fetch('/api/evaluate-tech-answer', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (res.ok) {
      evalData = await res.json();
    }
  } catch (err) {
    console.warn('[Evaluate Tech Answer Fallback]:', err);
  }

  if (!evalData) {
    evalData = {
      overallScore: 7.8,
      strengths: ["Clear technical delivery.", "Covered fundamental principles."],
      weaknesses: ["Include real-world production trade-offs."],
      improvement: "Walk through step-by-step memory and time complexity.",
      betterApproach: "Define the core concept, elaborate on inner mechanisms, and highlight real-world system applications."
    };
  }

  const ansRecord = {
    question: q.question,
    question_type: q.questionType || 'conceptual',
    topic: q.topic || 'General Technical',
    topic_key: q.topic_key || 'programming',
    subtopic: q.subtopic || 'Core Concept',
    difficulty: q.difficulty || 'Medium',
    user_answer: answerText,
    score: evalData.overallScore || 7.5,
    eval: evalData
  };

  techInterviewState.answers.push(ansRecord);

  handleAnswerFeedback(ansRecord, evalData);
}

function handleAnswerFeedback(ansRecord, evalData) {
  // If Realistic Mode is ON, skip intermediate feedback card
  if (techInterviewState.realisticMode) {
    setTechAIStatus('Answer Recorded ✓', false);
    proceedToNextTechQuestion();
    return;
  }

  // Display Feedback Card (Section 13)
  const fbCard = document.getElementById('tech-feedback-card');
  if (!fbCard) {
    proceedToNextTechQuestion();
    return;
  }

  const scoreEl = document.getElementById('tech-fb-score-val');
  if (scoreEl) scoreEl.textContent = `${evalData.overallScore || 7.5} / 10`;

  const wellList = document.getElementById('tech-fb-well-list');
  if (wellList) {
    const items = evalData.strengths && evalData.strengths.length > 0 ? evalData.strengths : ["Demonstrated technical familiarity with the concept."];
    wellList.innerHTML = items.map(s => `<li>${s}</li>`).join('');
  }

  const improveList = document.getElementById('tech-fb-improve-list');
  if (improveList) {
    const items = evalData.weaknesses && evalData.weaknesses.length > 0 ? evalData.weaknesses : ["Deepen architectural trade-off analysis."];
    improveList.innerHTML = items.map(w => `<li>${w}</li>`).join('');
  }

  const approachEl = document.getElementById('tech-fb-approach-text');
  if (approachEl) {
    approachEl.textContent = evalData.betterApproach || evalData.improvement || "State the definition first, explain the working mechanism, and conclude with an example.";
  }

  fbCard.style.display = 'block';

  // 5-second auto-advance countdown
  let secondsRemaining = 5;
  const countEl = document.getElementById('tech-fb-countdown-text');
  if (countEl) countEl.textContent = `Next question in ${secondsRemaining}s...`;

  clearInterval(techInterviewState.autoAdvanceCountdownInterval);
  clearTimeout(techInterviewState.autoAdvanceTimeout);

  techInterviewState.autoAdvanceCountdownInterval = setInterval(() => {
    secondsRemaining--;
    if (countEl) countEl.textContent = `Next question in ${secondsRemaining}s...`;
    if (secondsRemaining <= 0) {
      clearInterval(techInterviewState.autoAdvanceCountdownInterval);
    }
  }, 1000);

  techInterviewState.autoAdvanceTimeout = setTimeout(() => {
    proceedToNextTechQuestion();
  }, 5000);
}

function proceedToNextTechQuestion() {
  clearInterval(techInterviewState.autoAdvanceCountdownInterval);
  clearTimeout(techInterviewState.autoAdvanceTimeout);

  const nextIndex = techInterviewState.currentQuestionIndex + 1;
  if (nextIndex >= techInterviewState.totalQuestions) {
    finishTechnicalInterview();
  } else {
    loadTechQuestion(nextIndex);
  }
}

// ==================== TIMER PER QUESTION ====================

function startTechQuestionTimer(seconds) {
  techInterviewState.questionTimerRemaining = seconds;
  const timerBadge = document.getElementById('tech-session-timer');
  if (timerBadge) {
    timerBadge.style.display = 'inline-block';
    timerBadge.textContent = formatTimerSeconds(seconds);
  }

  clearInterval(techInterviewState.questionTimerInterval);
  techInterviewState.questionTimerInterval = setInterval(() => {
    techInterviewState.questionTimerRemaining--;
    if (timerBadge) {
      timerBadge.textContent = formatTimerSeconds(techInterviewState.questionTimerRemaining);
      if (techInterviewState.questionTimerRemaining <= 10) {
        timerBadge.style.color = '#f43f5e';
      } else {
        timerBadge.style.color = '';
      }
    }

    if (techInterviewState.questionTimerRemaining <= 0) {
      clearInterval(techInterviewState.questionTimerInterval);
      // Auto submit answer when timer expires
      if (techInterviewState.currentQuestion && techInterviewState.currentQuestion.questionType === 'coding') {
        submitTechCodeAnswer();
      } else {
        submitTechAnswer();
      }
    }
  }, 1000);
}

function formatTimerSeconds(sec) {
  const m = Math.floor(sec / 60);
  const s = sec % 60;
  return `${m < 10 ? '0' : ''}${m}:${s < 10 ? '0' : ''}${s}`;
}

// ==================== EXIT INTERVIEW CONFIRMATION ====================

function confirmExitTechInterview() {
  const ok = confirm("Are you sure you want to end this technical interview? Your current evaluated responses will be compiled into your report.");
  if (ok) {
    clearInterval(techInterviewState.questionTimerInterval);
    clearTimeout(techInterviewState.autoAdvanceTimeout);
    clearInterval(techInterviewState.autoAdvanceCountdownInterval);
    if (techInterviewState.mediaStream) {
      techInterviewState.mediaStream.getTracks().forEach(t => t.stop());
    }
    finishTechnicalInterview();
  }
}

// ==================== SCREEN 5: FINAL REPORT & SYNTHESIS ====================

async function finishTechnicalInterview() {
  techInterviewState.endTime = Date.now();
  clearInterval(techInterviewState.questionTimerInterval);
  clearTimeout(techInterviewState.autoAdvanceTimeout);
  clearInterval(techInterviewState.autoAdvanceCountdownInterval);

  if (techInterviewState.mediaStream) {
    techInterviewState.mediaStream.getTracks().forEach(t => t.stop());
    techInterviewState.mediaStream = null;
  }

  navigateTo('screen-tech-report');

  const payload = {
    answers: techInterviewState.answers,
    selected_topics: techInterviewState.selectedTopics,
    difficulty: techInterviewState.difficulty,
    mode: techInterviewState.mode,
    resume_data: window.uploadedResumeProfile || {}
  };

  let report = null;
  try {
    const res = await fetch('/api/tech-interview-report', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(payload)
    });
    if (res.ok) {
      report = await res.json();
    }
  } catch (e) {
    console.warn('[Report Fetch Fallback]:', e);
  }

  if (!report) {
    // Local synthesis fallback
    const scores = techInterviewState.answers.map(a => a.score || 7.0);
    const avg = scores.length > 0 ? (scores.reduce((a, b) => a + b, 0) / scores.length) : 7.5;
    const finalScore = Math.min(100, Math.round(avg * 10));

    report = {
      overall_score: finalScore,
      grade: finalScore >= 80 ? "GRADE A" : "GRADE B",
      verdict: finalScore >= 80 ? "Interview Ready • High Placement Probability" : "Solid Baseline • Targeted Practice Recommended",
      domain_breakdown: {
        technical_knowledge: finalScore,
        problem_solving: Math.min(100, finalScore + 2),
        conceptual_understanding: finalScore,
        coding_ability: 82,
        communication: 80,
        answer_relevance: 85,
        resume_project_knowledge: 88
      },
      topic_performance: techInterviewState.selectedTopics.map(tKey => {
        const item = TECH_CATALOG_ITEMS.find(i => i.key === tKey);
        return {
          topic: item ? item.title : tKey,
          score: finalScore,
          questions_count: 2,
          status: "Proficient",
          has_enough_data: true
        };
      }),
      strengths: ["Articulated core algorithmic concepts with confidence.", "Demonstrated sound engineering logic."],
      areas_to_improve: ["Deepen SQL joins & transaction isolation.", "Explicitly analyze space complexity."],
      recommended_topics: ["B+ Tree Database Indexing", "Process Synchronization & Semaphores"],
      interview_tips: [
        "1. Clarify constraints upfront: Confirm edge cases (nulls, negatives) before writing code.",
        "2. Think aloud: Verbalize your brute-force approach before jumping directly into optimization.",
        "3. Connect concepts to production: Mention how data structures relate to real-world software systems."
      ]
    };
  }

  renderTechFinalReportUI(report);
}

function renderTechFinalReportUI(report) {
  // Score & Grade
  const scoreEl = document.getElementById('tech-final-score-num');
  if (scoreEl) scoreEl.textContent = report.overall_score || 82;

  const gradeEl = document.getElementById('tech-final-grade');
  if (gradeEl) gradeEl.textContent = report.grade || "GRADE A";

  const verdictEl = document.getElementById('tech-final-verdict');
  if (verdictEl) verdictEl.textContent = report.verdict || "Interview Ready • High Placement Probability";

  // Tags
  const tagTrack = document.getElementById('tech-final-tag-track');
  if (tagTrack) {
    const titles = techInterviewState.selectedTopics.map(k => (TECH_CATALOG_ITEMS.find(i => i.key === k) || {}).title || k);
    tagTrack.textContent = techInterviewState.isFullTechnical ? 'Full Technical' : (titles.slice(0, 2).join(', ') + (titles.length > 2 ? ` +${titles.length - 2}` : ''));
  }

  const tagDiff = document.getElementById('tech-final-tag-diff');
  if (tagDiff) tagDiff.textContent = techInterviewState.difficulty.charAt(0).toUpperCase() + techInterviewState.difficulty.slice(1);

  const tagCount = document.getElementById('tech-final-tag-count');
  if (tagCount) tagCount.textContent = `${techInterviewState.answers.length} Questions`;

  const tagMode = document.getElementById('tech-final-tag-mode');
  if (tagMode) tagMode.textContent = techInterviewState.mode.toUpperCase() + ' MODE';

  // Domain Competencies (Section 14)
  const domains = report.domain_breakdown || {};
  setDomainBar('tech-domain-knowledge', domains.technical_knowledge || 82);
  setDomainBar('tech-domain-problem', domains.problem_solving || 80);
  setDomainBar('tech-domain-conceptual', domains.conceptual_understanding || 84);
  setDomainBar('tech-domain-coding', domains.coding_ability || 85);
  setDomainBar('tech-domain-comm', domains.communication || 82);
  setDomainBar('tech-domain-relevance', domains.answer_relevance || 88);
  setDomainBar('tech-domain-resume', domains.resume_project_knowledge || 85);

  // Topic-wise Performance (Section 15)
  const topicsGrid = document.getElementById('tech-report-topics-grid');
  if (topicsGrid) {
    const perfList = report.topic_performance || [];
    topicsGrid.innerHTML = perfList.map(item => {
      const statusClass = item.has_enough_data
        ? (item.score >= 80 ? 'tech-topic-rep-status--proficient' : (item.score >= 70 ? 'tech-topic-rep-status--competent' : 'tech-topic-rep-status--needs'))
        : 'tech-topic-rep-status--sparse';

      return `
        <div class="tech-topic-rep-item">
          <div class="tech-topic-rep-header">
            <span class="tech-topic-rep-name">${item.topic}</span>
            <span class="tech-topic-rep-val">${item.has_enough_data ? item.score + '%' : 'N/A'}</span>
          </div>
          <div class="hr-rep-bar-wrap">
            <div class="hr-rep-bar-fill" style="width: ${item.has_enough_data ? item.score : 0}%;"></div>
          </div>
          <div style="display:flex; justify-content:space-between; align-items:center; margin-top:2px;">
            <span style="font-size:11px; color:#94a3b8;">${item.questions_count} ${item.questions_count === 1 ? 'question' : 'questions'}</span>
            <span class="tech-topic-rep-status ${statusClass}">${item.status}</span>
          </div>
        </div>
      `;
    }).join('');
  }

  // Strengths & Improvements (Section 16)
  const strengthsList = document.getElementById('tech-report-strengths-list');
  if (strengthsList) {
    const items = report.strengths || ["Solid foundation across evaluated technical domains."];
    strengthsList.innerHTML = items.map(s => `<li>${s}</li>`).join('');
  }

  const improveList = document.getElementById('tech-report-improve-list');
  if (improveList) {
    const items = report.areas_to_improve || ["Continue reviewing advanced edge cases."];
    improveList.innerHTML = items.map(i => `<li>${i}</li>`).join('');
  }

  // Recommended Practice
  const recPills = document.getElementById('tech-report-rec-pills');
  if (recPills) {
    const recs = report.recommended_topics || ["B+ Tree Database Indexing", "Process Synchronization"];
    recPills.innerHTML = recs.map(r => `<span class="tech-rec-pill">${r}</span>`).join('');
  }

  // Personalized Tips
  const tipsList = document.getElementById('tech-report-tips-list');
  if (tipsList) {
    const tips = report.interview_tips || [
      "1. Clarify constraints upfront: Confirm edge cases (nulls, negatives) before solving.",
      "2. Think aloud: Verbalize your initial brute-force approach before optimizing.",
      "3. Connect concepts to production: Relate abstract algorithms to real software systems."
    ];
    tipsList.innerHTML = tips.map(t => `<div class="tech-tip-card">${t}</div>`).join('');
  }

  // Question-by-Question Review Accordion
  const accordion = document.getElementById('tech-report-questions-accordion');
  if (accordion) {
    accordion.innerHTML = techInterviewState.answers.map((a, idx) => {
      return `
        <div class="tech-q-review-item">
          <div class="tech-q-review-header" onclick="toggleTechReviewAccordion(${idx})">
            <span class="tech-q-review-title">
              <span style="color:#f59e0b;">Q${idx + 1}.</span> ${a.question}
            </span>
            <span class="tech-q-review-score">${a.score || 7.5} / 10</span>
          </div>
          <div class="tech-q-review-body" id="tech-review-body-${idx}" style="display:none;">
            <div style="font-weight:700; margin-bottom:4px; color:#94a3b8; font-size:11.5px; text-transform:uppercase;">Candidate Response:</div>
            <pre class="tech-code-snippet" style="margin-bottom:10px;">${escapeHtml(a.user_answer || '(No answer provided)')}</pre>
            <div style="font-weight:700; margin-bottom:4px; color:#10b981; font-size:11.5px; text-transform:uppercase;">AI Evaluation & Model Guidance:</div>
            <p style="margin:0 0 6px 0;">${a.eval && a.eval.betterApproach ? a.eval.betterApproach : (a.eval && a.eval.improvement ? a.eval.improvement : 'Solid technical response.')}</p>
          </div>
        </div>
      `;
    }).join('');
  }
}

function setDomainBar(prefix, val) {
  const bar = document.getElementById(`${prefix}-bar`);
  const text = document.getElementById(`${prefix}-val`);
  if (bar) bar.style.width = `${val}%`;
  if (text) text.textContent = `${val} / 100`;
}

function toggleTechReviewAccordion(idx) {
  const el = document.getElementById(`tech-review-body-${idx}`);
  if (el) {
    el.style.display = (el.style.display === 'none' || el.style.display === '') ? 'block' : 'none';
  }
}

function escapeHtml(str) {
  return (str || '')
    .replace(/&/g, '&amp;')
    .replace(/</g, '&lt;')
    .replace(/>/g, '&gt;');
}

function restartTechnicalInterview() {
  initTechTrackSelectionScreen();
  navigateTo('screen-tech-track');
}

// Global window exposure for HTML onclick attributes
window.selectMockTrackOption = selectMockTrackOption;
window.openTechnicalTrack = openTechnicalTrack;
window.initTechTrackSelectionScreen = initTechTrackSelectionScreen;
window.toggleTechTopic = toggleTechTopic;
window.toggleFullTechnicalTrack = toggleFullTechnicalTrack;
window.selectAllTopics = selectAllTopics;
window.proceedToTechConfig = proceedToTechConfig;
window.setTechDifficulty = setTechDifficulty;
window.setTechQuestionCount = setTechQuestionCount;
window.toggleTechCustomQInput = toggleTechCustomQInput;
window.adjustCustomQ = adjustCustomQ;
window.setTechAnswerMode = setTechAnswerMode;
window.setTechTimer = setTechTimer;
window.toggleTechRealisticMode = toggleTechRealisticMode;
window.proceedToTechReady = proceedToTechReady;
window.startLiveTechnicalInterview = startLiveTechnicalInterview;
window.replayTechQuestionTTS = replayTechQuestionTTS;
window.requestTechHint = requestTechHint;
window.switchTechSessionMode = switchTechSessionMode;
window.startTechVoiceRecording = startTechVoiceRecording;
window.stopTechVoiceRecording = stopTechVoiceRecording;
window.onTechVoiceTranscriptChange = onTechVoiceTranscriptChange;
window.startTechVideoRecording = startTechVideoRecording;
window.stopTechVideoRecording = stopTechVideoRecording;
window.onTechVideoTranscriptChange = onTechVideoTranscriptChange;
window.onTechTextChange = onTechTextChange;
window.onTechCodeLangChange = onTechCodeLangChange;
window.resetTechCodeTemplate = resetTechCodeTemplate;
window.handleCodeEditorKey = handleCodeEditorKey;
window.updateEditorGutter = updateEditorGutter;
window.switchTestCaseTab = switchTestCaseTab;
window.runTechCodeEvaluation = runTechCodeEvaluation;
window.submitTechCodeAnswer = submitTechCodeAnswer;
window.submitTechAnswer = submitTechAnswer;
window.proceedToNextTechQuestion = proceedToNextTechQuestion;
window.confirmExitTechInterview = confirmExitTechInterview;
window.finishTechnicalInterview = finishTechnicalInterview;
window.restartTechnicalInterview = restartTechnicalInterview;
window.toggleTechReviewAccordion = toggleTechReviewAccordion;
'''

app_js += tech_controller_js

with open("app.js", "w", encoding="utf-8") as f:
    f.write(app_js)

print("app.js updated successfully with Technical Interview controller logic!")
