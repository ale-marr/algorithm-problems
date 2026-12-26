"""
1768. Merge Strings Alternately

You are given two strings word1 and word2. Merge the strings by adding letters in alternating order, starting with word1. If a string is longer than the other, append the additional letters onto the end of the merged string.
Return the merged string.

Example 1:
Input:
word1 = "abc"
word2 = "pqr"

Output: "apbqcr"
---
Example 2:
Input:
word1 = "ab"
word2 = "pqrs"

Output: "apbqrs"
---
Example 3:
Input:
word1 = "abcd"
word2 = "pq"

Output: "apbqcd"
"""


# First Solution
# Time O(k^2 + n + m)
# Memory O(n + m)
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        alternately_string = ""
        len_lower = min(len(word2), len(word1))
        for i in range(len_lower):
            alternately_string = alternately_string + word1[i] + word2[i]
        alternately_string = alternately_string + word1[len_lower:] + word2[len_lower:]
        return alternately_string


# Best Solution
"""
Time O(n + m)
Memory O(n + m)
class Solution:
    def mergeAlternately(self, word1: str, word2: str) -> str:
        parts = []
        len_lower = min(len(word1), len(word2))
        for i in range(len_lower):
            parts.append(word1[i])
            parts.append(word2[i])
        parts.append(word1[len_lower:])
        parts.append(word2[len_lower:])
        return "".join(parts)
"""
