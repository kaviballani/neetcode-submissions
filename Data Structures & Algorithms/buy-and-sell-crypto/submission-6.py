class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        low = prices[0]
        max = 0
        for i in prices:
            low = min(i, low)
            profit = i - low
            if profit > max:
                max = profit
        return max
        
            



















## this was all wrong but it took me so long to write i just want to save it somewhere

######
        # # have a list of profit pairs
        # pmax = 0
        # # if a pair has greater profit than the last, remove the last pair
        # while True:
        #     last_day = len(prices)
        #     if last_day == 1:
        #         return pmax
        #     left = prices [: last_day//2]
        #     right = prices[last_day // 2: last_day]
        #     for i in range(len(left)):
        #         buy = left[i]
        #         # how do we not check every element against every other element?
        #         for j in range(len(right)):
        #             if right[j] > left[i]:
        #                 profit = right[j] - buy
        #                 if profit > pmax:
        #                     pmax = profit
        #     prices = prices[0 : last_day - 1]



        