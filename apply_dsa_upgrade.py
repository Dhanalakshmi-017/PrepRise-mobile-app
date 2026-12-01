import json
import re

# 1. Load dsa_data.json
with open('dsa_data.json', 'r', encoding='utf-8') as f:
    dsa_details = json.load(f)

# 2. Update index.html
with open('index.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

# Replace button in screen-dsa header
old_dsa_back_btn = '''<button class="btn-icon" onclick="navigateTo('screen-home', true)" style="background: rgba(255, 255, 255, 0.05); border: 1px solid rgba(255, 255, 255, 0.1); border-radius: 50%; width: 40px; height: 40px; display: flex; align-items: center; justify-content: center; color: white; cursor: pointer;">
            <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M19 12H5M12 19l-7-7 7-7"/>
            </svg>
          </button>'''

new_dsa_back_btn = '''<button class="btn-back" onclick="navigateTo('screen-home', true)" title="Back" aria-label="Go Back">
            <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
              <line x1="19" y1="12" x2="5" y2="12"/>
              <polyline points="12 19 5 12 12 5"/>
            </svg>
          </button>'''

if old_dsa_back_btn in html_content:
    html_content = html_content.replace(old_dsa_back_btn, new_dsa_back_btn)
    print("Replaced DSA screen back button in index.html")
else:
    print("Could not find old_dsa_back_btn in index.html directly, checking regex")

# Replace back button in screen-dsa-solve (the ugly <DSA button)
old_ide_back_regex = r'<button class="btn-back" onclick="navigateTo\(\'screen-dsa\', true\)">\s*<svg width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">\s*<path d="M15 18l-6-6 6-6"/>\s*</svg>\s*DSA\s*</button>'

new_ide_back_btn = '''<button class="btn-back" onclick="navigateTo('screen-dsa', true)" title="Back" aria-label="Go Back to DSA Tracker">
          <svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round">
            <line x1="19" y1="12" x2="5" y2="12"/>
            <polyline points="12 19 5 12 12 5"/>
          </svg>
        </button>'''

if re.search(old_ide_back_regex, html_content):
    html_content = re.sub(old_ide_back_regex, new_ide_back_btn, html_content)
    print("Replaced IDE <DSA button with clean back arrow button")
else:
    print("Could not match old_ide_back_regex")

# Also enhance testcase tabs in index.html to allow clicking
old_testcase_tabs = '''<div class="ide-testcase-tabs">
            <div class="ide-testcase-tab active">Case 1</div>
            <div class="ide-testcase-tab">Case 2</div>
            <div class="ide-testcase-tab">Case 3</div>
          </div>'''

new_testcase_tabs = '''<div class="ide-testcase-tabs" id="ide-testcase-tabs">
            <button type="button" class="ide-testcase-tab active" onclick="switchTestCase(0)">Case 1</button>
            <button type="button" class="ide-testcase-tab" onclick="switchTestCase(1)">Case 2</button>
            <button type="button" class="ide-testcase-tab" onclick="switchTestCase(2)">Case 3</button>
          </div>'''

if old_testcase_tabs in html_content:
    html_content = html_content.replace(old_testcase_tabs, new_testcase_tabs)
    print("Updated testcase tabs in index.html")

# Write updated index.html
with open('index.html', 'w', encoding='utf-8') as f:
    f.write(html_content)

print("index.html saved successfully!")
