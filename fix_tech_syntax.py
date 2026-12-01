with open("app.js", "r", encoding="utf-8") as f:
    code = f.read()

# Fix multi-line string in exEl
bad_str = 'if (exEl) exEl.textContent = prob.example || "Input: nums = [1, 2, 3]\nOutput: 2";'
good_str = 'if (exEl) exEl.textContent = prob.example || `Input: nums = [1, 2, 3]\\nOutput: 2`;'
code = code.replace(bad_str, good_str)

# Fix templates with backticks
bad_templates = '''  const templates = (prob && prob.codeTemplate) ? prob.codeTemplate : {
    python: "def solution(nums):\\n    # Write your solution here\\n    pass\\n",
    javascript: "function solution(nums) {\\n    // Write your solution here\\n}\\n",
    java: "class Solution {\\n    public int solution(int[] nums) {\\n        // Write your solution here\\n        return 0;\\n    }\\n}\\n",
    c: "int solution(int* nums, int numsSize) {\\n    // Write your solution here\\n    return 0;\\n}\\n",
    cpp: "int solution(vector<int>& nums) {\\n    // Write your solution here\\n    return 0;\\n}\\n"
  };'''

good_templates = '''  const templates = (prob && prob.codeTemplate) ? prob.codeTemplate : {
    python: `def solution(nums):\\n    # Write your solution here\\n    pass\\n`,
    javascript: `function solution(nums) {\\n    // Write your solution here\\n}\\n`,
    java: `class Solution {\\n    public int solution(int[] nums) {\\n        // Write your solution here\\n        return 0;\\n    }\\n}\\n`,
    c: `int solution(int* nums, int numsSize) {\\n    // Write your solution here\\n    return 0;\\n}\\n`,
    cpp: `int solution(vector<int>& nums) {\\n    // Write your solution here\\n    return 0;\\n}\\n`
  };'''

code = code.replace(bad_templates, good_templates)

with open("app.js", "w", encoding="utf-8") as f:
    f.write(code)

print("Fixed syntax strings in app.js!")
