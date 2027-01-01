class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        max_product = nums[0]
        current_max = nums[0]
        current_min = nums[0]

        for i in range(1, len(nums)):
            num = nums[i]

            temp = current_max

            current_max = max(
                num,
                current_max * num,
                current_min * num
            )

            current_min = min(
                num,
                temp * num,
                current_min * num
            )

            max_product = max(max_product, current_max)

        return max_product
        