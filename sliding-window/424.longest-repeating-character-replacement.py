#
# @lc app=leetcode id=424 lang=python3
#
# [424] Longest Repeating Character Replacement
#


# @lc code=start
class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        m = {}
        res = 0

        def find_most_occurring():
            return max(m.values(), default=0)

        for r in range(len(s)):
            if s[r] not in m:
                m[s[r]] = 0
            m[s[r]] += 1

            curr_length = (r - l) + 1
            replacements = curr_length - find_most_occurring()

            while replacements > k:
                m[s[l]] -= 1
                l += 1
                curr_length = (r - l) + 1
                replacements = curr_length - find_most_occurring()

            res = max(res, curr_length)

        return res


# @lc code=end
