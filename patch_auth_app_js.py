import re

# 1. Update app.js
with open('app.js', 'r', encoding='utf-8') as f:
    app_js = f.read()

auth_js = '''

// ============================================
// AUTHENTICATION MODULE (Sign in / Sign up)
// ============================================

window.openAuthScreen = function(mode = 'signin') {
  if (typeof navigateTo === 'function') {
    navigateTo('screen-auth');
  }
  window.switchAuthTab(mode);
  window.clearAuthAlert();
};

window.switchAuthTab = function(mode) {
  const tabSignIn = document.getElementById('tab-btn-signin');
  const tabSignUp = document.getElementById('tab-btn-signup');
  const formSignIn = document.getElementById('form-auth-signin');
  const formSignUp = document.getElementById('form-auth-signup');

  if (!tabSignIn || !tabSignUp || !formSignIn || !formSignUp) return;
  
  if (mode === 'signup') {
    tabSignIn.classList.remove('active');
    tabSignIn.setAttribute('aria-selected', 'false');
    tabSignUp.classList.add('active');
    tabSignUp.setAttribute('aria-selected', 'true');

    formSignIn.classList.remove('active');
    formSignUp.classList.add('active');
  } else {
    tabSignUp.classList.remove('active');
    tabSignUp.setAttribute('aria-selected', 'false');
    tabSignIn.classList.add('active');
    tabSignIn.setAttribute('aria-selected', 'true');

    formSignUp.classList.remove('active');
    formSignIn.classList.add('active');
  }
  window.clearAuthAlert();
};

window.togglePasswordVisibility = function(inputId) {
  const input = document.getElementById(inputId);
  if (!input) return;
  input.type = input.type === 'password' ? 'text' : 'password';
};

window.showAuthAlert = function(msg, type = 'error') {
  const alertEl = document.getElementById('auth-alert');
  if (!alertEl) return;
  alertEl.textContent = msg;
  alertEl.className = `auth-alert ${type}`;
  alertEl.style.display = 'block';
};

window.clearAuthAlert = function() {
  const alertEl = document.getElementById('auth-alert');
  if (!alertEl) return;
  alertEl.textContent = '';
  alertEl.style.display = 'none';
};

window.handleAuthSignIn = function(e) {
  if (e && e.preventDefault) e.preventDefault();
  
  const emailInput = document.getElementById('signin-email');
  const passwordInput = document.getElementById('signin-password');
  
  const email = emailInput ? emailInput.value.trim() : '';
  const password = passwordInput ? passwordInput.value : '';

  if (!email) {
    window.showAuthAlert('Please enter your college email address.', 'error');
    return;
  }
  
  if (!email.includes('@') || !email.includes('.')) {
    window.showAuthAlert('Please enter a valid college email format (e.g. student@college.edu).', 'error');
    return;
  }

  if (!password) {
    window.showAuthAlert('Please enter your password.', 'error');
    return;
  }

  const username = email.split('@')[0];
  const userObj = {
    username: username,
    email: email,
    signedInAt: new Date().toISOString()
  };

  try {
    localStorage.setItem('preprise_user', JSON.stringify(userObj));
  } catch (err) {}

  window.showAuthAlert('✓ Signed in successfully! Welcome back to PrepRise.', 'success');
  window.updateUserHeaderUI();

  setTimeout(() => {
    if (typeof navigateTo === 'function') {
      navigateTo('screen-home', true);
    }
    window.clearAuthAlert();
  }, 1000);
};

window.handleAuthSignUp = function(e) {
  if (e && e.preventDefault) e.preventDefault();
  
  const usernameInput = document.getElementById('signup-username');
  const emailInput = document.getElementById('signup-email');
  const passwordInput = document.getElementById('signup-password');

  const username = usernameInput ? usernameInput.value.trim() : '';
  const email = emailInput ? emailInput.value.trim() : '';
  const password = passwordInput ? passwordInput.value : '';

  if (!username) {
    window.showAuthAlert('Please enter your username.', 'error');
    return;
  }

  if (!email) {
    window.showAuthAlert('Please enter your college email address.', 'error');
    return;
  }

  if (!email.includes('@') || !email.includes('.')) {
    window.showAuthAlert('Please enter a valid college email format (e.g. student@college.edu).', 'error');
    return;
  }

  if (!password || password.length < 6) {
    window.showAuthAlert('Password must be at least 6 characters long.', 'error');
    return;
  }

  const userObj = {
    username: username,
    email: email,
    signedInAt: new Date().toISOString()
  };

  try {
    localStorage.setItem('preprise_user', JSON.stringify(userObj));
  } catch (err) {}

  window.showAuthAlert(`✓ Account created successfully! Welcome, ${username}!`, 'success');
  window.updateUserHeaderUI();

  setTimeout(() => {
    if (typeof navigateTo === 'function') {
      navigateTo('screen-home', true);
    }
    window.clearAuthAlert();
  }, 1000);
};

window.handleForgotPassword = function() {
  const emailInput = document.getElementById('signin-email');
  const email = emailInput ? emailInput.value.trim() : '';
  if (email && email.includes('@')) {
    window.showAuthAlert(`Password reset link sent to ${email}. Check your inbox!`, 'success');
  } else {
    window.showAuthAlert('Please enter your college email address first, then click "Forgot Password?".', 'error');
  }
};

window.handleSignOut = function() {
  try {
    localStorage.removeItem('preprise_user');
  } catch (err) {}
  window.updateUserHeaderUI();
};

window.updateUserHeaderUI = function() {
  let user = null;
  try {
    const raw = localStorage.getItem('preprise_user');
    if (raw) user = JSON.parse(raw);
  } catch (err) {}

  const headerActions = document.querySelector('#screen-home .header__actions');
  if (!headerActions) return;

  const btnSignIn = document.getElementById('btn-signin');
  const btnSignUp = document.getElementById('btn-signup');

  let userBadge = document.getElementById('header-user-badge');

  if (user && user.username) {
    if (btnSignIn) btnSignIn.style.display = 'none';
    if (btnSignUp) btnSignUp.style.display = 'none';

    if (!userBadge) {
      userBadge = document.createElement('div');
      userBadge.id = 'header-user-badge';
      userBadge.className = 'header-user-badge';
      headerActions.appendChild(userBadge);
    }
    userBadge.style.display = 'flex';
    userBadge.innerHTML = `
      <span class="user-greeting" title="${user.email}">👤 ${user.username}</span>
      <button class="btn-signout" onclick="handleSignOut()" title="Sign Out">Sign out</button>
    `;
  } else {
    if (btnSignIn) btnSignIn.style.display = '';
    if (btnSignUp) btnSignUp.style.display = '';
    if (userBadge) userBadge.style.display = 'none';
  }
};

// Bind on initialization
if (document.readyState === 'loading') {
  document.addEventListener('DOMContentLoaded', () => {
    window.updateUserHeaderUI();
  });
} else {
  window.updateUserHeaderUI();
}
'''

