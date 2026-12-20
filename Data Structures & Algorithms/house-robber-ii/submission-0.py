class Solution:
    def rob(self, nums: List[int]) -> int:
        self.cache_1 = [-1] * len(nums)
        self.cache_2 = [-1] * len(nums)
        if len(nums) == 1:
            return nums[0]
        sum_1 = self.recurse(nums[0:len(nums)-1],0,self.cache_1)
        sum_2 = self.recurse(nums[1:len(nums)],0,self.cache_2)

        return max(sum_1,sum_2)
        
    def recurse(self,array,index,cache):
        if index >= len(array):
            return 0
        if cache[index] != -1:
            return cache[index]
        
        sum_1 = self.recurse(array,index+1,cache)
        sum_2 = self.recurse(array,index+2,cache)

        cache[index] = max(sum_1,sum_2 + array[index])
        return cache[index]