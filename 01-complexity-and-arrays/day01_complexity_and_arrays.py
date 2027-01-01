"""
Day 1 (Jan 1, 2027) - Time & Space Complexity + Arrays & Hashing

Big-O Quick Reference (Fastest -> Slowest):
O(1)      -> Constant (dict/set lookup, list index access)
O(log n)  -> Logarithmic (Binary Search)
O(n)      -> Linear (Single loop over array)
O(n log n)-> Linearithmic (Efficient sorting like Timsort / Merge Sort)
O(n^2)    -> Quadratic (Nested loops - usually TLE if N >= 10^5)

Python Built-in Time Complexities:
- list.append(x) / list[i] : O(1)
- list.insert(0, x) / pop(0): O(n)
- x in list                : O(n)
- x in set / x in dict     : O(1) average
"""

# ---------------------------------------------------------
# Problem 1: LeetCode 217 - Contains Duplicate
# Time Complexity: O(n) | Space Complexity: O(n)
# ---------------------------------------------------------
def contains_duplicate(nums: list[int]) -> bool:
    seen = set()
    for num in nums:
        if num in seen:
            return True
        seen.add(num)
    return False


# ---------------------------------------------------------
# Problem 2: LeetCode 1 - Two Sum
# Time Complexity: O(n) | Space Complexity: O(n)
# ---------------------------------------------------------
def two_sum(nums: list[int], target: int) -> list[int]:
    prev_map = {}  # value -> index
    for i, num in enumerate(nums):
        diff = target - num
        if diff in prev_map:
            return [prev_map[diff], i]
        prev_map[num] = i
    return []


# Quick Local Test
if __name__ == "__main__":
    print("Contains Duplicate:", contains_duplicate([1, 2, 3, 1]))  # True
    print("Two Sum:", two_sum([2, 7, 11, 15], 9))  # [0, 1]