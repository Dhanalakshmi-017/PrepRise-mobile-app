# Create complete dataset for all 40 DSA problems
import json

dsa_details = {
    1: {
        "title": "Two Sum",
        "difficulty": "Easy",
        "topic": "Array",
        "description": "You are given an array of integers <code>nums</code> and an integer <code>target</code>. Return indices of the two numbers such that they add up to <code>target</code>.<br><br>You may assume that each input would have <strong>exactly one solution</strong>, and you may not use the same element twice.<br><br>You can return the answer in any order.",
        "examples": [
            {
                "input": "nums = [2,7,11,15], target = 9",
                "output": "[0,1]",
                "explanation": "Because nums[0] + nums[1] == 9, we return [0, 1]."
            },
            {
                "input": "nums = [3,2,4], target = 6",
                "output": "[1,2]",
                "explanation": "Because nums[1] + nums[2] == 6, we return [1, 2]."
            },
            {
                "input": "nums = [3,3], target = 6",
                "output": "[0,1]",
                "explanation": "Because nums[0] + nums[1] == 6, we return [0, 1]."
            }
        ],
        "constraints": [
            "2 <= nums.length <= 10^4",
            "-10^9 <= nums[i] <= 10^9",
            "-10^9 <= target <= 10^9",
            "Only one valid answer exists."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int[] twoSum(int[] nums, int target) {\n        // Your code here\n        return new int[]{};\n    }\n}",
            "python": "class Solution:\n    def twoSum(self, nums: list[int], target: int) -> list[int]:\n        # Your code here\n        return []",
            "c": "#include <stdio.h>\n\nint* twoSum(int* nums, int numsSize, int target, int* returnSize) {\n    // Your code here\n    *returnSize = 2;\n    return nums;\n}"
        }
    },
    2: {
        "title": "Maximum Subarray",
        "difficulty": "Medium",
        "topic": "Array",
        "description": "Given an integer array <code>nums</code>, find the subarray with the largest sum, and return <em>its sum</em>.",
        "examples": [
            {
                "input": "nums = [-2,1,-3,4,-1,2,1,-5,4]",
                "output": "6",
                "explanation": "The subarray [4,-1,2,1] has the largest sum 6."
            },
            {
                "input": "nums = [1]",
                "output": "1",
                "explanation": "The subarray [1] has the largest sum 1."
            },
            {
                "input": "nums = [5,4,-1,7,8]",
                "output": "23",
                "explanation": "The subarray [5,4,-1,7,8] has the largest sum 23."
            }
        ],
        "constraints": [
            "1 <= nums.length <= 10^5",
            "-10^4 <= nums[i] <= 10^4"
        ],
        "starterCode": {
            "java": "class Solution {\n    public int maxSubArray(int[] nums) {\n        // Kadane's Algorithm\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def maxSubArray(self, nums: list[int]) -> int:\n        # Kadane's Algorithm\n        return 0",
            "c": "#include <stdio.h>\n\nint maxSubArray(int* nums, int numsSize) {\n    // Kadane's Algorithm\n    return 0;\n}"
        }
    },
    3: {
        "title": "Product of Array Except Self",
        "difficulty": "Medium",
        "topic": "Array",
        "description": "Given an integer array <code>nums</code>, return an array <code>answer</code> such that <code>answer[i]</code> is equal to the product of all the elements of <code>nums</code> except <code>nums[i]</code>.<br><br>The product of any prefix or suffix of <code>nums</code> is guaranteed to fit in a <strong>32-bit</strong> integer.<br><br>You must write an algorithm that runs in <code>O(n)</code> time and without using the division operation.",
        "examples": [
            {
                "input": "nums = [1,2,3,4]",
                "output": "[24,12,8,6]",
                "explanation": "Each element is replaced with the product of all other elements."
            },
            {
                "input": "nums = [-1,1,0,-3,3]",
                "output": "[0,0,9,0,0]",
                "explanation": "Elements without 0 multiply to 9; others contain zero factor."
            },
            {
                "input": "nums = [2,3,5,0]",
                "output": "[0,0,0,30]",
                "explanation": "Only the index with 0 gets non-zero product."
            }
        ],
        "constraints": [
            "2 <= nums.length <= 10^5",
            "-30 <= nums[i] <= 30"
        ],
        "starterCode": {
            "java": "class Solution {\n    public int[] productExceptSelf(int[] nums) {\n        return new int[nums.length];\n    }\n}",
            "python": "class Solution:\n    def productExceptSelf(self, nums: list[int]) -> list[int]:\n        return []",
            "c": "int* productExceptSelf(int* nums, int numsSize, int* returnSize) {\n    *returnSize = numsSize;\n    return nums;\n}"
        }
    },
    4: {
        "title": "Merge Intervals",
        "difficulty": "Medium",
        "topic": "Array",
        "description": "Given an array of <code>intervals</code> where <code>intervals[i] = [start_i, end_i]</code>, merge all overlapping intervals, and return <em>an array of the non-overlapping intervals that cover all the intervals in the input</em>.",
        "examples": [
            {
                "input": "intervals = [[1,3],[2,6],[8,10],[15,18]]",
                "output": "[[1,6],[8,10],[15,18]]",
                "explanation": "Since intervals [1,3] and [2,6] overlap, merge them into [1,6]."
            },
            {
                "input": "intervals = [[1,4],[4,5]]",
                "output": "[[1,5]]",
                "explanation": "Intervals [1,4] and [4,5] are considered overlapping."
            },
            {
                "input": "intervals = [[6,8],[1,9],[2,4],[4,7]]",
                "output": "[[1,9]]",
                "explanation": "Interval [1,9] subsumes all other intervals."
            }
        ],
        "constraints": [
            "1 <= intervals.length <= 10^4",
            "intervals[i].length == 2",
            "0 <= start_i <= end_i <= 10^4"
        ],
        "starterCode": {
            "java": "class Solution {\n    public int[][] merge(int[][] intervals) {\n        return intervals;\n    }\n}",
            "python": "class Solution:\n    def merge(self, intervals: list[list[int]]) -> list[list[int]]:\n        return []",
            "c": "int** merge(int** intervals, int intervalsSize, int* intervalsColSize, int* returnSize, int** returnColumnSizes) {\n    return intervals;\n}"
        }
    },
    5: {
        "title": "Trapping Rain Water",
        "difficulty": "Hard",
        "topic": "Array",
        "description": "Given <code>n</code> non-negative integers representing an elevation map where the width of each bar is <code>1</code>, compute how much water it can trap after raining.",
        "examples": [
            {
                "input": "height = [0,1,0,2,1,0,1,3,2,1,2,1]",
                "output": "6",
                "explanation": "The above elevation map is represented by array [0,1,0,2,1,0,1,3,2,1,2,1]. In this case, 6 units of rain water are trapped."
            },
            {
                "input": "height = [4,2,0,3,2,5]",
                "output": "9",
                "explanation": "9 units of rain water are trapped between bars."
            },
            {
                "input": "height = [3,0,2,0,4]",
                "output": "7",
                "explanation": "7 units of rain water are trapped."
            }
        ],
        "constraints": [
            "n == height.length",
            "1 <= n <= 2 * 10^4",
            "0 <= height[i] <= 10^5"
        ],
        "starterCode": {
            "java": "class Solution {\n    public int trap(int[] height) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def trap(self, height: list[int]) -> int:\n        return 0",
            "c": "int trap(int* height, int heightSize) {\n    return 0;\n}"
        }
    },
    6: {
        "title": "Valid Anagram",
        "difficulty": "Easy",
        "topic": "String",
        "description": "Given two strings <code>s</code> and <code>t</code>, return <code>true</code> if <code>t</code> is an anagram of <code>s</code>, and <code>false</code> otherwise.<br><br>An <strong>Anagram</strong> is a word or phrase formed by rearranging the letters of a different word or phrase, typically using all the original letters exactly once.",
        "examples": [
            {
                "input": "s = \"anagram\", t = \"nagaram\"",
                "output": "true",
                "explanation": "Both strings contain the exact same frequency of characters."
            },
            {
                "input": "s = \"rat\", t = \"car\"",
                "output": "false",
                "explanation": "The characters do not match."
            },
            {
                "input": "s = \"listen\", t = \"silent\"",
                "output": "true",
                "explanation": "All letters match exactly when rearranged."
            }
        ],
        "constraints": [
            "1 <= s.length, t.length <= 5 * 10^4",
            "s and t consist of lowercase English letters."
        ],
        "starterCode": {
            "java": "class Solution {\n    public boolean isAnagram(String s, String t) {\n        return false;\n    }\n}",
            "python": "class Solution:\n    def isAnagram(self, s: str, t: str) -> bool:\n        return False",
            "c": "#include <stdbool.h>\n\nbool isAnagram(char* s, char* t) {\n    return false;\n}"
        }
    },
    7: {
        "title": "Longest Substring Without Repeating Characters",
        "difficulty": "Medium",
        "topic": "String",
        "description": "Given a string <code>s</code>, find the length of the <strong>longest substring</strong> without repeating characters.",
        "examples": [
            {
                "input": "s = \"abcabcbb\"",
                "output": "3",
                "explanation": "The answer is \"abc\", with the length of 3."
            },
            {
                "input": "s = \"bbbbb\"",
                "output": "1",
                "explanation": "The answer is \"b\", with the length of 1."
            },
            {
                "input": "s = \"pwwkew\"",
                "output": "3",
                "explanation": "The answer is \"wke\", with the length of 3. Notice \"pwke\" is a subsequence and not a substring."
            }
        ],
        "constraints": [
            "0 <= s.length <= 5 * 10^4",
            "s consists of English letters, digits, symbols and spaces."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int lengthOfLongestSubstring(String s) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def lengthOfLongestSubstring(self, s: str) -> int:\n        return 0",
            "c": "int lengthOfLongestSubstring(char* s) {\n    return 0;\n}"
        }
    },
    8: {
        "title": "Valid Palindrome",
        "difficulty": "Easy",
        "topic": "String",
        "description": "A phrase is a <strong>palindrome</strong> if, after converting all uppercase letters into lowercase letters and removing all non-alphanumeric characters, it reads the same forward and backward. Alphanumeric characters include letters and numbers.<br><br>Given a string <code>s</code>, return <code>true</code> if it is a palindrome, or <code>false</code> otherwise.",
        "examples": [
            {
                "input": "s = \"A man, a plan, a canal: Panama\"",
                "output": "true",
                "explanation": "\"amanaplanacanalpanama\" is a palindrome."
            },
            {
                "input": "s = \"race a car\"",
                "output": "false",
                "explanation": "\"raceacar\" is not a palindrome."
            },
            {
                "input": "s = \" \"",
                "output": "true",
                "explanation": "s is an empty string \"\" after removing non-alphanumeric characters. An empty string reads the same forward and backward."
            }
        ],
        "constraints": [
            "1 <= s.length <= 2 * 10^5",
            "s consists only of printable ASCII characters."
        ],
        "starterCode": {
            "java": "class Solution {\n    public boolean isPalindrome(String s) {\n        return false;\n    }\n}",
            "python": "class Solution:\n    def isPalindrome(self, s: str) -> bool:\n        return False",
            "c": "#include <stdbool.h>\n\nbool isPalindrome(char* s) {\n    return false;\n}"
        }
    },
    9: {
        "title": "Longest Palindromic Substring",
        "difficulty": "Medium",
        "topic": "String",
        "description": "Given a string <code>s</code>, return <em>the longest palindromic substring</em> in <code>s</code>.",
        "examples": [
            {
                "input": "s = \"babad\"",
                "output": "\"bab\"",
                "explanation": "\"aba\" is also a valid answer."
            },
            {
                "input": "s = \"cbbd\"",
                "output": "\"bb\"",
                "explanation": "\"bb\" is the longest palindrome."
            },
            {
                "input": "s = \"racecar\"",
                "output": "\"racecar\"",
                "explanation": "The entire string is a palindrome."
            }
        ],
        "constraints": [
            "1 <= s.length <= 1000",
            "s consist of only digits and English letters."
        ],
        "starterCode": {
            "java": "class Solution {\n    public String longestPalindrome(String s) {\n        return \"\";\n    }\n}",
            "python": "class Solution:\n    def longestPalindrome(self, s: str) -> str:\n        return \"\"",
            "c": "char* longestPalindrome(char* s) {\n    return \"\";\n}"
        }
    },
    10: {
        "title": "String to Integer (atoi)",
        "difficulty": "Medium",
        "topic": "String",
        "description": "Implement the <code>myAtoi(string s)</code> function, which converts a string to a 32-bit signed integer.<br><br>The algorithm reads leading whitespace, considers sign '+' or '-', reads digits until non-digit character, and clamps within [-2^31, 2^31 - 1].",
        "examples": [
            {
                "input": "s = \"42\"",
                "output": "42",
                "explanation": "The parsed integer is 42."
            },
            {
                "input": "s = \"   -042\"",
                "output": "-42",
                "explanation": "Leading spaces ignored, negative sign applied."
            },
            {
                "input": "s = \"1337c0d3\"",
                "output": "1337",
                "explanation": "Reading stops at first non-digit 'c'."
            }
        ],
        "constraints": [
            "0 <= s.length <= 200",
            "s consists of English letters, digits, ' ', '+', '-', and '.'."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int myAtoi(String s) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def myAtoi(self, s: str) -> int:\n        return 0",
            "c": "int myAtoi(char* s) {\n    return 0;\n}"
        }
    },
    11: {
        "title": "Valid Parentheses",
        "difficulty": "Easy",
        "topic": "Stack",
        "description": "Given a string <code>s</code> containing just the characters <code>'('</code>, <code>')'</code>, <code>'{'</code>, <code>'}'</code>, <code>'['</code> and <code>']'</code>, determine if the input string is valid.<br><br>An input string is valid if:<br>1. Open brackets must be closed by the same type of brackets.<br>2. Open brackets must be closed in the correct order.<br>3. Every close bracket has a corresponding open bracket of the same type.",
        "examples": [
            {
                "input": "s = \"()\"",
                "output": "true",
                "explanation": "The parenthesis pair is correctly closed."
            },
            {
                "input": "s = \"()[]{}\"",
                "output": "true",
                "explanation": "All three pairs of brackets are properly formatted."
            },
            {
                "input": "s = \"(]\"",
                "output": "false",
                "explanation": "Bracket types do not match."
            }
        ],
        "constraints": [
            "1 <= s.length <= 10^4",
            "s consists of parentheses only '()[]{}'."
        ],
        "starterCode": {
            "java": "class Solution {\n    public boolean isValid(String s) {\n        return false;\n    }\n}",
            "python": "class Solution:\n    def isValid(self, s: str) -> bool:\n        return False",
            "c": "#include <stdbool.h>\n\nbool isValid(char* s) {\n    return false;\n}"
        }
    },
    12: {
        "title": "Min Stack",
        "difficulty": "Medium",
        "topic": "Stack",
        "description": "Design a stack that supports push, pop, top, and retrieving the minimum element in constant time <code>O(1)</code>.<br><br>Implement the <code>MinStack</code> class with <code>push(val)</code>, <code>pop()</code>, <code>top()</code>, and <code>getMin()</code>.",
        "examples": [
            {
                "input": "[\"MinStack\",\"push\",\"push\",\"push\",\"getMin\",\"pop\",\"top\",\"getMin\"]\n[[],[-2],[0],[-3],[],[],[],[]]",
                "output": "[null,null,null,null,-3,null,0,-2]",
                "explanation": "MinStack minStack = new MinStack();\nminStack.push(-2);\nminStack.push(0);\nminStack.push(-3);\nminStack.getMin(); // return -3\nminStack.pop();\nminStack.top();    // return 0\nminStack.getMin(); // return -2"
            },
            {
                "input": "[\"MinStack\",\"push\",\"getMin\"]\n[[],[5],[]]",
                "output": "[null,null,5]",
                "explanation": "Minimum of single element is 5."
            },
            {
                "input": "[\"MinStack\",\"push\",\"push\",\"getMin\"]\n[[],[1],[2],[]]",
                "output": "[null,null,null,1]",
                "explanation": "getMin returns 1."
            }
        ],
        "constraints": [
            "-2^31 <= val <= 2^31 - 1",
            "Methods pop, top and getMin operations will always be called on non-empty stacks."
        ],
        "starterCode": {
            "java": "class MinStack {\n    public MinStack() {}\n    public void push(int val) {}\n    public void pop() {}\n    public int top() { return 0; }\n    public int getMin() { return 0; }\n}",
            "python": "class MinStack:\n    def __init__(self):\n        pass\n    def push(self, val: int) -> None:\n        pass\n    def pop(self) -> None:\n        pass\n    def top(self) -> int:\n        return 0\n    def getMin(self) -> int:\n        return 0",
            "c": "typedef struct {\n    \n} MinStack;\n\nMinStack* minStackCreate() {\n    return NULL;\n}"
        }
    },
    13: {
        "title": "Next Greater Element",
        "difficulty": "Medium",
        "topic": "Stack",
        "description": "The <strong>next greater element</strong> of some element <code>x</code> in an array is the first greater element that is to the right of <code>x</code> in the same array.<br><br>You are given two distinct 0-indexed integer arrays <code>nums1</code> and <code>nums2</code>, where <code>nums1</code> is a subset of <code>nums2</code>. Find the next greater element for each value in <code>nums1</code>.",
        "examples": [
            {
                "input": "nums1 = [4,1,2], nums2 = [1,3,4,2]",
                "output": "[-1,3,-1]",
                "explanation": "For 4, no greater element to right (-1). For 1, next is 3. For 2, none (-1)."
            },
            {
                "input": "nums1 = [2,4], nums2 = [1,2,3,4]",
                "output": "[3,-1]",
                "explanation": "For 2, next is 3. For 4, no greater element exists (-1)."
            },
            {
                "input": "nums1 = [1,3,5], nums2 = [6,5,4,3,2,1,7]",
                "output": "[7,7,7]",
                "explanation": "7 is to the right of all three values."
            }
        ],
        "constraints": [
            "1 <= nums1.length <= nums2.length <= 1000",
            "0 <= nums1[i], nums2[i] <= 10^4",
            "All integers in nums1 and nums2 are unique."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int[] nextGreaterElement(int[] nums1, int[] nums2) {\n        return new int[]{};\n    }\n}",
            "python": "class Solution:\n    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:\n        return []",
            "c": "int* nextGreaterElement(int* nums1, int nums1Size, int* nums2, int nums2Size, int* returnSize) {\n    *returnSize = nums1Size;\n    return nums1;\n}"
        }
    },
    14: {
        "title": "Evaluate Reverse Polish Notation",
        "difficulty": "Medium",
        "topic": "Stack",
        "description": "You are given an array of strings <code>tokens</code> that represents an arithmetic expression in a <strong>Reverse Polish Notation</strong>.<br><br>Evaluate the expression. Return <em>an integer that represents the value of the expression</em>. Valid operators are <code>'+'</code>, <code>'-'</code>, <code>'*'</code>, and <code>'/'</code>.",
        "examples": [
            {
                "input": "tokens = [\"2\",\"1\",\"+\",\"3\",\"*\"]",
                "output": "9",
                "explanation": "((2 + 1) * 3) = 9"
            },
            {
                "input": "tokens = [\"4\",\"13\",\"5\",\"/\",\"+\"]",
                "output": "6",
                "explanation": "(4 + (13 / 5)) = 6"
            },
            {
                "input": "tokens = [\"10\",\"6\",\"9\",\"3\",\"+\",\"-11\",\"*\",\"/\",\"*\",\"17\",\"+\",\"5\",\"+\"]",
                "output": "22",
                "explanation": "Evaluates to 22."
            }
        ],
        "constraints": [
            "1 <= tokens.length <= 10^4",
            "tokens[i] is either an operator or an integer in range [-200, 200]."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int evalRPN(String[] tokens) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def evalRPN(self, tokens: list[str]) -> int:\n        return 0",
            "c": "int evalRPN(char** tokens, int tokensSize) {\n    return 0;\n}"
        }
    },
    15: {
        "title": "Largest Rectangle in Histogram",
        "difficulty": "Hard",
        "topic": "Stack",
        "description": "Given an array of integers <code>heights</code> representing the histogram's bar height where the width of each bar is <code>1</code>, return <em>the area of the largest rectangle in the histogram</em>.",
        "examples": [
            {
                "input": "heights = [2,1,5,6,2,3]",
                "output": "10",
                "explanation": "The largest rectangle has area = 10 units (formed by heights 5 and 6)."
            },
            {
                "input": "heights = [2,4]",
                "output": "4",
                "explanation": "The largest rectangle has area = 4 units."
            },
            {
                "input": "heights = [1,1,1,1,1]",
                "output": "5",
                "explanation": "The entire width of 5 bars of height 1 gives area 5."
            }
        ],
        "constraints": [
            "1 <= heights.length <= 10^5",
            "0 <= heights[i] <= 10^4"
        ],
        "starterCode": {
            "java": "class Solution {\n    public int largestRectangleArea(int[] heights) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def largestRectangleArea(self, heights: list[int]) -> int:\n        return 0",
            "c": "int largestRectangleArea(int* heights, int heightsSize) {\n    return 0;\n}"
        }
    },
    16: {
        "title": "Implement Queue Using Array",
        "difficulty": "Easy",
        "topic": "Queue",
        "description": "Implement a First In First Out (FIFO) queue using a standard fixed-size array. Support <code>enqueue(x)</code>, <code>dequeue()</code>, <code>peek()</code>, and <code>isEmpty()</code>.",
        "examples": [
            {
                "input": "enqueue(1), enqueue(2), peek(), dequeue(), isEmpty()",
                "output": "peek: 1, dequeue: 1, isEmpty: false",
                "explanation": "Element 1 is dequeued first, leaving 2 in the queue."
            },
            {
                "input": "enqueue(10), dequeue(), isEmpty()",
                "output": "dequeue: 10, isEmpty: true",
                "explanation": "Queue is empty after removing its only element."
            },
            {
                "input": "enqueue(3), enqueue(5), peek()",
                "output": "peek: 3",
                "explanation": "First element remains 3."
            }
        ],
        "constraints": [
            "Array size <= 1000",
            "Calls to dequeue and peek are valid."
        ],
        "starterCode": {
            "java": "class MyQueue {\n    public MyQueue() {}\n    public void push(int x) {}\n    public int pop() { return 0; }\n    public int peek() { return 0; }\n    public boolean empty() { return true; }\n}",
            "python": "class MyQueue:\n    def __init__(self):\n        pass\n    def push(self, x: int) -> None:\n        pass\n    def pop(self) -> int:\n        return 0\n    def peek() -> int:\n        return 0\n    def empty() -> bool:\n        return True",
            "c": "typedef struct {\n    \n} MyQueue;\n\nMyQueue* myQueueCreate() {\n    return NULL;\n}"
        }
    },
    17: {
        "title": "Implement Circular Queue",
        "difficulty": "Medium",
        "topic": "Queue",
        "description": "Design your implementation of the circular queue. The circular queue is a linear data structure in which the operations are performed based on FIFO (First In First Out) principle and the last position is connected back to the first position to make a circle.",
        "examples": [
            {
                "input": "MyCircularQueue(3), enQueue(1), enQueue(2), enQueue(3), Rear(), isFull()",
                "output": "true, true, true, 3, true",
                "explanation": "Circular queue stores 3 elements and reports full."
            },
            {
                "input": "MyCircularQueue(2), enQueue(5), deQueue(), isEmpty()",
                "output": "true, true, true",
                "explanation": "Queue becomes empty after dequeue."
            },
            {
                "input": "MyCircularQueue(1), enQueue(7), Front()",
                "output": "true, 7",
                "explanation": "Front element is 7."
            }
        ],
        "constraints": [
            "1 <= k <= 1000",
            "0 <= value <= 1000"
        ],
        "starterCode": {
            "java": "class MyCircularQueue {\n    public MyCircularQueue(int k) {}\n    public boolean enQueue(int value) { return false; }\n    public boolean deQueue() { return false; }\n    public int Front() { return -1; }\n    public int Rear() { return -1; }\n    public boolean isEmpty() { return true; }\n    public boolean isFull() { return false; }\n}",
            "python": "class MyCircularQueue:\n    def __init__(self, k: int):\n        pass\n    def enQueue(self, value: int) -> bool:\n        return False\n    def deQueue(self) -> bool:\n        return False\n    def Front(self) -> int:\n        return -1\n    def Rear(self) -> int:\n        return -1",
            "c": "typedef struct {\n} MyCircularQueue;\n\nMyCircularQueue* myCircularQueueCreate(int k) {\n    return NULL;\n}"
        }
    },
    18: {
        "title": "Queue Using Two Stacks",
        "difficulty": "Medium",
        "topic": "Queue",
        "description": "Implement a first in first out (FIFO) queue using only two stacks. The implemented queue should support all the functions of a normal queue (<code>push</code>, <code>peek</code>, <code>pop</code>, and <code>empty</code>).",
        "examples": [
            {
                "input": "push(1), push(2), peek(), pop(), empty()",
                "output": "peek: 1, pop: 1, empty: false",
                "explanation": "Two stacks transfer elements to maintain FIFO order."
            },
            {
                "input": "push(9), pop(), empty()",
                "output": "pop: 9, empty: true",
                "explanation": "Pops the element and queue becomes empty."
            },
            {
                "input": "push(4), push(8), pop()",
                "output": "pop: 4",
                "explanation": "First element entered 4 is popped first."
            }
        ],
        "constraints": [
            "1 <= x <= 9",
            "At most 100 calls will be made to push, pop, peek, and empty."
        ],
        "starterCode": {
            "java": "class MyQueue {\n    public void push(int x) {}\n    public int pop() { return 0; }\n    public int peek() { return 0; }\n    public boolean empty() { return true; }\n}",
            "python": "class MyQueue:\n    def __init__(self):\n        pass\n    def push(self, x: int) -> None:\n        pass\n    def pop(self) -> int:\n        return 0\n    def peek(self) -> int:\n        return 0",
            "c": "typedef struct {} MyQueue;\nMyQueue* myQueueCreate() { return NULL; }"
        }
    },
    19: {
        "title": "First Non-Repeating Character in a Stream",
        "difficulty": "Medium",
        "topic": "Queue",
        "description": "Given an input stream of characters, find the first non-repeating character each time a character is inserted to the stream. If no non-repeating character is found, output '#'.",
        "examples": [
            {
                "input": "stream = \"a a b c\"",
                "output": "\"a # b b\"",
                "explanation": "First char 'a' is non-repeating. Second 'a' repeats, so '#'. Then 'b' arrives."
            },
            {
                "input": "stream = \"z z z\"",
                "output": "\"z # #\"",
                "explanation": "'z' repeats after first appearance."
            },
            {
                "input": "stream = \"a b c b\"",
                "output": "\"a a a a\"",
                "explanation": "'a' remains the first unique character throughout."
            }
        ],
        "constraints": [
            "1 <= stream.length <= 10^5",
            "stream consists of lowercase characters."
        ],
        "starterCode": {
            "java": "class Solution {\n    public String firstNonRepeating(String stream) {\n        return \"\";\n    }\n}",
            "python": "class Solution:\n    def firstNonRepeating(self, stream: str) -> str:\n        return \"\"",
            "c": "char* firstNonRepeating(char* stream) {\n    return \"\";\n}"
        }
    },
    20: {
        "title": "Design Circular Deque",
        "difficulty": "Medium",
        "topic": "Queue",
        "description": "Design your implementation of the circular double-ended queue (deque). Implement <code>insertFront()</code>, <code>insertLast()</code>, <code>deleteFront()</code>, <code>deleteLast()</code>, <code>getFront()</code>, <code>getRear()</code>, <code>isEmpty()</code>, and <code>isFull()</code>.",
        "examples": [
            {
                "input": "insertLast(1), insertLast(2), insertFront(3), getRear(), isFull()",
                "output": "true, true, true, 2, false",
                "explanation": "Deque allows insertion and deletion from both ends."
            },
            {
                "input": "insertFront(9), getFront()",
                "output": "true, 9",
                "explanation": "Returns 9 from the front."
            },
            {
                "input": "insertLast(4), deleteLast(), isEmpty()",
                "output": "true, true, true",
                "explanation": "Deleted last element and deque is empty."
            }
        ],
        "constraints": [
            "1 <= k <= 1000",
            "0 <= value <= 1000"
        ],
        "starterCode": {
            "java": "class MyCircularDeque {\n    public MyCircularDeque(int k) {}\n    public boolean insertFront(int value) { return false; }\n    public boolean insertLast(int value) { return false; }\n    public boolean deleteFront() { return false; }\n    public boolean deleteLast() { return false; }\n}",
            "python": "class MyCircularDeque:\n    def __init__(self, k: int):\n        pass",
            "c": "typedef struct {} MyCircularDeque;\nMyCircularDeque* myCircularDequeCreate(int k) { return NULL; }"
        }
    },
    21: {
        "title": "Reverse Linked List",
        "difficulty": "Easy",
        "topic": "Linked List",
        "description": "Given the <code>head</code> of a singly linked list, reverse the list, and return <em>the reversed list</em>.",
        "examples": [
            {
                "input": "head = [1,2,3,4,5]",
                "output": "[5,4,3,2,1]",
                "explanation": "The pointers of all nodes are reversed."
            },
            {
                "input": "head = [1,2]",
                "output": "[2,1]",
                "explanation": "List with two nodes reversed."
            },
            {
                "input": "head = []",
                "output": "[]",
                "explanation": "Empty list reversed remains empty."
            }
        ],
        "constraints": [
            "The number of nodes in the list is the range [0, 5000].",
            "-5000 <= Node.val <= 5000"
        ],
        "starterCode": {
            "java": "/**\n * Definition for singly-linked list.\n * public class ListNode { int val; ListNode next; ListNode(int x) { val = x; } }\n */\nclass Solution {\n    public ListNode reverseList(ListNode head) {\n        return null;\n    }\n}",
            "python": "# Definition for singly-linked list.\n# class ListNode:\n#     def __init__(self, val=0, next=None):\n#         self.val = val\n#         self.next = next\nclass Solution:\n    def reverseList(self, head):\n        return None",
            "c": "struct ListNode* reverseList(struct ListNode* head) {\n    return NULL;\n}"
        }
    },
    22: {
        "title": "Detect Cycle in Linked List",
        "difficulty": "Easy",
        "topic": "Linked List",
        "description": "Given <code>head</code>, the head of a linked list, determine if the linked list has a cycle in it.<br><br>Return <code>true</code> if there is a cycle in the linked list (Floyd's Tortoise and Hare algorithm). Otherwise, return <code>false</code>.",
        "examples": [
            {
                "input": "head = [3,2,0,-4], pos = 1",
                "output": "true",
                "explanation": "There is a cycle in the linked list, where the tail connects to the 1st node (0-indexed)."
            },
            {
                "input": "head = [1,2], pos = 0",
                "output": "true",
                "explanation": "There is a cycle in the linked list, where the tail connects to the 0th node."
            },
            {
                "input": "head = [1], pos = -1",
                "output": "false",
                "explanation": "There is no cycle in the linked list."
            }
        ],
        "constraints": [
            "The number of the nodes in the list is in the range [0, 10^4].",
            "-10^5 <= Node.val <= 10^5"
        ],
        "starterCode": {
            "java": "class Solution {\n    public boolean hasCycle(ListNode head) {\n        return false;\n    }\n}",
            "python": "class Solution:\n    def hasCycle(self, head) -> bool:\n        return False",
            "c": "#include <stdbool.h>\nbool hasCycle(struct ListNode *head) {\n    return false;\n}"
        }
    },
    23: {
        "title": "Find Middle of Linked List",
        "difficulty": "Easy",
        "topic": "Linked List",
        "description": "Given the <code>head</code> of a singly linked list, return <em>the middle node of the linked list</em>.<br><br>If there are two middle nodes, return <strong>the second middle</strong> node.",
        "examples": [
            {
                "input": "head = [1,2,3,4,5]",
                "output": "[3,4,5]",
                "explanation": "The middle node of the list is node 3."
            },
            {
                "input": "head = [1,2,3,4,5,6]",
                "output": "[4,5,6]",
                "explanation": "Since the list has two middle nodes with values 3 and 4, we return the second one."
            },
            {
                "input": "head = [1]",
                "output": "[1]",
                "explanation": "Single node is its own middle."
            }
        ],
        "constraints": [
            "The number of nodes in the list is in the range [1, 100].",
            "1 <= Node.val <= 100"
        ],
        "starterCode": {
            "java": "class Solution {\n    public ListNode middleNode(ListNode head) {\n        return null;\n    }\n}",
            "python": "class Solution:\n    def middleNode(self, head):\n        return None",
            "c": "struct ListNode* middleNode(struct ListNode* head) {\n    return NULL;\n}"
        }
    },
    24: {
        "title": "Merge Two Sorted Linked Lists",
        "difficulty": "Easy",
        "topic": "Linked List",
        "description": "You are given the heads of two sorted linked lists <code>list1</code> and <code>list2</code>.<br><br>Merge the two lists into one <strong>sorted</strong> list. The list should be made by splicing together the nodes of the first two lists. Return <em>the head of the merged linked list</em>.",
        "examples": [
            {
                "input": "list1 = [1,2,4], list2 = [1,3,4]",
                "output": "[1,1,2,3,4,4]",
                "explanation": "Both sorted lists are spliced together into a single sorted list."
            },
            {
                "input": "list1 = [], list2 = []",
                "output": "[]",
                "explanation": "Both lists are empty."
            },
            {
                "input": "list1 = [], list2 = [0]",
                "output": "[0]",
                "explanation": "Empty list merged with [0] gives [0]."
            }
        ],
        "constraints": [
            "The number of nodes in both lists is in the range [0, 50].",
            "-100 <= Node.val <= 100",
            "Both list1 and list2 are sorted in non-decreasing order."
        ],
        "starterCode": {
            "java": "class Solution {\n    public ListNode mergeTwoLists(ListNode list1, ListNode list2) {\n        return null;\n    }\n}",
            "python": "class Solution:\n    def mergeTwoLists(self, list1, list2):\n        return None",
            "c": "struct ListNode* mergeTwoLists(struct ListNode* list1, struct ListNode* list2) {\n    return NULL;\n}"
        }
    },
    25: {
        "title": "Remove Nth Node From End",
        "difficulty": "Medium",
        "topic": "Linked List",
        "description": "Given the <code>head</code> of a linked list, remove the <code>n^th</code> node from the end of the list and return its head.",
        "examples": [
            {
                "input": "head = [1,2,3,4,5], n = 2",
                "output": "[1,2,3,5]",
                "explanation": "The 2nd node from end (value 4) is removed."
            },
            {
                "input": "head = [1], n = 1",
                "output": "[]",
                "explanation": "Single node removed leaves empty list."
            },
            {
                "input": "head = [1,2], n = 1",
                "output": "[1]",
                "explanation": "Last node removed."
            }
        ],
        "constraints": [
            "The number of nodes in the list is sz.",
            "1 <= sz <= 30",
            "0 <= Node.val <= 100",
            "1 <= n <= sz"
        ],
        "starterCode": {
            "java": "class Solution {\n    public ListNode removeNthFromEnd(ListNode head, int n) {\n        return null;\n    }\n}",
            "python": "class Solution:\n    def removeNthFromEnd(self, head, n: int):\n        return None",
            "c": "struct ListNode* removeNthFromEnd(struct ListNode* head, int n) {\n    return NULL;\n}"
        }
    },
    26: {
        "title": "Binary Tree Preorder Traversal",
        "difficulty": "Easy",
        "topic": "Tree",
        "description": "Given the <code>root</code> of a binary tree, return <em>the preorder traversal of its nodes' values</em> (Root -> Left -> Right).",
        "examples": [
            {
                "input": "root = [1,null,2,3]",
                "output": "[1,2,3]",
                "explanation": "Preorder visits root 1, then 2, then left child 3."
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "Empty tree yields empty traversal."
            },
            {
                "input": "root = [1]",
                "output": "[1]",
                "explanation": "Single node returns [1]."
            }
        ],
        "constraints": [
            "The number of nodes in the tree is in the range [0, 100].",
            "-100 <= Node.val <= 100"
        ],
        "starterCode": {
            "java": "class Solution {\n    public List<Integer> preorderTraversal(TreeNode root) {\n        return new ArrayList<>();\n    }\n}",
            "python": "class Solution:\n    def preorderTraversal(self, root) -> list[int]:\n        return []",
            "c": "int* preorderTraversal(struct TreeNode* root, int* returnSize) {\n    *returnSize = 0;\n    return NULL;\n}"
        }
    },
    27: {
        "title": "Binary Tree Inorder Traversal",
        "difficulty": "Easy",
        "topic": "Tree",
        "description": "Given the <code>root</code> of a binary tree, return <em>the inorder traversal of its nodes' values</em> (Left -> Root -> Right).",
        "examples": [
            {
                "input": "root = [1,null,2,3]",
                "output": "[1,3,2]",
                "explanation": "Inorder visits left first, then root 1, then child 3, then 2."
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "Empty tree returns []."
            },
            {
                "input": "root = [1]",
                "output": "[1]",
                "explanation": "Root node only."
            }
        ],
        "constraints": [
            "The number of nodes in the tree is in the range [0, 100].",
            "-100 <= Node.val <= 100"
        ],
        "starterCode": {
            "java": "class Solution {\n    public List<Integer> inorderTraversal(TreeNode root) {\n        return new ArrayList<>();\n    }\n}",
            "python": "class Solution:\n    def inorderTraversal(self, root) -> list[int]:\n        return []",
            "c": "int* inorderTraversal(struct TreeNode* root, int* returnSize) {\n    *returnSize = 0;\n    return NULL;\n}"
        }
    },
    28: {
        "title": "Binary Tree Level Order Traversal",
        "difficulty": "Medium",
        "topic": "Tree",
        "description": "Given the <code>root</code> of a binary tree, return <em>the level order traversal of its nodes' values</em>. (i.e., from left to right, level by level using BFS).",
        "examples": [
            {
                "input": "root = [3,9,20,null,null,15,7]",
                "output": "[[3],[9,20],[15,7]]",
                "explanation": "Level 1: [3], Level 2: [9,20], Level 3: [15,7]."
            },
            {
                "input": "root = [1]",
                "output": "[[1]]",
                "explanation": "Single node at level 1."
            },
            {
                "input": "root = []",
                "output": "[]",
                "explanation": "Empty tree yields no levels."
            }
        ],
        "constraints": [
            "The number of nodes in the tree is in the range [0, 2000].",
            "-1000 <= Node.val <= 1000"
        ],
        "starterCode": {
            "java": "class Solution {\n    public List<List<Integer>> levelOrder(TreeNode root) {\n        return new ArrayList<>();\n    }\n}",
            "python": "class Solution:\n    def levelOrder(self, root) -> list[list[int]]:\n        return []",
            "c": "int** levelOrder(struct TreeNode* root, int* returnSize, int** returnColumnSizes) {\n    *returnSize = 0;\n    return NULL;\n}"
        }
    },
    29: {
        "title": "Maximum Depth of Binary Tree",
        "difficulty": "Easy",
        "topic": "Tree",
        "description": "Given the <code>root</code> of a binary tree, return <em>its maximum depth</em>.<br><br>A binary tree's <strong>maximum depth</strong> is the number of nodes along the longest path from the root node down to the farthest leaf node.",
        "examples": [
            {
                "input": "root = [3,9,20,null,null,15,7]",
                "output": "3",
                "explanation": "Longest branch path has 3 nodes."
            },
            {
                "input": "root = [1,null,2]",
                "output": "2",
                "explanation": "Depth is 2."
            },
            {
                "input": "root = []",
                "output": "0",
                "explanation": "Empty tree has depth 0."
            }
        ],
        "constraints": [
            "The number of nodes in the tree is in the range [0, 10^4].",
            "-100 <= Node.val <= 100"
        ],
        "starterCode": {
            "java": "class Solution {\n    public int maxDepth(TreeNode root) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def maxDepth(self, root) -> int:\n        return 0",
            "c": "int maxDepth(struct TreeNode* root) {\n    return 0;\n}"
        }
    },
    30: {
        "title": "Validate Binary Search Tree",
        "difficulty": "Medium",
        "topic": "Tree",
        "description": "Given the <code>root</code> of a binary tree, determine if it is a valid binary search tree (BST).<br><br>A <strong>valid BST</strong> is defined as follows:<br>- The left subtree of a node contains only nodes with keys <strong>less than</strong> the node's key.<br>- The right subtree contains only nodes with keys <strong>greater than</strong> the node's key.<br>- Both subtrees must also be binary search trees.",
        "examples": [
            {
                "input": "root = [2,1,3]",
                "output": "true",
                "explanation": "Left child 1 < root 2 < right child 3."
            },
            {
                "input": "root = [5,1,4,null,null,3,6]",
                "output": "false",
                "explanation": "The root node's value is 5 but its right child's value is 4."
            },
            {
                "input": "root = [10,5,15,null,null,6,20]",
                "output": "false",
                "explanation": "Node 6 is in right subtree of 10 but is smaller than 10."
            }
        ],
        "constraints": [
            "The number of nodes in the tree is in the range [1, 10^4].",
            "-2^31 <= Node.val <= 2^31 - 1"
        ],
        "starterCode": {
            "java": "class Solution {\n    public boolean isValidBST(TreeNode root) {\n        return false;\n    }\n}",
            "python": "class Solution:\n    def isValidBST(self, root) -> bool:\n        return False",
            "c": "#include <stdbool.h>\nbool isValidBST(struct TreeNode* root) {\n    return false;\n}"
        }
    },
    31: {
        "title": "Number of Islands",
        "difficulty": "Medium",
        "topic": "Graph",
        "description": "Given an <code>m x n</code> 2D binary grid <code>grid</code> which represents a map of <code>'1'</code>s (land) and <code>'0'</code>s (water), return <em>the number of islands</em>.<br><br>An <strong>island</strong> is surrounded by water and is formed by connecting adjacent lands horizontally or vertically.",
        "examples": [
            {
                "input": "grid = [[\"1\",\"1\",\"1\",\"1\",\"0\"],[\"1\",\"1\",\"0\",\"1\",\"0\"],[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"0\",\"0\",\"0\",\"0\",\"0\"]]",
                "output": "1",
                "explanation": "All connected '1's form a single landmass."
            },
            {
                "input": "grid = [[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"1\",\"1\",\"0\",\"0\",\"0\"],[\"0\",\"0\",\"1\",\"0\",\"0\"],[\"0\",\"0\",\"0\",\"1\",\"1\"]]",
                "output": "3",
                "explanation": "Three distinct separated islands."
            },
            {
                "input": "grid = [[\"0\",\"0\"],[\"0\",\"0\"]]",
                "output": "0",
                "explanation": "Only water, zero islands."
            }
        ],
        "constraints": [
            "m == grid.length",
            "n == grid[i].length",
            "1 <= m, n <= 300",
            "grid[i][j] is '0' or '1'."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int numIslands(char[][] grid) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def numIslands(self, grid: list[list[str]]) -> int:\n        return 0",
            "c": "int numIslands(char** grid, int gridSize, int* gridColSize) {\n    return 0;\n}"
        }
    },
    32: {
        "title": "Clone Graph",
        "difficulty": "Medium",
        "topic": "Graph",
        "description": "Given a reference of a node in a <strong>connected</strong> undirected graph, return a <strong>deep copy</strong> (clone) of the graph.<br><br>Each node in the graph contains a value (<code>int</code>) and a list (<code>List[Node]</code>) of its neighbors.",
        "examples": [
            {
                "input": "adjList = [[2,4],[1,3],[2,4],[1,3]]",
                "output": "[[2,4],[1,3],[2,4],[1,3]]",
                "explanation": "Graph cloned with completely newly instantiated nodes."
            },
            {
                "input": "adjList = [[]]",
                "output": "[[]]",
                "explanation": "Single node with no neighbors."
            },
            {
                "input": "adjList = []",
                "output": "[]",
                "explanation": "Empty graph."
            }
        ],
        "constraints": [
            "The number of nodes in the graph is in the range [0, 100].",
            "1 <= Node.val <= 100",
            "Node.val is unique for each node."
        ],
        "starterCode": {
            "java": "class Solution {\n    public Node cloneGraph(Node node) {\n        return null;\n    }\n}",
            "python": "class Solution:\n    def cloneGraph(self, node):\n        return None",
            "c": "struct Node *cloneGraph(struct Node *s) {\n    return NULL;\n}"
        }
    },
    33: {
        "title": "BFS Traversal of Graph",
        "difficulty": "Easy",
        "topic": "Graph",
        "description": "Given a connected undirected graph represented by an adjacency list <code>adj</code>, return the Breadth First Search (BFS) traversal of the graph starting from vertex <code>0</code>.",
        "examples": [
            {
                "input": "V = 5, adj = [[1,2,3],[],[4],[],[]]",
                "output": "[0,1,2,3,4]",
                "explanation": "0 visits 1, 2, 3 in level order, then 4."
            },
            {
                "input": "V = 4, adj = [[1,2],[2],[0,3],[3]]",
                "output": "[0,1,2,3]",
                "explanation": "Traversal visits 0 -> 1 -> 2 -> 3."
            },
            {
                "input": "V = 1, adj = [[]]",
                "output": "[0]",
                "explanation": "Single vertex."
            }
        ],
        "constraints": [
            "1 <= V, E <= 10^4"
        ],
        "starterCode": {
            "java": "class Solution {\n    public ArrayList<Integer> bfsOfGraph(int V, ArrayList<ArrayList<Integer>> adj) {\n        return new ArrayList<>();\n    }\n}",
            "python": "class Solution:\n    def bfsOfGraph(self, V: int, adj: list[list[int]]) -> list[int]:\n        return []",
            "c": "int* bfsOfGraph(int V, int** adj, int* returnSize) {\n    *returnSize = 0;\n    return NULL;\n}"
        }
    },
    34: {
        "title": "DFS Traversal of Graph",
        "difficulty": "Easy",
        "topic": "Graph",
        "description": "Given a connected undirected graph represented by an adjacency list <code>adj</code>, return the Depth First Search (DFS) traversal of the graph starting from vertex <code>0</code>.",
        "examples": [
            {
                "input": "V = 5, adj = [[2,3,1],[0],[0,4],[0],[2]]",
                "output": "[0,2,4,3,1]",
                "explanation": "DFS explores deep into vertex 2 then 4 before backtracking."
            },
            {
                "input": "V = 4, adj = [[1,3],[2,0],[1],[0]]",
                "output": "[0,1,2,3]",
                "explanation": "0 -> 1 -> 2 -> 3."
            },
            {
                "input": "V = 1, adj = [[]]",
                "output": "[0]",
                "explanation": "Single node."
            }
        ],
        "constraints": [
            "1 <= V, E <= 10^4"
        ],
        "starterCode": {
            "java": "class Solution {\n    public ArrayList<Integer> dfsOfGraph(int V, ArrayList<ArrayList<Integer>> adj) {\n        return new ArrayList<>();\n    }\n}",
            "python": "class Solution:\n    def dfsOfGraph(self, V: int, adj: list[list[int]]) -> list[int]:\n        return []",
            "c": "int* dfsOfGraph(int V, int** adj, int* returnSize) {\n    *returnSize = 0;\n    return NULL;\n}"
        }
    },
    35: {
        "title": "Detect Cycle in Undirected Graph",
        "difficulty": "Medium",
        "topic": "Graph",
        "description": "Given an undirected graph with <code>V</code> vertices and <code>E</code> edges, return <code>true</code> if the graph contains a cycle, or <code>false</code> otherwise.",
        "examples": [
            {
                "input": "V = 5, E = 5, adj = [[1],[0,2,4],[1,3],[2,4],[1,3]]",
                "output": "true",
                "explanation": "Cycle 1-2-3-4-1 exists in the graph."
            },
            {
                "input": "V = 4, E = 3, adj = [[1,2],[0],[0,3],[2]]",
                "output": "false",
                "explanation": "The graph is a tree without any cycles."
            },
            {
                "input": "V = 3, E = 3, adj = [[1,2],[0,2],[0,1]]",
                "output": "true",
                "explanation": "Triangle graph has a cycle."
            }
        ],
        "constraints": [
            "1 <= V, E <= 10^5"
        ],
        "starterCode": {
            "java": "class Solution {\n    public boolean isCycle(int V, ArrayList<ArrayList<Integer>> adj) {\n        return false;\n    }\n}",
            "python": "class Solution:\n    def isCycle(self, V: int, adj: list[list[int]]) -> bool:\n        return False",
            "c": "#include <stdbool.h>\nbool isCycle(int V, int** adj) {\n    return false;\n}"
        }
    },
    36: {
        "title": "Binary Search",
        "difficulty": "Easy",
        "topic": "Binary Search",
        "description": "Given an array of integers <code>nums</code> which is sorted in ascending order, and an integer <code>target</code>, write a function to search <code>target</code> in <code>nums</code>. If <code>target</code> exists, then return its index. Otherwise, return <code>-1</code>.<br><br>You must write an algorithm with <code>O(log n)</code> runtime complexity.",
        "examples": [
            {
                "input": "nums = [-1,0,3,5,9,12], target = 9",
                "output": "4",
                "explanation": "9 exists in nums and its index is 4."
            },
            {
                "input": "nums = [-1,0,3,5,9,12], target = 2",
                "output": "-1",
                "explanation": "2 does not exist in nums so return -1."
            },
            {
                "input": "nums = [5], target = 5",
                "output": "0",
                "explanation": "Target found at index 0."
            }
        ],
        "constraints": [
            "1 <= nums.length <= 10^4",
            "-10^4 < nums[i], target < 10^4",
            "All the integers in nums are unique.",
            "nums is sorted in ascending order."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int search(int[] nums, int target) {\n        return -1;\n    }\n}",
            "python": "class Solution:\n    def search(self, nums: list[int], target: int) -> int:\n        return -1",
            "c": "int search(int* nums, int numsSize, int target) {\n    return -1;\n}"
        }
    },
    37: {
        "title": "Search in Rotated Sorted Array",
        "difficulty": "Medium",
        "topic": "Binary Search",
        "description": "There is an integer array <code>nums</code> sorted in ascending order (with distinct values). Prior to being passed to your function, <code>nums</code> is possibly rotated at an unknown pivot index.<br><br>Given the array <code>nums</code> after the possible rotation and an integer <code>target</code>, return <em>the index of <code>target</code> if it is in <code>nums</code>, or <code>-1</code> if it is not in <code>nums</code></em>.",
        "examples": [
            {
                "input": "nums = [4,5,6,7,0,1,2], target = 0",
                "output": "4",
                "explanation": "0 is located at index 4."
            },
            {
                "input": "nums = [4,5,6,7,0,1,2], target = 3",
                "output": "-1",
                "explanation": "3 is not in the array."
            },
            {
                "input": "nums = [1], target = 0",
                "output": "-1",
                "explanation": "Not found."
            }
        ],
        "constraints": [
            "1 <= nums.length <= 5000",
            "-10^4 <= nums[i], target <= 10^4",
            "All values of nums are unique."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int search(int[] nums, int target) {\n        return -1;\n    }\n}",
            "python": "class Solution:\n    def search(self, nums: list[int], target: int) -> int:\n        return -1",
            "c": "int search(int* nums, int numsSize, int target) {\n    return -1;\n}"
        }
    },
    38: {
        "title": "Find First and Last Position",
        "difficulty": "Medium",
        "topic": "Binary Search",
        "description": "Given an array of integers <code>nums</code> sorted in non-decreasing order, find the starting and ending position of a given <code>target</code> value.<br><br>If <code>target</code> is not found in the array, return <code>[-1, -1]</code>.<br><br>You must write an algorithm with <code>O(log n)</code> runtime complexity.",
        "examples": [
            {
                "input": "nums = [5,7,7,8,8,10], target = 8",
                "output": "[3,4]",
                "explanation": "Target 8 appears from index 3 through 4."
            },
            {
                "input": "nums = [5,7,7,8,8,10], target = 6",
                "output": "[-1,-1]",
                "explanation": "Target 6 does not exist in array."
            },
            {
                "input": "nums = [], target = 0",
                "output": "[-1,-1]",
                "explanation": "Empty array."
            }
        ],
        "constraints": [
            "0 <= nums.length <= 10^5",
            "-10^9 <= nums[i], target <= 10^9",
            "nums is a non-decreasing array."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int[] searchRange(int[] nums, int target) {\n        return new int[]{-1, -1};\n    }\n}",
            "python": "class Solution:\n    def searchRange(self, nums: list[int], target: int) -> list[int]:\n        return [-1, -1]",
            "c": "int* searchRange(int* nums, int numsSize, int target, int* returnSize) {\n    *returnSize = 2;\n    return nums;\n}"
        }
    },
    39: {
        "title": "Find Minimum in Rotated Sorted Array",
        "difficulty": "Medium",
        "topic": "Binary Search",
        "description": "Suppose an array of length <code>n</code> sorted in ascending order is rotated between <code>1</code> and <code>n</code> times. Given the sorted rotated array <code>nums</code> of <strong>unique</strong> elements, return <em>the minimum element of this array</em>.<br><br>You must write an algorithm that runs in <code>O(log n)</code> time.",
        "examples": [
            {
                "input": "nums = [3,4,5,1,2]",
                "output": "1",
                "explanation": "The original array was [1,2,3,4,5] rotated 3 times."
            },
            {
                "input": "nums = [4,5,6,7,0,1,2]",
                "output": "0",
                "explanation": "The minimum element is 0."
            },
            {
                "input": "nums = [11,13,15,17]",
                "output": "11",
                "explanation": "The original array was not rotated (or rotated 4 times)."
            }
        ],
        "constraints": [
            "n == nums.length",
            "1 <= n <= 5000",
            "-5000 <= nums[i] <= 5000",
            "All the integers of nums are unique."
        ],
        "starterCode": {
            "java": "class Solution {\n    public int findMin(int[] nums) {\n        return 0;\n    }\n}",
            "python": "class Solution:\n    def findMin(self, nums: list[int]) -> int:\n        return 0",
            "c": "int findMin(int* nums, int numsSize) {\n    return 0;\n}"
        }
    },
    40: {
        "title": "Median of Two Sorted Arrays",
        "difficulty": "Hard",
        "topic": "Binary Search",
        "description": "Given two sorted arrays <code>nums1</code> and <code>nums2</code> of size <code>m</code> and <code>n</code> respectively, return <strong>the median</strong> of the two sorted arrays.<br><br>The overall run time complexity should be <code>O(log (m+n))</code>.",
        "examples": [
            {
                "input": "nums1 = [1,3], nums2 = [2]",
                "output": "2.00000",
                "explanation": "Merged array = [1,2,3] and median is 2."
            },
            {
                "input": "nums1 = [1,2], nums2 = [3,4]",
                "output": "2.50000",
                "explanation": "Merged array = [1,2,3,4] and median is (2 + 3) / 2 = 2.5."
            },
            {
                "input": "nums1 = [0,0], nums2 = [0,0]",
                "output": "0.00000",
                "explanation": "Median is 0.0."
            }
        ],
        "constraints": [
            "nums1.length == m",
            "nums2.length == n",
            "0 <= m <= 1000",
            "0 <= n <= 1000",
            "1 <= m + n <= 2000",
            "-10^6 <= nums1[i], nums2[i] <= 10^6"
        ],
        "starterCode": {
            "java": "class Solution {\n    public double findMedianSortedArrays(int[] nums1, int[] nums2) {\n        return 0.0;\n    }\n}",
            "python": "class Solution:\n    def findMedianSortedArrays(self, nums1: list[int], nums2: list[int]) -> float:\n        return 0.0",
            "c": "double findMedianSortedArrays(int* nums1, int nums1Size, int* nums2, int nums2Size) {\n    return 0.0;\n}"
        }
    }
}

with open("dsa_data.json", "w", encoding="utf-8") as f:
    json.dump(dsa_details, f, indent=2)

print(f"Successfully generated {len(dsa_details)} DSA detailed problems!")
