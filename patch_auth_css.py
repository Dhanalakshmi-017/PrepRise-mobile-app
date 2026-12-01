css_content = '''

/* ==========================================================================
   AUTHENTICATION SCREEN (Sign in / Sign up) - PrepRise
   Exact replica of reference UI with Light & Dark theme support
   ========================================================================== */

.auth-screen-content {
  display: flex;
  flex-direction: column;
  min-height: 100%;
  padding-bottom: 40px;
}

.auth-card-wrapper {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 10px 0 20px;
}

.auth-card {
  width: 100%;
  max-width: 380px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 24px;
  padding: 32px 24px;
  box-shadow: 0 20px 40px -15px rgba(0, 0, 0, 0.08), 0 0 1px 1px rgba(0, 0, 0, 0.02);
  transition: all 0.3s ease;
}

/* Dark theme card */
html[data-theme="dark"] .auth-card,
body:not(.light-theme) .auth-card {
  background: #0d1527;
  border-color: #1e293b;
  box-shadow: 0 20px 50px rgba(0, 0, 0, 0.6), 0 0 20px rgba(79, 70, 229, 0.1);
}

/* Brand header inside card */
.auth-brand {
  text-align: center;
  margin-bottom: 24px;
}

.auth-logo-badge {
  width: 58px;
  height: 58px;
  margin: 0 auto 16px;
  background: linear-gradient(135deg, #2563eb 0%, #4f46e5 50%, #7c3aed 100%);
  border-radius: 18px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #ffffff;
  box-shadow: 0 10px 24px rgba(79, 70, 229, 0.38);
  transform: rotate(-2deg);
  transition: transform 0.3s ease;
}

.auth-logo-badge:hover {
  transform: rotate(0deg) scale(1.05);
}

.auth-app-title {
  font-size: 26px;
  font-weight: 800;
  color: #0f172a;
  margin: 0 0 6px 0;
  letter-spacing: -0.5px;
}

html[data-theme="dark"] .auth-app-title,
body:not(.light-theme) .auth-app-title {
  color: #ffffff;
}

.auth-app-tagline {
  font-size: 13.5px;
  color: #64748b;
  margin: 0;
  line-height: 1.4;
}

html[data-theme="dark"] .auth-app-tagline,
body:not(.light-theme) .auth-app-tagline {
  color: #94a3b8;
}

/* Segmented Pill Switcher (Sign in / Sign up) */
.auth-toggle-pill {
  display: flex;
  background: #f1f5f9;
  border-radius: 14px;
  padding: 4px;
  margin-bottom: 24px;
  position: relative;
}

html[data-theme="dark"] .auth-toggle-pill,
body:not(.light-theme) .auth-toggle-pill {
  background: #162035;
  border: 1px solid #1e293b;
}

.auth-pill-btn {
  flex: 1;
  padding: 10px 0;
  border: none;
  background: transparent;
  color: #64748b;
  font-size: 14px;
  font-weight: 600;
  border-radius: 10px;
  cursor: pointer;
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
  text-align: center;
}

html[data-theme="dark"] .auth-pill-btn,
body:not(.light-theme) .auth-pill-btn {
  color: #94a3b8;
}

.auth-pill-btn.active {
  background: #ffffff;
  color: #0f172a;
  box-shadow: 0 3px 10px rgba(0, 0, 0, 0.08);
}

html[data-theme="dark"] .auth-pill-btn.active,
body:not(.light-theme) .auth-pill-btn.active {
  background: #2563eb;
  color: #ffffff;
  box-shadow: 0 4px 14px rgba(37, 99, 235, 0.4);
}

/* Forms Visibility */
.auth-form {
  display: none;
  animation: authFadeIn 0.25s ease forwards;
}

.auth-form.active {
  display: block;
}

@keyframes authFadeIn {
  from { opacity: 0; transform: translateY(6px); }
  to { opacity: 1; transform: translateY(0); }
}

/* Form Controls */
.auth-input-group {
  margin-bottom: 18px;
  text-align: left;
}

.auth-label {
  display: block;
  font-size: 13px;
  font-weight: 600;
  color: #334155;
  margin-bottom: 7px;
}

html[data-theme="dark"] .auth-label,
body:not(.light-theme) .auth-label {
  color: #cbd5e1;
}

.auth-label-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 7px;
}

.auth-label-row .auth-label {
  margin-bottom: 0;
}

.auth-forgot-link {
  font-size: 12.5px;
  font-weight: 600;
  color: #4f46e5;
  text-decoration: none;
  transition: color 0.15s ease;
}

.auth-forgot-link:hover {
  color: #3730a3;
  text-decoration: underline;
}

html[data-theme="dark"] .auth-forgot-link,
body:not(.light-theme) .auth-forgot-link {
  color: #60a5fa;
}

html[data-theme="dark"] .auth-forgot-link:hover,
body:not(.light-theme) .auth-forgot-link:hover {
  color: #93c5fd;
}

.auth-input-box {
  position: relative;
  display: flex;
  align-items: center;
}

.auth-input-icon {
  position: absolute;
  left: 15px;
  color: #94a3b8;
  display: flex;
  align-items: center;
  justify-content: center;
  pointer-events: none;
}

.auth-input {
  width: 100%;
  height: 48px;
  padding: 0 44px 0 44px;
  background: #ffffff;
  border: 1.5px solid #e2e8f0;
  border-radius: 12px;
  font-size: 14.5px;
  font-family: inherit;
  color: #0f172a;
  outline: none;
  transition: all 0.2s ease;
}

.auth-input::placeholder {
  color: #94a3b8;
}

.auth-input:focus {
  border-color: #4f46e5;
  box-shadow: 0 0 0 3.5px rgba(79, 70, 229, 0.12);
}

html[data-theme="dark"] .auth-input,
body:not(.light-theme) .auth-input {
  background: #111c35;
  border-color: #1e293b;
  color: #f8fafc;
}

html[data-theme="dark"] .auth-input::placeholder,
body:not(.light-theme) .auth-input::placeholder {
  color: #64748b;
}

html[data-theme="dark"] .auth-input:focus,
body:not(.light-theme) .auth-input:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3.5px rgba(59, 130, 246, 0.2);
}

.auth-password-toggle {
  position: absolute;
  right: 12px;
  background: none;
  border: none;
  color: #94a3b8;
  cursor: pointer;
  display: flex;
  align-items: center;
  justify-content: center;
  padding: 6px;
  border-radius: 6px;
  transition: color 0.15s ease;
}

.auth-password-toggle:hover {
  color: #4f46e5;
}

html[data-theme="dark"] .auth-password-toggle:hover,
body:not(.light-theme) .auth-password-toggle:hover {
  color: #60a5fa;
}

/* Submit Button */
.auth-submit-btn {
  width: 100%;
  height: 52px;
  margin-top: 8px;
  background: linear-gradient(135deg, #4338ca 0%, #4f46e5 50%, #6366f1 100%);
  border: none;
  border-radius: 12px;
  color: #ffffff;
  font-size: 15px;
  font-weight: 700;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  cursor: pointer;
  box-shadow: 0 8px 22px rgba(79, 70, 229, 0.35);
  transition: all 0.2s ease;
  font-family: inherit;
}

.auth-submit-btn:hover {
  transform: translateY(-2px);
  box-shadow: 0 12px 28px rgba(79, 70, 229, 0.45);
}

.auth-submit-btn:active {
  transform: translateY(0);
}

.auth-btn-arrow {
  font-size: 18px;
  line-height: 1;
  transition: transform 0.2s ease;
}

.auth-submit-btn:hover .auth-btn-arrow {
  transform: translateX(3px);
}

/* Switch Prompt Footer */
.auth-switch-prompt {
  text-align: center;
  margin-top: 22px;
  font-size: 13.5px;
  color: #64748b;
}

html[data-theme="dark"] .auth-switch-prompt,
body:not(.light-theme) .auth-switch-prompt {
  color: #94a3b8;
}

.auth-switch-link {
  color: #4f46e5;
  font-weight: 700;
  text-decoration: none;
  margin-left: 3px;
  transition: color 0.15s ease;
}

.auth-switch-link:hover {
  color: #3730a3;
  text-decoration: underline;
}

html[data-theme="dark"] .auth-switch-link,
body:not(.light-theme) .auth-switch-link {
  color: #60a5fa;
}

html[data-theme="dark"] .auth-switch-link:hover,
body:not(.light-theme) .auth-switch-link:hover {
  color: #93c5fd;
}

/* Alert / Toast Messages */
.auth-alert {
  padding: 12px 16px;
  border-radius: 10px;
  font-size: 13.5px;
  font-weight: 500;
  margin-bottom: 16px;
  text-align: center;
  animation: authFadeIn 0.2s ease;
}

.auth-alert.success {
  background: #dcfce7;
  color: #166534;
  border: 1px solid #bbf7d0;
}

.auth-alert.error {
  background: #fee2e2;
  color: #991b1b;
  border: 1px solid #fecaca;
}

html[data-theme="dark"] .auth-alert.success,
body:not(.light-theme) .auth-alert.success {
  background: rgba(34, 197, 94, 0.15);
  color: #4ade80;
  border: 1px solid rgba(74, 222, 128, 0.3);
}

html[data-theme="dark"] .auth-alert.error,
body:not(.light-theme) .auth-alert.error {
  background: rgba(239, 68, 68, 0.15);
  color: #f87171;
  border: 1px solid rgba(248, 113, 113, 0.3);
}
'''

with open('style.css', 'r', encoding='utf-8') as f:
    existing_css = f.read()

if '/* AUTHENTICATION SCREEN' in existing_css:
    print("Authentication CSS already in style.css, updating...")
    import re
    existing_css = re.sub(r'/\* =+ AUTHENTICATION SCREEN.*$', css_content.strip(), existing_css, flags=re.DOTALL)
else:
    existing_css += css_content

with open('style.css', 'w', encoding='utf-8') as f:
    f.write(existing_css)

print("style.css successfully updated!")
