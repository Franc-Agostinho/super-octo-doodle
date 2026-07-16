# https://leetcode.com/problems/two-sum/description/ --> Challenge: Two Sum

# Challenge:
# Given an array of integers nums and an integer target, return indices
#  of the two numbers such that they add up to target.
# You may assume that each input would have exactly one solution
#  and you may not use the same element twice.
# You can return the answer in any order.

# Example 1:

# Input: nums = [2,7,11,15], target = 9
# Output: [0,1]
# Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].
# Example 2:

# Input: nums = [3,2,4], target = 6
# Output: [1,2]
# Example 3:

# Input: nums = [3,3], target = 6
# Output: [0,1]

# Constraints:

# 2 <= nums.length <= 10**4
# -109 <= nums[i] <= 109
# -10^9 <= target <= 10^9
# Only one valid answer exists.

# Solution trainthought:
# First we code constraints with helper functions
# first and last can b inside the function we do a helper for the second constraint


def _length_constraint(nums: list[int]) -> bool:
    return 2 <= len(nums) <= 104


def _entries_constraint(nums: list[int]) -> bool:
    nums_desc: list[int] = sorted(nums, reverse=True)
    return True if nums_desc[0] <= 10**9 else False


def _contraints_met(nums: list[int], target: int) -> bool:
    return (
        _length_constraint(nums) and _entries_constraint(nums) and abs(target) <= 10**9
    )


# TODO: Amongst the ones who satisfy the constraints, which admit EXACTLY one solution? -> more fun to solve (HARD!)

# To avoid repeating numbers we need a function for this,
# but since the original order is not relevant at this point, we will put it in ascending order
# This will however affect the coputation time. The sorting makes it o(n) straight away


# NOTE: THIS CANNOT BE USED! I NEED THE INDICES OF THE ORIGINAL SEQUENCE
# def _nums_asc_no_rep(nums: list[int]) -> list[int]:
#     return sorted(list(set(nums)), reverse=False)


# BRUTE FORCE LOGIC: since this loops over the sequence twice it is o(n^2)
def twoSum(nums: list[int], target: int) -> list[int]:
    if not _contraints_met(nums=nums, target=target):
        raise ValueError("The used arguments are not a valid input.")
    n: int = len(nums)
    for idx in range(n):  # this is missing a loop to avoid repeating indices
        for idx2 in range(idx + 1, n):
            if nums[idx] + nums[idx2] == target:
                return [idx, idx2]
    raise ValueError(f"No two indices of {nums} can be chosen to add up to {target}.")


# Optimized Logic: The idea is to store in a dict when the match was found This is O(n)!
def twoSum_approach2(nums: list[int], target: int) -> list[int]:
    if not _contraints_met(nums=nums, target=target):
        raise ValueError("The used arguments are not a valid input.")
    seen_matches: dict[int, int] = {}

    for idx, value in enumerate(nums):
        value_to_see: int = target - value
        if value_to_see in seen_matches:
            return [seen_matches[value_to_see], idx]
        seen_matches[value] = idx
    raise ValueError(f"No two indices of {nums} can be chosen to add up to {target}.")


array: list[int] = [2222222, 2222222]  # A pair with not a unique solution

target: int = 4444444

print(twoSum_approach2(nums=array, target=target))
print(twoSum(nums=array, target=target))
