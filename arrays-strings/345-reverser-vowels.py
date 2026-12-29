"""
345. Reverse Vowels of a String

Given a string s, reverse only all the vowels in the string and return it.
The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.

Example 1:
Input:
s = "IceCreAm"
Output: "AceCreIm"
---
Example 2:
Input:
s = "leetcode"
Output: "leotcede"
"""


class Solution:
    def reverseVowels(self, s: str) -> str:
        vowels = set("aeiouAEIOU")
        left, right = 0, len(s) - 1
        copy_str = list(s)
        while left < right:
            left_vowel = copy_str[left] in vowels
            right_vowel = copy_str[right] in vowels
            temp = ""
            if left_vowel and right_vowel:
                # Switch
                temp = copy_str[right]
                copy_str[right] = copy_str[left]
                copy_str[left] = temp
                # Pass
                left += 1
                right -= 1
            elif left_vowel:
                # Retain
                right -= 1
            elif right_vowel:
                # Retain
                left += 1
            else:
                # Pass if
                left += 1
                right -= 1
        return "".join(copy_str)
