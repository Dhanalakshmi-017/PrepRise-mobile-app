with open("tech_interview_service.py", "r", encoding="utf-8") as f:
    code = f.read()

old_py_runner = """try:
    if 'findSecondLargest' in globals():
        res = findSecondLargest({repr(inp)})
    elif 'isValid' in globals():
        res = isValid({repr(inp)})
    else:
        res = None"""

new_py_runner = """try:
    inp_val = {repr(inp)}
    if 'findSecondLargest' in globals():
        res = findSecondLargest(inp_val)
    elif 'isValid' in globals():
        res = isValid(inp_val)
    elif 'twoSum' in globals():
        if isinstance(inp_val, dict):
            res = twoSum(inp_val.get('nums', []), inp_val.get('target', 0))
        else:
            res = twoSum(*inp_val)
    elif 'solution' in globals():
        res = solution(inp_val)
    else:
        res = None"""

old_js_runner = """    if (typeof findSecondLargest === 'function') {
        res = findSecondLargest({json.dumps(inp)});
    } else if (typeof isValid === 'function') {
        res = isValid({json.dumps(inp)});
    }"""

new_js_runner = """    const inpVal = {json.dumps(inp)};
    if (typeof findSecondLargest === 'function') {
        res = findSecondLargest(inpVal);
    } else if (typeof isValid === 'function') {
        res = isValid(inpVal);
    } else if (typeof twoSum === 'function') {
        res = (typeof inpVal === 'object' && inpVal.nums) ? twoSum(inpVal.nums, inpVal.target) : twoSum(...inpVal);
    } else if (typeof solution === 'function') {
        res = solution(inpVal);
    }"""

code = code.replace(old_py_runner, new_py_runner)
code = code.replace(old_js_runner, new_js_runner)

with open("tech_interview_service.py", "w", encoding="utf-8") as f:
    f.write(code)

print("Updated runCodeEvaluation in tech_interview_service.py!")
