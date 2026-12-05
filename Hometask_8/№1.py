from typing import List


class Solution:
    def maxSubarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        pref = [0]
        for i in range(n):
            pref.append(pref[i] + nums[i])

        max_sum = pref[k]

        for i in range(1, n - k + 1):
            current_sum = pref[i + k] - pref[i]
            max_sum = max(max_sum, current_sum)

        return max_sum

# Временная сложность: O(n) - построение префиксных сумм и перебор подмассивов.
# Пространственная сложность: O(n) - хранение массива префиксных сумм
# Оптимизация: уменьшение сложности с O(n*k) до O(n)
