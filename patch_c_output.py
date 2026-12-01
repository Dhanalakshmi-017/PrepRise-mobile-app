import re

outputs = [
    "Enter a number: 4\\nEven",
    "Enter three numbers: 10 25 15\\nLargest = 25",
    "Enter a number: -5\\nNegative",
    "Enter a number: 7\\nPrime",
    "Enter a number: 5\\nFactorial = 120",
    "Enter number of terms: 5\\n0 1 1 2 3 ",
    "Enter a number: 123\\nReverse = 321",
    "Enter a number: 121\\nPalindrome",
    "Enter a number: 123\\nSum = 6",
    "Enter a number: 153\\nArmstrong Number",
    "Enter size: 3\\nEnter elements: 10 20 30\\nLargest = 30",
    "Enter size: 3\\n10 20 30\\nSmallest = 10",
    "Enter size: 3\\n1 2 3\\nSum = 6",
    "Enter size: 3\\n3 1 2\\nSorted array: 1 2 3 ",
    "Enter size: 3\\n10 20 30\\nEnter element to search: 20\\nElement found at position 2",
    "Enter a string: Hello\\nLength = 5",
    "Enter a string: Hello\\nolleH",
    "Enter a string: madam\\nPalindrome",
    "Enter a number: 5\\nFactorial = 120",
    "Enter a number: 5\\nFactorial = 120",
    "Enter two numbers: 10 20\\nAfter swapping: 20 10",
    "Enter two numbers: 10 20\\nSum = 30",
    "Enter roll number: 1\\nEnter name: John\\nEnter marks: 85.5\\n\\nStudent Details\\nRoll No: 1\\nName: John\\nMarks: 85.50",
    "Enter rows and columns: 2 2\\nEnter first matrix:\\n1 2\\n3 4\\nEnter second matrix:\\n5 6\\n7 8\\nResult:\\n6 8 \\n10 12 ",
    "\\n1. Push\\n2. Pop\\n3. Display\\n4. Exit\\nEnter choice: 1\\nEnter value: 10\\nElement pushed"
]

with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

# We need to find the `cInterviewQuestions` array and add outputs.
# Let's parse it block by block
pattern = r'(id:\s*(\d+),.*?category:\s*"[^"]*")\s*\}'

def repl(match):
    content = match.group(1)
    q_id = int(match.group(2))
    output_str = outputs[q_id - 1]
    # Add output property right after category or at the end
    new_content = content + f',\n    output: "{output_str}"'
    return new_content + "\n  }"

# We only want to apply this to the cInterviewQuestions array
# Let's split by 'const cInterviewQuestions = [' and run regex on the second part
parts = app_js.split('const cInterviewQuestions = [')
if len(parts) > 1:
    second_part = parts[1]
    # Replace in second part
    new_second_part = re.sub(pattern, repl, second_part, flags=re.DOTALL)
    new_app_js = parts[0] + 'const cInterviewQuestions = [' + new_second_part
    with open("app.js", "w", encoding="utf-8") as f:
        f.write(new_app_js)
    print("Successfully added output properties to cInterviewQuestions.")
else:
    print("Could not find cInterviewQuestions array in app.js")

# Now update the HTML generation inside app.js for C interview to include the output box
html_replace_target = r'<pre class="interview-code-content"><code>\$\{escapeHtml\(q\.code\)\}</code></pre>'
html_replacement = r'''<pre class="interview-code-content"><code>${escapeHtml(q.code)}</code></pre>
            ${q.output ? `
              <div class="interview-code-output">
                <span class="output-label">Output:</span> ${escapeHtml(q.output)}
              </div>
            ` : ''}'''

with open("app.js", "r", encoding="utf-8") as f:
    app_js = f.read()

# Because there are two such blocks (Python and C), we can just replace all of them
# Wait, Python already has it!
# Let's just find the one in renderCInterviewList
# Let's just use string replace on the exact template literal part if it's missing
if html_replacement not in app_js:
    # Find the C-specific part
    c_func_start = app_js.find('function renderCInterviewList')
    c_func_end = app_js.find('container.innerHTML = html', c_func_start)
    if c_func_start != -1 and c_func_end != -1:
        c_func_block = app_js[c_func_start:c_func_end]
        if html_replace_target in c_func_block:
            new_c_func_block = c_func_block.replace(html_replace_target, html_replacement)
            app_js = app_js[:c_func_start] + new_c_func_block + app_js[c_func_end:]
            with open("app.js", "w", encoding="utf-8") as f:
                f.write(app_js)
            print("Successfully updated renderCInterviewList with output HTML.")
        else:
            print("Target HTML string not found in renderCInterviewList.")
else:
    print("HTML replacement already exists or not needed.")

