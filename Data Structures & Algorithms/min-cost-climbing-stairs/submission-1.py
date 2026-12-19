class Solution:
    def minCostClimbingStairs(self, cost: List[int]) -> int:
        self.cache = [-1] * len(cost)
        self.recurse(cost,0)
        self.recurse(cost,1)
        return min(self.cache[0],self.cache[1])


    def recurse(self,array,index) -> int:
        if index >= len(array):
            return 0
        if self.cache[index] != -1:
            return self.cache[index]

        cost_1 = self.recurse(array,index+1)
        cost_2 = self.recurse(array,index+2)

        min_cost = min(cost_1,cost_2)
        self.cache[index] = min_cost + array[index]

        return self.cache[index]