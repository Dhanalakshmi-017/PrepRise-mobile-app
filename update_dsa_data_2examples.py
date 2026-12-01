import json

# Generate 40 DSA problems with exactly 2 examples, small constraints, structured testcases, and code solutions
with open('dsa_data.json', 'r', encoding='utf-8') as f:
    existing_data = json.load(f)

updated_data = {}

for pid_str, prob in existing_data.items():
    pid = int(pid_str)
    # Keep only 2 examples
    examples = prob.get("examples", [])[:2]
    
    # Small constraints: max 2 constraints
    constraints = prob.get("constraints", [])[:2]
    
    # Clean structured test cases for Case 1 and Case 2
    test_cases = []
    for idx, ex in enumerate(examples):
        inp = ex.get("input", "")
        out = ex.get("output", "")
        # Parse into clean display lines
        # e.g., "nums = [2,7,11,15], target = 9" -> [("nums =", "[2, 7, 11, 15]"), ("target =", "9")]
        test_cases.append({
            "caseNum": idx + 1,
            "rawInput": inp,
            "expectedOutput": out,
            "explanation": ex.get("explanation", "")
        })
    
    # Realistic solution code for Java, Python, C
    starter_code = prob.get("starterCode", {})
    
    # Custom twoSum code for Problem 1 like Screenshot 2
    if pid == 1:
        starter_code["java"] = """class Solution {
    public int[] twoSum(int[] nums, int target) {
        for (int i = 0; i < nums.length; i++) {
            for (int j = i + 1; j < nums.length; j++) {
                if (nums[i] + nums[j] == target) {
                    return new int[]{i, j};
                }
            }
        }
        return new int[]{};
    }
}"""
        starter_code["python"] = """class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen = {}
        for i, num in enumerate(nums):
            diff = target - num
            if diff in seen:
                return [seen[diff], i]
            seen[num] = i
        return []"""
        starter_code["c"] = """#include <stdio.h>
#include <stdlib.h>

int* twoSum(int* nums, int numsSize, int target, int* returnSize) {
    int* res = (int*)malloc(2 * sizeof(int));
    *returnSize = 2;
    for (int i = 0; i < numsSize; i++) {
        for (int j = i + 1; j < numsSize; j++) {
            if (nums[i] + nums[j] == target) {
                res[0] = i; res[1] = j;
                return res;
            }
        }
    }
    *returnSize = 0;
    return NULL;
}"""

    updated_data[pid] = {
        "title": prob["title"],
        "difficulty": prob["difficulty"],
        "topic": prob["topic"],
        "description": prob["description"],
        "examples": examples,
        "constraints": constraints,
        "testCases": test_cases,
        "starterCode": starter_code
    }

with open('dsa_data.json', 'w', encoding='utf-8') as f:
    json.dump(updated_data, f, indent=2)

print("Updated dsa_data.json with 2 examples, small constraints, and structured testcases!")
