import re

def categorize_question(q_id):
    if q_id <= 10: return "Basics"
    elif q_id <= 15: return "Array"
    elif q_id <= 18: return "Strings"
    elif q_id <= 20: return "Functions and Recursion"
    elif q_id <= 22: return "Pointers"
    elif q_id <= 24: return "Structures"
    else: return "Data Structures"
    
# Update app.js
with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

parts = app_js.split('const cInterviewQuestions = [')
if len(parts) > 1:
    second_part = parts[1]
    
    def repl(match):
        prefix = match.group(1)
        q_id = int(match.group(2))
        suffix = match.group(3)
        category = categorize_question(q_id)
        return f'{prefix}{q_id}{suffix}category: "{category}"'

    # Group 1: 'id:\s*'
    # Group 2: '\d+'
    # Group 3: ',.*?category:\s*"[^"]*"' -> wait, just match everything up to category:
    new_second_part = re.sub(r'(id:\s*)(\d+)(.*?category:\s*)"[^"]*"', repl, second_part, flags=re.DOTALL)
    new_app_js = parts[0] + 'const cInterviewQuestions = [' + new_second_part
    with open("app.js", "w", encoding="utf-8") as f:
        f.write(new_app_js)
    print("Updated categories in app.js")

# Update index.html
with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

old_pills = '''<div class="interview-category-pills" id="c-interview-category-pills">
            <button class="cat-pill cat-pill--active" onclick="setCInterviewCategory('All', this)">All (25)</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Basics', this)">Basics</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Strings', this)">Strings</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Functions', this)">Functions</button>
          </div>'''

new_pills = '''<div class="interview-category-pills" id="c-interview-category-pills">
            <button class="cat-pill cat-pill--active" onclick="setCInterviewCategory('All', this)">All (25)</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Basics', this)">Basics</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Array', this)">Array</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Strings', this)">Strings</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Functions and Recursion', this)">Functions and Recursion</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Pointers', this)">Pointers</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Structures', this)">Structures</button>
            <button class="cat-pill" onclick="setCInterviewCategory('Data Structures', this)">Data Structures</button>
          </div>'''

if old_pills in html:
    html = html.replace(old_pills, new_pills)
    with open("index.html", "w", encoding="utf-8") as f:
        f.write(html)
    print("Updated categories in index.html")
else:
    print("Could not find old pills in index.html to replace")
