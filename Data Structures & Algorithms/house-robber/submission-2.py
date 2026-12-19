class Solution:
    def rob(self, nums: List[int]) -> int:
        self.cache = [-1] * len(nums)
        self.recurse(nums,0)
        return self.cache[0]

    def recurse(self,array,index):
        if index >= len(array):
            return 0
        if index == len(array) -1:
            self.cache[index] = array[index]
            return array[index]
        if self.cache[index] != -1:
            return self.cache[index]

        money_1 = self.recurse(array,index+1)
        money_2 = self.recurse(array,index+2)

        self.cache[index] = max(money_1,money_2+array[index])
        return self.cache[index]
        


        