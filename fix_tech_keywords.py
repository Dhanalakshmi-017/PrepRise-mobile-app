with open("tech_interview_service.py", "r", encoding="utf-8") as f:
    code = f.read()

# Replace json true/false/null with Python True/False/None in the dict definition
# Be careful to only replace unquoted true/false/null
code = code.replace(': true,', ': True,')
code = code.replace(': true\n', ': True\n')
code = code.replace(': false,', ': False,')
code = code.replace(': false\n', ': False\n')
code = code.replace(': null,', ': None,')
code = code.replace(': null\n', ': None\n')

with open("tech_interview_service.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Fixed boolean keywords in tech_interview_service.py!")
