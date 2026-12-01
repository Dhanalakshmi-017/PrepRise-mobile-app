/**
 * PrepRise — Progressive Web App (PWA) Install Manager & Notification
 * Detects visitor device, triggers PWA installation prompt, and displays
 * a sleek cosmic install banner for new visitors.
 */

(function () {
  let deferredPrompt = null;
  const DISMISSED_KEY = 'preprise_pwa_install_dismissed';
  const INSTALLED_KEY = 'preprise_pwa_installed';

  // 1. Register Service Worker
  if ('serviceWorker' in navigator) {
    window.addEventListener('load', () => {
      navigator.serviceWorker.register('/sw.js')
        .then((reg) => console.log('[PWA] Service Worker registered with scope:', reg.scope))
        .catch((err) => console.log('[PWA] Service Worker registration failed:', err));
    });
  }

  // 2. Check if already running in standalone PWA mode
  const isStandalone = window.matchMedia('(display-mode: standalone)').matches ||
    window.navigator.standalone === true;

  if (isStandalone) {
    localStorage.setItem(INSTALLED_KEY, 'true');
    console.log('[PWA] App is already running in standalone mode.');
    return;
  }

  // 3. Listen for Chrome / Android beforeinstallprompt
  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    deferredPrompt = e;
    console.log('[PWA] beforeinstallprompt captured.');

    // Reveal header install button if present
    updateHeaderInstallButton(true);

    // If new user and hasn't permanently dismissed in this session, show notification
    const dismissedTime = localStorage.getItem(DISMISSED_KEY);
    const now = Date.now();
    // Re-prompt after 2 days if dismissed, or immediately if first time
    const shouldShow = !dismissedTime || (now - parseInt(dismissedTime, 10)) > (2 * 24 * 60 * 60 * 1000);

    if (shouldShow) {
      setTimeout(() => {
        showInstallBanner();
      }, 1500); // 1.5s delay for smooth page presentation
    }
  });

  // 4. Handle iOS Safari users
  function checkIOS() {
    const isIOS = /iPad|iPhone|iPod/.test(navigator.userAgent) && !window.MSStream;
    const isSafari = /Safari/.test(navigator.userAgent) && !/Chrome|CriOS|FxiOS/.test(navigator.userAgent);
    if (isIOS && isSafari && !isStandalone) {
      const dismissed = localStorage.getItem(DISMISSED_KEY);
      if (!dismissed) {
        setTimeout(() => {
          showIOSInstallBanner();
        }, 2000);
      }
    }
  }

  // 5. Create & Show the Install Notification Banner
  function showInstallBanner() {
    if (document.getElementById('pwa-install-banner')) return;

    const banner = document.createElement('div');
    banner.id = 'pwa-install-banner';
    banner.className = 'pwa-banner';

    banner.innerHTML = `
      <div class="pwa-banner__backdrop"></div>
      <div class="pwa-banner__card">
        <button class="pwa-banner__close" id="pwa-dismiss-btn" aria-label="Close">&times;</button>
        <div class="pwa-banner__header">
          <div class="pwa-banner__icon-box">
            <svg class="pwa-banner__rocket" viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
              <path d="M4.5 16.5c-1.5 1.26-2 5-2 5s3.74-.5 5-2c.71-.84.7-2.13-.09-2.91a2.18 2.18 0 0 0-2.91-.09z"></path>
              <path d="m12 15-3-3a22 22 0 0 1 2-3.95A12.88 12.88 0 0 1 22 2c0 2.72-.78 7.5-2.05 9.05A22 22 0 0 1 15 12z"></path>
              <path d="m9 20 3-3"></path>
              <path d="m14 11-2-2"></path>
            </svg>
          </div>
          <div class="pwa-banner__titles">
            <div class="pwa-banner__badge">OFFICIAL APP • PWA</div>
            <h3 class="pwa-banner__title">Install PrepRise App</h3>
            <p class="pwa-banner__desc">Install to your device for instant offline practice, AI mock interviews, and placement prep.</p>
          </div>
        </div>
        <div class="pwa-banner__actions">
          <button class="pwa-btn pwa-btn--secondary" id="pwa-later-btn">Maybe Later</button>
          <button class="pwa-btn pwa-btn--primary" id="pwa-install-btn">
            <svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="currentColor" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
              <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
              <polyline points="7 10 12 15 17 10"></polyline>
              <line x1="12" y1="15" x2="12" y2="3"></line>
            </svg>
            Install App
          </button>
        </div>
      </div>
    `;

    document.body.appendChild(banner);

    // Animate in
    requestAnimationFrame(() => {
      banner.classList.add('pwa-banner--visible');
    });

    // Event listeners
    document.getElementById('pwa-install-btn').addEventListener('click', triggerInstall);
    document.getElementById('pwa-later-btn').addEventListener('click', dismissBanner);
    document.getElementById('pwa-dismiss-btn').addEventListener('click', dismissBanner);
  }

  // 6. Trigger native PWA install
  function triggerInstall() {
    if (!deferredPrompt) {
      alert('To install PrepRise, tap your browser menu (⋮ or share) and select "Add to Home Screen" or "Install App".');
      dismissBanner();
      return;
    }

    deferredPrompt.prompt();
    deferredPrompt.userChoice.then((choiceResult) => {
      if (choiceResult.outcome === 'accepted') {
        console.log('[PWA] User accepted the install prompt');
        localStorage.setItem(INSTALLED_KEY, 'true');
        showToast('🎉 PrepRise installed! You can now launch it from your home screen.');
      } else {
        console.log('[PWA] User dismissed the install prompt');
      }
      deferredPrompt = null;
      removeBanner();
    });
  }

  function dismissBanner() {
    localStorage.setItem(DISMISSED_KEY, Date.now().toString());
    removeBanner();
  }

  function removeBanner() {
    const banner = document.getElementById('pwa-install-banner');
    if (banner) {
      banner.classList.remove('pwa-banner--visible');
      setTimeout(() => banner.remove(), 350);
    }
  }

  // 7. iOS Safari specific install prompt
  function showIOSInstallBanner() {
    if (document.getElementById('pwa-install-banner')) return;

    const banner = document.createElement('div');
    banner.id = 'pwa-install-banner';
    banner.className = 'pwa-banner pwa-banner--ios';

    banner.innerHTML = `
      <div class="pwa-banner__backdrop"></div>
      <div class="pwa-banner__card">
        <button class="pwa-banner__close" id="pwa-dismiss-btn">&times;</button>
        <div class="pwa-banner__header">
          <div class="pwa-banner__icon-box">
            <svg viewBox="0 0 24 24" width="28" height="28" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M4 16v1a3 3 0 003 3h10a3 3 0 003-3v-1m-4-8l-4-4m0 0L8 8m4-4v12"></path>
            </svg>
          </div>
          <div class="pwa-banner__titles">
            <div class="pwa-banner__badge">IOS WEB APP</div>
            <h3 class="pwa-banner__title">Install PrepRise on iPhone</h3>
            <p class="pwa-banner__desc">Tap the <strong>Share</strong> icon below and select <strong>"Add to Home Screen"</strong> for full-screen placement prep.</p>
          </div>
        </div>
        <div class="pwa-banner__actions">
          <button class="pwa-btn pwa-btn--primary" id="pwa-later-btn" style="width: 100%;">Got it!</button>
        </div>
      </div>
    `;

    document.body.appendChild(banner);
    requestAnimationFrame(() => banner.classList.add('pwa-banner--visible'));

    document.getElementById('pwa-dismiss-btn').addEventListener('click', dismissBanner);
    document.getElementById('pwa-later-btn').addEventListener('click', dismissBanner);
  }

  // 8. Header Install Quick Button
  function updateHeaderInstallButton(visible) {
    let btn = document.getElementById('header-pwa-install-btn');
    if (!btn) {
      const navActions = document.querySelector('.header__actions') || document.querySelector('.nav-right') || document.querySelector('header');
      if (navActions) {
        btn = document.createElement('button');
        btn.id = 'header-pwa-install-btn';
        btn.className = 'header-install-btn';
        btn.innerHTML = `
          <svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="currentColor" stroke-width="2.5">
            <path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"></path>
            <polyline points="7 10 12 15 17 10"></polyline>
            <line x1="12" y1="15" x2="12" y2="3"></line>
          </svg>
          <span>Install App</span>
        `;
        btn.addEventListener('click', () => {
          if (deferredPrompt) {
            triggerInstall();
          } else {
            showInstallBanner();
          }
        });
        navActions.insertBefore(btn, navActions.firstChild);
      }
    }
    if (btn) {
      btn.style.display = visible ? 'inline-flex' : 'none';
    }
  }

  function showToast(msg) {
    const toast = document.createElement('div');
    toast.className = 'pwa-toast';
    toast.textContent = msg;
    document.body.appendChild(toast);
    setTimeout(() => toast.classList.add('pwa-toast--visible'), 50);
    setTimeout(() => {
      toast.classList.remove('pwa-toast--visible');
      setTimeout(() => toast.remove(), 400);
    }, 4000);
  }

  // Listen for installed event
  window.addEventListener('appinstalled', () => {
    localStorage.setItem(INSTALLED_KEY, 'true');
    console.log('[PWA] PrepRise was installed successfully!');
    updateHeaderInstallButton(false);
    removeBanner();
  });

  // Check iOS when DOM ready
  document.addEventListener('DOMContentLoaded', checkIOS);
})();
