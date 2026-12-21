class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        cache = [0] * len(nums)
        max_found = 0
        for index in range(len(nums)-1,-1,-1):
            second_index = index + 1
            temp_max_length = 0
            while second_index < len(nums):
                if nums[second_index] > nums[index]:
                    temp_max_length = max(cache[second_index],temp_max_length)
                second_index += 1
        
            cache[index] = 1 + temp_max_length
            max_found = max(max_found,cache[index])
        return max_found


        

        
