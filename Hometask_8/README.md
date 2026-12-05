# Домашнее задание 8

1. Максимальная сумма среди подмассивов длины `k` — близкая задача [LeetCode 643: Maximum Average Subarray I](https://leetcode.com/problems/maximum-average-subarray-i/); здесь нужно вернуть сумму, а не среднее. Метод `maxSubarraySum(nums, k)`.
2. Количество подмассивов с суммой `k` — [LeetCode 560: Subarray Sum Equals K](https://leetcode.com/problems/subarray-sum-equals-k/). Метод `subarraySum(nums, k)`.
3. Максимальная длина подмассива с одинаковым количеством нулей и единиц — [LeetCode 525: Contiguous Array](https://leetcode.com/problems/contiguous-array/). Метод `findMaxLength(nums)`.
4. Минимальный элемент отсортированного и циклически сдвинутого массива — [LeetCode 153: Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/). Метод `findMin(nums)`.
5. Проверка правильности последовательности круглых скобок через префиксные суммы — близкая задача [LeetCode 20: Valid Parentheses](https://leetcode.com/problems/valid-parentheses/), которая также учитывает квадратные и фигурные скобки. Функция `isValid(s)`.

Тесты запускаются из корня репозитория: `python -m pytest Hometask_8/tests`.
