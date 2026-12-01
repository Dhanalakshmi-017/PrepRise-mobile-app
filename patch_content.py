with open('index.html', 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the start
if '<div class="screen__content">' not in content.split('<!-- Go Back Header -->')[0][-100:]:
    content = content.replace('      <!-- Go Back Header -->', '      <div class="screen__content">\n      <!-- Go Back Header -->')

# Add the closing div right before the end of the section
end_str = '    </section>\n\n  </div>\n\n  <script'
replacement_end = '      </div>\n    </section>\n\n  </div>\n\n  <script'
if replacement_end not in content:
    content = content.replace(end_str, replacement_end)

with open('index.html', 'w', encoding='utf-8') as f:
    f.write(content)
print("Added screen__content wrapper")
