# Given an integer x, return true if x is a palindrome, and false otherwise.


# Example 1:

# Input: x = 121
# Output: true
# Explanation: 121 reads as 121 from left to right and from right to left.

# Example 2:

# Input: x = -121
# Output: false
# Explanation: From left to right, it reads -121. From right to left, it becomes 121-. Therefore it is not a palindrome.

# Example 3:

# Input: x = 10
# Output: false
# Explanation: Reads 01 from right to left. Therefore it is not a palindrome.


# Constraints:

# -2^31 <= x <= 2^31 - 1


class Solution:
    @staticmethod
    def _constraint(candidate: int) -> bool:
        """Verify if the problem constaints are met"""
        return -(2**31) <= candidate <= 2**31 - 1

    def isPalindrome(self, candidate: int) -> bool:
        """Function to know if an integer is a palindrome"""

        if not self._constraint(candidate):
            raise ValueError(f"The integer {candidate} is out of bounds")

        if candidate < 0 or (candidate > 0 and candidate % 10 == 0):
            return False
        else:
            reverse: int = 0
            remaining: int = candidate

            while reverse < remaining:
                reverse = 10 * reverse + remaining % 10
                remaining = remaining // 10

            return remaining == reverse // 10 or remaining == reverse


if __name__ == "__main__":
    solution: Solution = Solution()

    test_cases: list[int] = [-12, 0, 7, 8, 10, 20, 121]

    for n in test_cases:
        print(f" {n} -> {solution.isPalindrome(n)}")
