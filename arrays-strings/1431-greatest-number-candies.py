"""
1431. Kids With the Greatest Number of Candies

There are n kids with candies. You are given an integer array candies, where each candies[i] represents the number of candies the ith kid has, and an integer extraCandies, denoting the number of extra candies that you have.
Return a boolean array result of length n, where result[i] is true if, after giving the ith kid all the extraCandies, they will have the greatest number of candies among all the kids, or false otherwise.
Note that multiple kids can have the greatest number of candies.

Example 1:
Input:
candies = [2, 3, 5, 1, 3]
extraCandies = 3
Output: [true,true,true,false,true]
---
Example 2:
Input:
candies = [4, 2, 1, 1, 2]
extraCandies = 1
Output: [true,false,false,false,false]
---
Example 3:
Input:
candies = [12, 1, 12]
extraCandies = 10
Output: [true,false,true]
"""


# First and best solution
# Time O(1)
# Memory O(1)
class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        # 1. Get the greatest value on the array
        greatest_value = max(candies)
        # 2. Compare and insert
        gnc_arr = [value + extraCandies >= greatest_value for value in candies]
        return gnc_arr
