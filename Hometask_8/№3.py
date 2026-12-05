from typing import List


class Solution:
    def findMaxLength(self, nums: List[int]) -> int:
        
        for i in range(len(nums)):
            if nums[i] == 0:
                nums[i] = -1

        n = len(nums)
        pref = [0]
        for i in range(n):
            pref.append(pref[i] + nums[i])

        d = {0: 0}
        max_length = 0

        for i in range(1, len(pref)):

            if pref[i] in d:
                length = i - d[pref[i]]
                max_length = max(max_length, length)
            else:
                d[pref[i]] = i

        return max_length
