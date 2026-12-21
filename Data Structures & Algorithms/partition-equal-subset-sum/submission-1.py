class Solution:
    def canPartition(self, nums: List[int]) -> bool:
        total_sum = 0
        self.cache = {}
        for num in nums:
            total_sum += num
        if total_sum % 2 != 0:
            return False
        
        return self.recurse(nums,total_sum //2,0,0)



    def recurse(self,nums,total_sum,index,current_sum):
        if current_sum == total_sum:
            self.cache[(index,current_sum)] = True
            return True
        if index == len(nums):
            self.cache[(index,current_sum)] = False
            return False
        if (index,current_sum) in self.cache:
            return self.cache[(index,current_sum)]
        
        if nums[index] + current_sum <= total_sum:
            output = self.recurse(nums,total_sum,index+1,current_sum + nums[index])
            if output:
                self.cache[(index,current_sum)] = True
                return True

        output = self.recurse(nums,total_sum,index+1,current_sum)
        self.cache[(index,current_sum)] = output
        return output
