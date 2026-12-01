import re

with open("style.css", "r", encoding="utf-8") as f:
    css = f.read()

# Replace the grid layout with a single column flex layout
old_grid = """.dsa-problem-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(320px, 1fr));
  gap: 20px;
  padding-bottom: 60px;
}"""

new_grid = """.dsa-problem-grid {
  display: flex;
  flex-direction: column;
  gap: 16px;
  padding-bottom: 60px;
}"""

if old_grid in css:
    css = css.replace(old_grid, new_grid)
    with open("style.css", "w", encoding="utf-8") as f:
        f.write(css)
    print("Fixed problem grid layout")
else:
    print("Could not find the grid layout block in style.css. Maybe it was modified?")

