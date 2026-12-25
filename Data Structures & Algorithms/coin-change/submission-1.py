class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        ways = [float('inf')] * (amount + 1)

        ways[0] = 0
        for coin in coins:
            if coin > amount:
                continue
            ways[coin] = 1
        
        for i in range(1, amount + 1):
            for coin in coins:
                if i - coin >= 0:
                    ways[i] = min(ways[i], 1 + ways[i - coin])
        
        return ways[amount] if ways[amount] != float('inf') else -1