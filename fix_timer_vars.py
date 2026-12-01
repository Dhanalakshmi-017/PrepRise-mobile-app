with open('app.js', 'r', encoding='utf-8') as f:
    code = f.read()

# Replace the timer variable declarations and usages in DSA section
old_block = """let timerMode = 'timer'; // 'timer' or 'stopwatch'
let isTimerRunning = false;
let timerSeconds = 1800; // 30 mins
let stopwatchSeconds = 0;
let masterTimerInterval = null;

function formatTime(totalSec) {
  const m = Math.floor(totalSec / 60).toString().padStart(2, '0');
  const s = (totalSec % 60).toString().padStart(2, '0');
  return `${m}:${s}`;
}

function updateTimerHeaderDisplay() {
  const displayEl = document.getElementById('ide-timer-display');
  const iconEl = document.getElementById('ide-timer-icon');
  const actionBtnText = document.getElementById('btn-timer-text');
  const actionBtnIcon = document.getElementById('btn-timer-icon');

  if (timerMode === 'stopwatch') {
    if (displayEl) displayEl.innerText = formatTime(stopwatchSeconds);
    if (actionBtnText) actionBtnText.innerText = isTimerRunning ? 'Pause Stopwatch' : 'Start Stopwatch';
    if (actionBtnIcon) actionBtnIcon.innerText = isTimerRunning ? '⏸' : '▶';
  } else {
    if (displayEl) displayEl.innerText = formatTime(timerSeconds);
    if (actionBtnText) actionBtnText.innerText = isTimerRunning ? 'Pause Timer' : 'Start Timer';
    if (actionBtnIcon) actionBtnIcon.innerText = isTimerRunning ? '⏸' : '▶';
  }
}

window.toggleTimerDropdown = function(e) {
  if (e && e.stopPropagation) e.stopPropagation();
  const popover = document.getElementById('timer-popover');
  if (!popover) return;
  popover.style.display = (popover.style.display === 'none' || popover.style.display === '') ? 'block' : 'none';
};

// Close popover when clicking outside
document.addEventListener('click', function(e) {
  const popover = document.getElementById('timer-popover');
  const timerPill = document.getElementById('ide-header-timer');
  if (popover && popover.style.display === 'block') {
    if (!popover.contains(e.target) && !timerPill.contains(e.target)) {
      popover.style.display = 'none';
    }
  }
});

window.setTimerMode = function(mode) {
  timerMode = mode;
  const btnStopwatch = document.getElementById('btn-mode-stopwatch');
  const btnTimer = document.getElementById('btn-mode-timer');

  if (mode === 'stopwatch') {
    if (btnStopwatch) btnStopwatch.classList.add('active');
    if (btnTimer) btnTimer.classList.remove('active');
  } else {
    if (btnTimer) btnTimer.classList.add('active');
    if (btnStopwatch) btnStopwatch.classList.remove('active');
  }
  updateTimerHeaderDisplay();
};

window.toggleTimerRunning = function() {
  isTimerRunning = !isTimerRunning;
  if (isTimerRunning) {
    if (!masterTimerInterval) {
      masterTimerInterval = setInterval(() => {
        if (timerMode === 'stopwatch') {
          stopwatchSeconds++;
        } else {
          if (timerSeconds > 0) {
            timerSeconds--;
          } else {
            isTimerRunning = false;
            showToast("Time's up for this problem!");
          }
        }
        updateTimerHeaderDisplay();
      }, 1000);
    }
  } else {
    clearInterval(masterTimerInterval);
    masterTimerInterval = null;
  }
  updateTimerHeaderDisplay();
};

window.resetTimerMode = function() {
  isTimerRunning = false;
  clearInterval(masterTimerInterval);
  masterTimerInterval = null;
  if (timerMode === 'stopwatch') {
    stopwatchSeconds = 0;
  } else {
    timerSeconds = 1800;
  }
  updateTimerHeaderDisplay();
  showToast(timerMode === 'stopwatch' ? "Stopwatch reset to 00:00" : "Timer reset to 30:00");
};"""

