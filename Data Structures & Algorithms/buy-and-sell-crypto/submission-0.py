class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # choose a buy price
        # if there's a better buy price in the future, switch to that instead (lower price)

        # we iterate through the array, assume the buy price is 0th index
        # the iterating pointer is the sell price to find max profit
        # but if we see a lower buy price, the buy pointer moves to this and we continue finding the sell price

        if len(prices) <= 1:
            return 0

        buy = prices[0]
        maxProfit = 0

        for sell in range(1, len(prices)):
            if prices[sell] < buy:
                buy = prices[sell]
            else:
                profit = prices[sell] - buy
                maxProfit = max(maxProfit, profit)
        
        return maxProfit