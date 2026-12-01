import re

# 1. Update style.css
with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

# Fix screen background color
css = css.replace("background-color: #0f172a;", "background-color: var(--bg-dark);")

# Fix stats grid layout to 2 columns
css = css.replace(".dsa-stats-grid {\n  display: grid;\n  grid-template-columns: repeat(4, 1fr);",
                  ".dsa-stats-grid {\n  display: grid;\n  grid-template-columns: repeat(2, 1fr);")

# Fix heatmap grid layout to 2 columns
css = css.replace(".dsa-heatmap-grid {\n  display: grid;\n  grid-template-columns: repeat(4, 1fr);",
                  ".dsa-heatmap-grid {\n  display: grid;\n  grid-template-columns: repeat(2, 1fr);")

# Fix card backgrounds
css = css.replace("background: #1e293b;", "background: var(--bg-card);")
css = css.replace("background: rgba(15, 23, 42, 0.6);", "background: var(--bg-card);")

with open("style.css", "w", encoding="utf-8") as f:
    f.write(css)


# 2. Update index.html header
with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_header = """      <div class="nav-header">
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
      </div>"""

new_header = """      <div class="nav-header" style="display: flex; justify-content: space-between; align-items: center; width: 100%; margin-bottom: 30px;">
        <div class="logo">
          <svg class="logo__icon" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="url(#logo-grad-dsa)" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round">
            <defs>
              <linearGradient id="logo-grad-dsa" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#f59e0b"/>
                <stop offset="100%" stop-color="#ec4899"/>
              </linearGradient>
            </defs>
            <path d="M12 2L2 22h20L12 2z"/>
          </svg>
          <span class="logo__name">PrepRise</span>
        </div>
        <button class="btn-icon" onclick="navigateTo('screen-home', true)" style="background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 50%; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; color: white; cursor: pointer;">
          <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
            <path d="M19 12H5M12 19l-7-7 7-7"/>
          </svg>
        </button>
      </div>
      <div class="header-content" style="display: flex; flex-direction: column; align-items: center; text-align: center; margin-bottom: 20px;">
        <h2 style="font-size: 28px; font-weight: 700; margin-bottom: 8px;">DSA Progress Tracker</h2>
        <p style="color: #94a3b8; font-size: 14px;">Master 40 curated problems • Track your journey</p>
      </div>"""

if old_header in html:
    html = html.replace(old_header, new_header)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Successfully patched index.html and style.css")
else:
    print("Could not find the old header in index.html to replace")
