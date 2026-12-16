class Solution:
    def rotate(self, nums: List[int], k: int) -> None:
        def arrReverse(l,r):
            while l < r:
                nums[l], nums[r] = nums[r], nums[l]
                l += 1
                r -= 1
        n = len(nums)
        k %= n
        arrReverse(0, n-1)
        arrReverse(0, k-1)
        arrReverse(k, n-1)