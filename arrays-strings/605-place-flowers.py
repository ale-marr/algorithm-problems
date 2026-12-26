"""
605. Can Place Flowers

You have a long flowerbed in which some of the plots are planted, and some are not. However, flowers cannot be planted in adjacent plots.
Given an integer array flowerbed containing 0's and 1's, where 0 means empty and 1 means not empty, and an integer n, return true if n new flowers can be planted in the flowerbed without violating the no-adjacent-flowers rule and false otherwise.

Example 1:
Input:
flowerbed = [1, 0, 0, 0, 1]
n = 1
Output: true
---
Example 2:
Input:
flowerbed = [1, 0, 0, 0, 1]
n = 2
Output: false
"""


# First solution
# Time O(m)
# Memory O(1)
class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        for i in range(len(flowerbed)):
            clean_left = i == 0 or flowerbed[i - 1] == 0
            clean_right = i == len(flowerbed) - 1 or flowerbed[i + 1] == 0
            if n == 0:
                return True
            if clean_left and clean_right and flowerbed[i] == 0:
                flowerbed[i] = 1
                n -= 1
                continue
        return n == 0
