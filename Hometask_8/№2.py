from typing import List


class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        pref = [0]
        for i in range(n):
            pref.append(pref[i] + nums[i])

        a = {0: 1}
        count = 0

        for i in range(1, len(pref)):
            target = pref[i] - k

            if target in a:
                count += a[target]
            if pref[i] in a:
                a[pref[i]] += 1
            else:
                a[pref[i]] = 1

        return count


# Временная сложность: O(n) в среднем, поскольку поиск и обновление словаря выполняются за O(1) в среднем.
# Пространственная сложность: O(n) — хранение  массива префиксных сумм и словаря.
