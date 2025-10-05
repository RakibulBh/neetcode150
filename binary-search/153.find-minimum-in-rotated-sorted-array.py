from typing import List

#
# @lc app=leetcode id=153 lang=python3
#
# [153] Find Minimum in Rotated Sorted Array
#


# @lc code=start
class Solution:
    def findMin(self, nums: List[int]) -> int:
        print(nums)
        # start a binary search
        l, r = 0, len(nums) - 1

        while l < r:
            mid = (l + r) // 2
            print("mid is now ", mid)
            if nums[mid] < nums[r]:
                r = mid - 1
            else:
                l = mid

        return nums[l]


# @lc code=end

# Local testing
if __name__ == "__main__":
    sol = Solution()
    test_cases = [4, 5, 6, 7, 0, 1, 2]
    answer = sol.findMin(test_cases)
    print(answer)
