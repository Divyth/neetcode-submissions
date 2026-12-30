class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:

        def canSplit(nums, maxSum, k):
            totalSplit = 1
            currSum = 0

            for num in nums:
                if currSum + num <= maxSum:
                    currSum += num
                else:
                    totalSplit += 1
                    currSum = num
            return totalSplit <= k

        l = max(nums)
        r = sum(nums)
        ans = -1
        while l <= r:
            mid = l + (r-l) // 2

            if canSplit(nums, mid, k):
                ans = mid
                r = mid - 1

            else:
                l = mid + 1

        return ans
        