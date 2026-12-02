class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        maxp =0
        mini = prices[0]
        for i in prices:
            if i<mini:
                mini = i
            if (i-mini)>maxp:
                maxp = i-mini     

        return maxp


