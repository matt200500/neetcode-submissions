class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        self.coin_cache = {0:0}
        self.recurse(coins,amount)

        if self.coin_cache[amount] == float("inf"):
            return -1
        
        return self.coin_cache[amount]

    def recurse(self,coins,remaining_amount):
        if remaining_amount < 0:
            return float("inf")
        if remaining_amount in self.coin_cache:
            return self.coin_cache[remaining_amount]
        
        coins_used = float("inf")
        for coin in coins:
            result = self.recurse(coins,remaining_amount - coin)
            coins_used = min(result+1,coins_used)
        
        self.coin_cache[remaining_amount] = coins_used
        return coins_used








