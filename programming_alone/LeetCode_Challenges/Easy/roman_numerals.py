# Roman numerals are represented by seven different symbols: I, V, X, L, C, D and M.

# Symbol       Value
# I             1
# V             5
# X             10
# L             50
# C             100
# D             500
# M             1000
# For example, 2 is written as II in Roman numeral, just two ones added together. 12 is written as XII, which is simply X + II. The number 27 is written as XXVII, which is XX + V + II.

# Roman numerals are usually written largest to smallest from left to right. However, the numeral for four is not IIII. Instead, the number four is written as IV. Because the one is before the five we subtract it making four. The same principle applies to the number nine, which is written as IX. There are six instances where subtraction is used:

# I can be placed before V (5) and X (10) to make 4 and 9.
# X can be placed before L (50) and C (100) to make 40 and 90.
# C can be placed before D (500) and M (1000) to make 400 and 900.
# Given a roman numeral, convert it to an integer.


# Example 1:

# Input: s = "III"
# Output: 3
# Explanation: III = 3.
# Example 2:

# Input: s = "LVIII"
# Output: 58
# Explanation: L = 50, V= 5, III = 3.
# Example 3:

# Input: s = "MCMXCIV"
# Output: 1994
# Explanation: M = 1000, CM = 900, XC = 90 and IV = 4.


# Constraints:

# 1 <= s.length <= 15
# s contains only the characters ('I', 'V', 'X', 'L', 'C', 'D', 'M').
# It is guaranteed that s is a valid roman numeral in the range [1, 3999].


class Solution:
    @staticmethod
    def _constraint(string: str) -> bool:
        valid_characters: set[str] = {"I", "V", "X", "L", "C", "D", "M"}
        return 1 <= len(string) <= 15 and set(string).issubset(valid_characters)

    def roman_conversion(self, string: str) -> int:

        character_list: list[str] = list(string)

        char_to_value: dict[str, int] = {
            "M": 1000,
            "CM": 900,
            "D": 500,
            "CD": 400,
            "C": 100,
            "XC": 90,
            "L": 50,
            "XL": 40,
            "X": 10,
            "IX": 9,
            "V": 5,
            "IV": 4,
            "I": 1,
        }

        summation: int = 0
        i: int = 0
        while i < len(character_list):
            if (
                i + 1 < len(string)
                and "".join([character_list[i], character_list[i + 1]]) in char_to_value
            ):
                summation += char_to_value[
                    "".join([character_list[i], character_list[i + 1]])
                ]
                i += 2
            else:
                summation += char_to_value[character_list[i]]
                i += 1

        return summation


if __name__ == "__main__":
    solution: Solution = Solution()

    test_strings = ["III", "MCMXCIV", "LVIII"]

    for string in test_strings:
        print(
            f"The roman numeral {string} has the value {solution.roman_conversion(string)}"
        )
