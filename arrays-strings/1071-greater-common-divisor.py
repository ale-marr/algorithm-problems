"""
1071. Greatest Common Divisor of Strings

For two strings s and t, we say "t divides s" if and only if s = t + t + t + ... + t + t (i.e., t is concatenated with itself one or more times).
Given two strings str1 and str2, return the largest string x such that x divides both str1 and str2.

Example 1:
Input: str1 = "ABCABC", str2 = "ABC"
Output: "ABC"
---
Example 2:
Input: str1 = "ABABAB", str2 = "ABAB"
Output: "AB"
---
Example 3:
Input: str1 = "LEET", str2 = "CODE"
Output: ""
---
Example 4:
Input: str1 = "AAAAAB", str2 = "AAA"
Output: ""
"""


# First Solution
# Time O(m * (n + m)
# Memory O(n + m)
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        # 1. Check the order of strings
        if str1 + str2 != str2 + str1:
            return ""
        # 2. Get the short string
        short_string = str1 if len(str1) < len(str2) else str2
        # 3. Storage the greatest common divisor
        gcd_str = ""
        # 4. Go through entire string checking
        for i in range(len(short_string), 0, -1):
            # 5. Update the gdc string
            gcd_str = short_string[:i]
            rest1 = str1.replace(gcd_str, "")
            rest2 = str2.replace(gcd_str, "")
            # 6. Check if replaced all
            if rest1 == "" and rest2 == "":
                return gcd_str
        return ""


# Best solution
# Time (n + m)
# Memory (n + m)
"""
class Solution:
    def gcdOfStrings(self, str1: str, str2: str) -> str:
        if str1 + str2 != str2 + str1:
            return ""
        a, b = len(str1), len(str2)
        while b:
            a, b = b, a % b
        return str1[:a]
"""