if '// AUTHENTICATION MODULE' in app_js:
    print("Authentication JS already in app.js, updating...")
    app_js = re.sub(r'// =+ AUTHENTICATION MODULE.*$', auth_js.strip(), app_js, flags=re.DOTALL)
else:
    app_js += auth_js

with open('app.js', 'w', encoding='utf-8') as f:
    f.write(app_js)
print("app.js successfully updated!")

# 2. Add header user badge styles to style.css
user_badge_css = '''
/* User header badge when signed in */
.header-user-badge {
  display: flex;
  align-items: center;
  gap: 8px;
}
.user-greeting {
  font-size: 13px;
  font-weight: 600;
  color: #f1f5f9;
  background: rgba(255, 255, 255, 0.08);
  padding: 5px 12px;
  border-radius: 9999px;
  border: 1px solid rgba(255, 255, 255, 0.15);
  max-width: 130px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
html[data-theme="light"] .user-greeting, body.light-theme .user-greeting {
  color: #0f172a;
  background: #f1f5f9;
  border-color: #cbd5e1;
}
.btn-signout {
  padding: 5px 12px;
  border-radius: 9999px;
  border: 1px solid rgba(239, 68, 68, 0.3);
  background: rgba(239, 68, 68, 0.1);
  color: #f87171;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.2s ease;
}
.btn-signout:hover {
  background: rgba(239, 68, 68, 0.25);
  color: #ffffff;
}
html[data-theme="light"] .btn-signout, body.light-theme .btn-signout {
  color: #dc2626;
  border-color: #fca5a5;
  background: #fef2f2;
}
html[data-theme="light"] .btn-signout:hover, body.light-theme .btn-signout:hover {
  background: #fee2e2;
}
'''

with open('style.css', 'r', encoding='utf-8') as f:
    css = f.read()

if '.header-user-badge' not in css:
    css += user_badge_css
    with open('style.css', 'w', encoding='utf-8') as f:
        f.write(css)
    print("style.css badge styles updated!")
