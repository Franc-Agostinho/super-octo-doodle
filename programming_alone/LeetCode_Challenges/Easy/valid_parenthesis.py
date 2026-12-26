# Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

# An input string is valid if:

# Open brackets must be closed by the same type of brackets.
# Open brackets must be closed in the correct order.
# Every close bracket has a corresponding open bracket of the same type.
 

# Example 1:

# Input: s = "()"

# Output: true

# Example 2:

# Input: s = "()[]{}"

# Output: true

# Example 3:

# Input: s = "(]"

# Output: false

# Example 4:

# Input: s = "([])"

# Output: true

# Example 5:

# Input: s = "([)]"

# Output: false

 

# Constraints:

# 1 <= s.length <= 10^^4
# s consists of parentheses only '()[]{}'.

class Solution:

    def isValid(self, str: str) -> bool:

        # empty string:
        if str == "":
            return True

        # non-empty str:
        if len(str) % 2 == 1:
            return False
        else:
            opening_brackets: list[str] = ["(","{","["]
            closing_brackets: list[str] = [")","}","]"]

            if str[0] in closing_brackets:
                return False

            compare = str[0]
            for i in range(1,len(str)):



        return False

    
if __name__ == "__main__":
