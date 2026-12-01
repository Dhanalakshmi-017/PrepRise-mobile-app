with open("app.js", "r", encoding="utf-8") as f:
    content = f.read()

# Fix the duplicate category key
content = content.replace("category: category:", "category:")

with open("app.js", "w", encoding="utf-8") as f:
    f.write(content)
print("Fixed syntax error in app.js")
