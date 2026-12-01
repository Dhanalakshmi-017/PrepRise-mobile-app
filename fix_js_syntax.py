with open("app.js", "r", encoding="utf-8") as f:
    js = f.read()

# Replace the specific IDE logic variable
js = js.replace("let timerInterval = null;\nlet timeRemaining = 1800;", "let dsaTimerInterval = null;\nlet timeRemaining = 1800;")
js = js.replace("clearInterval(timerInterval);", "clearInterval(dsaTimerInterval);")
js = js.replace("timerInterval = setInterval(() => {", "dsaTimerInterval = setInterval(() => {")

with open("app.js", "w", encoding="utf-8") as f:
    f.write(js)

print("Fixed syntax error")