new_block = """let dsaTimerMode = 'timer'; // 'timer' or 'stopwatch'
let dsaIsTimerRunning = false;
let dsaTimerSeconds = 1800; // 30 mins
let dsaStopwatchSeconds = 0;
let dsaMasterTimerInterval = null;

function formatDsaTime(totalSec) {
  const m = Math.floor(totalSec / 60).toString().padStart(2, '0');
  const s = (totalSec % 60).toString().padStart(2, '0');
  return `${m}:${s}`;
}

function updateTimerHeaderDisplay() {
  const displayEl = document.getElementById('ide-timer-display');
  const actionBtnText = document.getElementById('btn-timer-text');
  const actionBtnIcon = document.getElementById('btn-timer-icon');

  if (dsaTimerMode === 'stopwatch') {
    if (displayEl) displayEl.innerText = formatDsaTime(dsaStopwatchSeconds);
    if (actionBtnText) actionBtnText.innerText = dsaIsTimerRunning ? 'Pause Stopwatch' : 'Start Stopwatch';
    if (actionBtnIcon) actionBtnIcon.innerText = dsaIsTimerRunning ? '⏸' : '▶';
  } else {
    if (displayEl) displayEl.innerText = formatDsaTime(dsaTimerSeconds);
    if (actionBtnText) actionBtnText.innerText = dsaIsTimerRunning ? 'Pause Timer' : 'Start Timer';
    if (actionBtnIcon) actionBtnIcon.innerText = dsaIsTimerRunning ? '⏸' : '▶';
  }
}

window.toggleTimerDropdown = function(e) {
  if (e && e.stopPropagation) e.stopPropagation();
  const popover = document.getElementById('timer-popover');
  if (!popover) return;
  popover.style.display = (popover.style.display === 'none' || popover.style.display === '') ? 'block' : 'none';
};

// Close popover when clicking outside
document.addEventListener('click', function(e) {
  const popover = document.getElementById('timer-popover');
  const timerPill = document.getElementById('ide-header-timer');
  if (popover && popover.style.display === 'block') {
    if (!popover.contains(e.target) && !timerPill.contains(e.target)) {
      popover.style.display = 'none';
    }
  }
});

window.setTimerMode = function(mode) {
  dsaTimerMode = mode;
  const btnStopwatch = document.getElementById('btn-mode-stopwatch');
  const btnTimer = document.getElementById('btn-mode-timer');

  if (mode === 'stopwatch') {
    if (btnStopwatch) btnStopwatch.classList.add('active');
    if (btnTimer) btnTimer.classList.remove('active');
  } else {
    if (btnTimer) btnTimer.classList.add('active');
    if (btnStopwatch) btnStopwatch.classList.remove('active');
  }
  updateTimerHeaderDisplay();
};

window.toggleTimerRunning = function() {
  dsaIsTimerRunning = !dsaIsTimerRunning;
  if (dsaIsTimerRunning) {
    if (!dsaMasterTimerInterval) {
      dsaMasterTimerInterval = setInterval(() => {
        if (dsaTimerMode === 'stopwatch') {
          dsaStopwatchSeconds++;
        } else {
          if (dsaTimerSeconds > 0) {
            dsaTimerSeconds--;
          } else {
            dsaIsTimerRunning = false;
            showToast("Time's up for this problem!");
          }
        }
        updateTimerHeaderDisplay();
      }, 1000);
    }
  } else {
    clearInterval(dsaMasterTimerInterval);
    dsaMasterTimerInterval = null;
  }
  updateTimerHeaderDisplay();
};

window.resetTimerMode = function() {
  dsaIsTimerRunning = false;
  clearInterval(dsaMasterTimerInterval);
  dsaMasterTimerInterval = null;
  if (dsaTimerMode === 'stopwatch') {
    dsaStopwatchSeconds = 0;
  } else {
    dsaTimerSeconds = 1800;
  }
  updateTimerHeaderDisplay();
  showToast(dsaTimerMode === 'stopwatch' ? "Stopwatch reset to 00:00" : "Timer reset to 30:00");
};"""

code = code.replace(old_block, new_block)

# Also update in startSolvingDSA:
old_timer_init = """  // 6. Timer reset and start
  isTimerRunning = true;
  timerSeconds = 1800;
  stopwatchSeconds = 0;
  clearInterval(masterTimerInterval);
  masterTimerInterval = setInterval(() => {
    if (timerMode === 'stopwatch') {
      stopwatchSeconds++;
    } else {
      if (timerSeconds > 0) timerSeconds--;
    }
    updateTimerHeaderDisplay();
  }, 1000);
  updateTimerHeaderDisplay();"""

new_timer_init = """  // 6. Timer reset and start
  dsaIsTimerRunning = true;
  dsaTimerSeconds = 1800;
  dsaStopwatchSeconds = 0;
  clearInterval(dsaMasterTimerInterval);
  dsaMasterTimerInterval = setInterval(() => {
    if (dsaTimerMode === 'stopwatch') {
      dsaStopwatchSeconds++;
    } else {
      if (dsaTimerSeconds > 0) dsaTimerSeconds--;
    }
    updateTimerHeaderDisplay();
  }, 1000);
  updateTimerHeaderDisplay();"""

code = code.replace(old_timer_init, new_timer_init)

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(code)

print("Updated app.js with unique timer variable names.")
