class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:

        def canShip(weights, days, maxWeight):
            currWeight = 0
            day = 1

            for w in weights:
                if currWeight + w <= maxWeight:
                    currWeight += w
                else:
                    day += 1
                    currWeight = w
            return day <= days

        l = max(weights)
        r = sum(weights)
        ans = -1

        while l <= r:
            mid = l + (r-l) //2

            if canShip(weights, days, mid):
                ans = mid
                r = mid - 1

            else:
                l = mid + 1

        return ans
        