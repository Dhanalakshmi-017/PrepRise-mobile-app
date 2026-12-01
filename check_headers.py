with open('index.html', 'r', encoding='utf-8') as f:
    text = f.read()

import re
screens = ['resume-upload', 'resume-summary', 'role-select', 'tech-track', 'hr-report']
for s in screens:
    matches = [m.start() for m in re.finditer(s, text)]
    print(s, len(matches))
