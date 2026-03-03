# Two Sum Problem

**Author:** Sanjay Saravanan
**Date:** 2026-03-03

---

## 📌 Problem Statement

Given an array of integers `nums` and an integer `target`, return the **indices** of the two numbers such that they add up to `target`.

### Assumptions

* Each input has at most one valid solution.
* You may not use the same element twice.
* The return value should be a list of indices.

---

## 🧠 Approaches

### 1️⃣ Naive Approach (Brute Force)

This approach checks every possible pair in the array and returns the first pair whose sum equals the target.

#### Algorithm

1. Iterate through each element using index `i`.
2. For each `i`, iterate through the remaining elements using index `j`.
3. If `nums[i] + nums[j] == target`, return `[i, j]`.
4. If no pair is found, return an empty list.

#### Time Complexity

* **O(n²)** — Nested loops over the array.

#### Space Complexity

* **O(1)** — No additional data structures used.

#### Implementation

```python
from typing import List

def twoSum_naive(nums: List[int], target: int) -> List[int]:
    n = len(nums)

    for i in range(n):
        for j in range(i + 1, n):
            if nums[i] + nums[j] == target:
                return [i, j]

    return []
```

---

### 2️⃣ Optimized Approach (Hash Map)

This approach uses a hash map (dictionary) to reduce time complexity by storing values and their indices.

#### Algorithm

1. Create a dictionary to store `value -> index` mappings.
2. Iterate through the array:

   * For each element, compute `complement = target - nums[i]`.
   * Check if the complement exists in the hash map.
   * If it exists and is not the same index, return the pair of indices.
3. If no pair is found, return an empty list.

#### Time Complexity

* **O(n)** — Single pass through the array.

#### Space Complexity

* **O(n)** — Additional space for the hash map.

#### Implementation

```python
from typing import List

def twoSum(nums: List[int], target: int) -> List[int]:
    hashMap = {}

    for i in range(len(nums)):
        complement = target - nums[i]
        if complement in hashMap:
            return [hashMap[complement], i]
        hashMap[nums[i]] = i

    return []
```

---

## 🧪 Example

```python
nums = [3, 2, 3]
target = 6

print(twoSum_naive(nums, target))  # Output: [0, 2]
print(twoSum(nums, target))        # Output: [0, 2]
```

---

## 📊 Complexity Comparison

| Approach | Time Complexity | Space Complexity |
| -------- | --------------- | ---------------- |
| Naive    | O(n²)           | O(1)             |
| Hash Map | O(n)            | O(n)             |

---

## 🚀 Key Takeaways

* The brute-force approach is simple but inefficient for large inputs.
* The hash map approach improves performance significantly by trading space for time.
* This problem is a classic example of optimizing nested iteration using constant-time lookups.

---

## 🏷 Tags

`Array` `Hash Table` `Two Pointers` `Algorithm` `Data Structures`

---

### License

This project is for educational and demonstration purposes.