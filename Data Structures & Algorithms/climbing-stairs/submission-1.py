class Solution:
    def climbStairs(self, n: int) -> int:
        self.memorized_array = [-1] * (n + 1)
        self.dp(n,0)
        print(self.memorized_array)
        return self.memorized_array[0]


    def dp(self,n,index):
        if index == n:
            self.memorized_array[index] = 1
            return 1
        elif index > n:
            return 0
        elif self.memorized_array[index] != -1:
            return self.memorized_array[index] 
        
        result_1 = self.dp(n,index+1)
        result_2 = self.dp(n,index+2)
        self.memorized_array[index] = result_1 + result_2
        return self.memorized_array[index]
        
        