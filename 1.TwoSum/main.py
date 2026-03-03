"""
Author: Sanjay Saravanan
Date: 2026-03-03
"""

from typing import List

# naive method
"""
Time: O(n^2)
Space: O(1)
"""
def twoSum_naive(nums: List[int], target: int) -> List[int]:
    n = len(nums)

    for i in range(n):
        for j in range(i+1, n):
            if nums[i] + nums[j] == target:
                return [i, j]
    
    return []

nums = [3,2,3]
target = 6

print(twoSum_naive(nums, target))

# using hashmap
"""
Time: O(n)
Space: O(n)
"""
def twoSum(nums: List[int], target: int) -> List[int]:
    
    n = len(nums)
    hashMap = dict()

    for i in range(n):
        hashMap[nums[i]] = i
    
    for i in range(n):
        value = target - nums[i]

        if value in hashMap and hashMap[value] != i:
            return [i, hashMap[value]]
    
    return []

nums = [3,2,3]
target = 6

print(twoSum(nums, target))