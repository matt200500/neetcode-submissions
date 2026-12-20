class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        max_product = previous_max_product = previous_min_product = nums[0]
        for index in range(1,len(nums)):
            temp_prev_max = previous_max_product
            previous_max_product = max(nums[index],previous_max_product * nums[index],previous_min_product * nums[index])
            max_product = max(max_product,previous_max_product)
            previous_min_product = min(nums[index],temp_prev_max * nums[index],previous_min_product * nums[index])

        return max_product
    
        