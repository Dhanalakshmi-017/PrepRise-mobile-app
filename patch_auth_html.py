import re
import os

# 1. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html = f.read()

# Update header buttons
old_buttons = '<button class="btn-signin" id="btn-signin">Sign in</button>\n            <button class="btn-signup" id="btn-signup">Sign up</button>'
new_buttons = '<button class="btn-signin" id="btn-signin" onclick="openAuthScreen(\'signin\')">Sign in</button>\n            <button class="btn-signup" id="btn-signup" onclick="openAuthScreen(\'signup\')">Sign up</button>'

if old_buttons in html:
    html = html.replace(old_buttons, new_buttons, 1)
    print("Updated header buttons in index.html")
else:
    print("Header buttons might already have attributes or couldn't find exact match, checking regex")
    html = re.sub(
        r'<button class="btn-signin" id="btn-signin"[^>]*>Sign in</button>\s*<button class="btn-signup" id="btn-signup"[^>]*>Sign up</button>',
        new_buttons,
        html
    )
    print("Replaced with regex")

# Insert screen-auth before </main> or before <script src="app.js
auth_screen_html = '''    <!-- ==================== SCREEN: AUTHENTICATION (SIGN IN / SIGN UP) ==================== -->
    <section class="screen" id="screen-auth">
      <div class="cosmic-bg">
        <div class="planet planet--orange planet--top-left"></div>
        <div class="planet planet--purple planet--mid-right"></div>
        <div class="sparkle sparkle--1">✦</div>
        <div class="sparkle sparkle--2">✦</div>
        <div class="sparkle sparkle--3">✦</div>
        <div class="sparkle sparkle--4">✦</div>
      </div>
      
      <div class="screen__content auth-screen-content">
        <!-- Top Nav Header -->
        <header class="header header--inner">
          <div class="logo" onclick="navigateTo('screen-home', true)" style="cursor: pointer;">
            <span class="logo__star">✦</span>
            <span class="logo__name">PrepRise</span>
          </div>
          <div class="header__actions">
            <button class="theme-toggle-btn" onclick="toggleTheme()" title="Switch to Light Mode" aria-label="Toggle light or dark theme">
              <span class="theme-icon theme-icon--sun">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <circle cx="12" cy="12" r="5"></circle>
                  <line x1="12" y1="1" x2="12" y2="3"></line>
                  <line x1="12" y1="21" x2="12" y2="23"></line>
                  <line x1="4.22" y1="4.22" x2="5.64" y2="5.64"></line>
                  <line x1="18.36" y1="18.36" x2="19.78" y2="19.78"></line>
                  <line x1="1" y1="12" x2="3" y2="12"></line>
                  <line x1="21" y1="12" x2="23" y2="12"></line>
                  <line x1="4.22" y1="19.78" x2="5.64" y2="18.36"></line>
                  <line x1="18.36" y1="5.64" x2="19.78" y2="4.22"></line>
                </svg>
              </span>
              <span class="theme-icon theme-icon--moon">
                <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M21 12.79A9 9 0 1 1 11.21 3 7 7 0 0 0 21 12.79z"></path>
                </svg>
              </span>
            </button>
            <button class="btn-back" onclick="navigateTo('screen-home', true)" title="Back">
              <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                <line x1="19" y1="12" x2="5" y2="12"/>
                <polyline points="12 19 5 12 12 5"/>
              </svg>
            </button>
          </div>
        </header>

        <!-- Auth Card Container matching user reference -->
        <div class="auth-card-wrapper">
          <div class="auth-card">
            <!-- App Logo Badge -->
            <div class="auth-brand">
              <div class="auth-logo-badge">
                <svg width="28" height="28" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
                  <path d="M22 10v6M2 10l10-5 10 5-10 5z"></path>
                  <path d="M6 12v5c3 3 9 3 12 0v-5"></path>
                </svg>
              </div>
              <h1 class="auth-app-title">PrepRise</h1>
              <p class="auth-app-tagline">Split goals, master skills & crack placements easily</p>
            </div>

            <!-- Segmented Switcher Tabs (Sign in / Sign up) -->
            <div class="auth-toggle-pill" role="tablist">
              <button type="button" class="auth-pill-btn active" id="tab-btn-signin" onclick="switchAuthTab('signin')" role="tab" aria-selected="true">
                Sign in
              </button>
              <button type="button" class="auth-pill-btn" id="tab-btn-signup" onclick="switchAuthTab('signup')" role="tab" aria-selected="false">
                Sign up
              </button>
            </div>

            <!-- Alert / Toast Banner -->
            <div class="auth-alert" id="auth-alert" style="display: none;"></div>

            <!-- SIGN IN FORM (Login with College Mail & Password) -->
            <form id="form-auth-signin" class="auth-form active" onsubmit="handleAuthSignIn(event)">
              <div class="auth-input-group">
                <label for="signin-email" class="auth-label">College Email Address</label>
                <div class="auth-input-box">
                  <span class="auth-input-icon">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <rect width="20" height="16" x="2" y="4" rx="2"></rect>
                      <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>
                    </svg>
                  </span>
                  <input type="email" id="signin-email" class="auth-input" placeholder="student@college.edu" required autocomplete="email">
                </div>
              </div>

              <div class="auth-input-group">
                <div class="auth-label-row">
                  <label for="signin-password" class="auth-label">Password</label>
                  <a href="javascript:void(0)" class="auth-forgot-link" onclick="handleForgotPassword()">Forgot Password?</a>
                </div>
                <div class="auth-input-box">
                  <span class="auth-input-icon">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <rect width="18" height="11" x="3" y="11" rx="2" ry="2"></rect>
                      <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                    </svg>
                  </span>
                  <input type="password" id="signin-password" class="auth-input" placeholder="Enter password" required autocomplete="current-password">
                  <button type="button" class="auth-password-toggle" onclick="togglePasswordVisibility('signin-password')" title="Toggle password visibility" aria-label="Toggle password visibility">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                      <circle cx="12" cy="12" r="3"></circle>
                    </svg>
                  </button>
                </div>
              </div>

              <button type="submit" class="auth-submit-btn" id="btn-submit-signin">
                <span>Login to Account</span>
                <span class="auth-btn-arrow">→</span>
              </button>

              <div class="auth-switch-prompt">
                Don't have an account? <a href="javascript:void(0)" onclick="switchAuthTab('signup')" class="auth-switch-link">Sign up now</a>
              </div>
            </form>

            <!-- SIGN UP FORM (Register with Username, College Email & Password) -->
            <form id="form-auth-signup" class="auth-form" onsubmit="handleAuthSignUp(event)">
              <div class="auth-input-group">
                <label for="signup-username" class="auth-label">Username</label>
                <div class="auth-input-box">
                  <span class="auth-input-icon">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <path d="M19 21v-2a4 4 0 0 0-4-4H9a4 4 0 0 0-4 4v2"></path>
                      <circle cx="12" cy="7" r="4"></circle>
                    </svg>
                  </span>
                  <input type="text" id="signup-username" class="auth-input" placeholder="Enter username" required autocomplete="name">
                </div>
              </div>

              <div class="auth-input-group">
                <label for="signup-email" class="auth-label">College Email Address</label>
                <div class="auth-input-box">
                  <span class="auth-input-icon">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <rect width="20" height="16" x="2" y="4" rx="2"></rect>
                      <path d="m22 7-8.97 5.7a1.94 1.94 0 0 1-2.06 0L2 7"></path>
                    </svg>
                  </span>
                  <input type="email" id="signup-email" class="auth-input" placeholder="student@college.edu" required autocomplete="email">
                </div>
              </div>

              <div class="auth-input-group">
                <label for="signup-password" class="auth-label">Password</label>
                <div class="auth-input-box">
                  <span class="auth-input-icon">
                    <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
                      <rect width="18" height="11" x="3" y="11" rx="2" ry="2"></rect>
                      <path d="M7 11V7a5 5 0 0 1 10 0v4"></path>
                    </svg>
                  </span>
                  <input type="password" id="signup-password" class="auth-input" placeholder="Create a strong password" minlength="6" required autocomplete="new-password">
                  <button type="button" class="auth-password-toggle" onclick="togglePasswordVisibility('signup-password')" title="Toggle password visibility" aria-label="Toggle password visibility">
                    <svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                      <path d="M1 12s4-8 11-8 11 8 11 8-4 8-11 8-11-8-11-8z"></path>
                      <circle cx="12" cy="12" r="3"></circle>
                    </svg>
                  </button>
                </div>
              </div>

              <button type="submit" class="auth-submit-btn" id="btn-submit-signup">
                <span>Create Account</span>
                <span class="auth-btn-arrow">→</span>
              </button>

              <div class="auth-switch-prompt">
                Already have an account? <a href="javascript:void(0)" onclick="switchAuthTab('signin')" class="auth-switch-link">Sign in now</a>
              </div>
            </form>
          </div>
        </div>
      </div>
    </section>
'''

# Check if screen-auth already exists
if 'id="screen-auth"' in html:
    print("screen-auth already in index.html, updating it...")
    html = re.sub(r'<!-- =+ SCREEN: AUTHENTICATION.*?<!-- =+ SCREEN|\n\s*<script src="app.js', auth_screen_html + '\n  <script src="app.js', html, flags=re.DOTALL)
else:
    # Insert before <script src="app.js
    idx = html.find('<script src="app.js')
    if idx != -1:
        html = html[:idx] + auth_screen_html + '\n' + html[idx:]
        print("Inserted screen-auth before app.js script tag")
    else:
        # Fallback: insert before </body>
        html = html.replace('</body>', auth_screen_html + '\n</body>')
        print("Inserted screen-auth before </body>")

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html)
print("index.html successfully updated!")
