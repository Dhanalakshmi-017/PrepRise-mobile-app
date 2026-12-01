import re

# 1. Update index.html to remove the filter footer
with open("index.html", "r", encoding="utf-8") as f:
    html = f.read()

footer_regex = r'<div class="dsa-filter-footer">.*?</div>\s*</div>'
html = re.sub(footer_regex, '</div>', html, flags=re.DOTALL)

with open("index.html", "w", encoding="utf-8") as f:
    f.write(html)

# 2. Update style.css to add the borders and hover effects
with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

# Replace .dsa-stat-card base style
css = css.replace(""".dsa-stat-card {
  background: var(--bg-card);
  border-radius: 12px;
  padding: 24px;
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.05);
  transition: transform 0.2s, box-shadow 0.2s;
}""", """.dsa-stat-card {
  background: var(--bg-card);
  border-radius: 16px;
  padding: 24px;
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(255, 255, 255, 0.08);
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  backdrop-filter: blur(12px);
}""")

css = css.replace(""".dsa-stat-card:hover {
  transform: translateY(-2px);
  box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.5);
}""", """.dsa-stat-card:hover {
  transform: translateY(-3px);
  box-shadow: 0 0 20px rgba(0,0,0,0.3);
}""")

# Add specific borders for stat cards
stat_borders = """
.dsa-stat-card--blue { border-color: rgba(59, 130, 246, 0.35); }
.dsa-stat-card--blue:hover { border-color: #3b82f6; box-shadow: 0 0 15px rgba(59, 130, 246, 0.2); }
.dsa-stat-card--purple { border-color: rgba(139, 92, 246, 0.35); }
.dsa-stat-card--purple:hover { border-color: #8b5cf6; box-shadow: 0 0 15px rgba(139, 92, 246, 0.2); }
.dsa-stat-card--orange { border-color: rgba(245, 158, 11, 0.35); }
.dsa-stat-card--orange:hover { border-color: #f59e0b; box-shadow: 0 0 15px rgba(245, 158, 11, 0.2); }
.dsa-stat-card--green { border-color: rgba(16, 185, 129, 0.35); }
.dsa-stat-card--green:hover { border-color: #10b981; box-shadow: 0 0 15px rgba(16, 185, 129, 0.2); }
"""
if ".dsa-stat-card--blue {" not in css:
    css += stat_borders

# Update container styles
css = css.replace(""".dsa-heatmap-container {
  background: var(--bg-card);
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 30px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}""", """.dsa-heatmap-container {
  background: var(--bg-card);
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 30px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(12px);
}""")

css = css.replace(""".dsa-filter-container {
  background: var(--bg-card);
  border-radius: 12px;
  padding: 24px;
  margin-bottom: 30px;
  border: 1px solid rgba(255, 255, 255, 0.05);
}""", """.dsa-filter-container {
  background: var(--bg-card);
  border-radius: 16px;
  padding: 24px;
  margin-bottom: 30px;
  border: 1px solid rgba(255, 255, 255, 0.1);
  backdrop-filter: blur(12px);
}""")

css = css.replace(""".dsa-topic-card {
  background: var(--bg-card);
  border: 1px solid rgba(255, 255, 255, 0.04);
  border-radius: 8px;
  padding: 16px;
  transition: background 0.2s;
}""", """.dsa-topic-card {
  background: var(--bg-card);
  border: 1px solid rgba(255, 255, 255, 0.1);
  border-radius: 12px;
  padding: 16px;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  cursor: pointer;
}""")

css = css.replace(""".dsa-topic-card:hover {
  background: rgba(15, 23, 42, 0.9);
}""", """.dsa-topic-card:hover {
  transform: translateY(-2px);
  border-color: rgba(236, 72, 153, 0.5);
  box-shadow: 0 0 12px rgba(236, 72, 153, 0.15);
}""")

css = css.replace(""".dsa-problem-card {
  background: var(--bg-card);
  border-radius: 12px;
  padding: 20px;
  border: 1px solid rgba(255, 255, 255, 0.05);
  display: flex;
  flex-direction: column;
  transition: transform 0.2s, box-shadow 0.2s;
}""", """.dsa-problem-card {
  background: var(--bg-card);
  border-radius: 16px;
  padding: 20px;
  border: 1px solid rgba(139, 92, 246, 0.35);
  display: flex;
  flex-direction: column;
  transition: transform 0.25s ease, box-shadow 0.25s ease, border-color 0.25s ease;
  backdrop-filter: blur(12px);
}""")

css = css.replace(""".dsa-problem-card:hover {
  transform: translateY(-4px);
  box-shadow: 0 12px 24px -8px rgba(0, 0, 0, 0.5);
}""", """.dsa-problem-card:hover {
  transform: translateY(-3px);
  border-color: #8b5cf6;
  box-shadow: 0 0 15px rgba(139, 92, 246, 0.2);
}""")

with open("style.css", "w", encoding="utf-8") as f:
    f.write(css)

print("Patched UI styles")
