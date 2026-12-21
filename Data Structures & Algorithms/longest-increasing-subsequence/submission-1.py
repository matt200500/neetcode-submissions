class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        self.cache = {}
        return self.recurse(nums,0,-1)

    def recurse(self,nums,index,previous_index):
        if index == len(nums):
            return 0 
        
        if (index,previous_index) in self.cache:
            return self.cache[(index,previous_index)]

        take_output = 0
        if previous_index == -1 or nums[index] > nums[previous_index]:
            take_output = 1 + self.recurse(nums,index+1,index)
    
        skip_output = self.recurse(nums,index+1,previous_index)

        self.cache[(index,previous_index)] = max(take_output,skip_output)
        return self.cache[(index,previous_index)]

        
