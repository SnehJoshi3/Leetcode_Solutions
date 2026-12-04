class Solution:
    def findMirrorException(self, nums: list[int]) -> int:
        num = set(nums)
        for num in nums:
            if int(str(num)[::-1]) not in nums :
                return num
        return -1
