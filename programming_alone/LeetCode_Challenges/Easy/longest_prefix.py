# Write a function to find the longest common prefix string amongst an array of strings.

# If there is no common prefix, return an empty string "".


# Example 1:

# Input: strs = ["flower","flow","flight"]
# Output: "fl"
# Example 2:

# Input: strs = ["dog","racecar","car"]
# Output: ""
# Explanation: There is no common prefix among the input strings.


# Constraints:

# 1 <= strs.length <= 200
# 0 <= strs[i].length <= 200
# strs[i] consists of only lowercase English letters if it is non-empty.


class Solution:
    """Solution of the longest common prefix problem"""

    @staticmethod
    def _compare_two(s1: str, s2: str) -> str:
        """Compare the common prefix between two strings"""
        common_prefix: str = ""

        for index in range(len(s1)):
            if s1[index] == s2[index]:
                common_prefix += s1[index]
            else:
                break

        return common_prefix

    def longestCommonPrefix(self, strs: list[str]) -> str:
        common_prefix: str = ""
        # easiest case: empty list
        if strs == []:
            return common_prefix

        # Next easy case: a single element in the list:
        if len(strs) == 1:
            return strs[0]

        # Non-empty list: we order the strings in ascending order of length. The common prefix will not
        # be longer than the shortest of all the words (will also help with possible index errors in the loop)

        strs_ordered = sorted(strs, key=len)
        # we compare the first two words: if there is no prefix between there is no common prefix at all,

        if self._compare_two(strs_ordered[0], strs_ordered[1]) == "":
            return ""
        else:
            common_prefix = self._compare_two(strs_ordered[0], strs_ordered[1])

        for str in range(2, len(strs)):
            common_prefix = self._compare_two(common_prefix, strs_ordered[str])
            if common_prefix == "":
                return ""
            else:
                common_prefix = self._compare_two(common_prefix, strs_ordered[str])

        return common_prefix


if __name__ == "__main__":
    solution: Solution = Solution()

    strs = ["reflower", "fl"]

    print(solution.longestCommonPrefix(strs))
