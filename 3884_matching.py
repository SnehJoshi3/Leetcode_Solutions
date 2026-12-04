# Two pointers
class Solution:
    def firstMatchingIndex(self, s: str) -> int:
        left = 0
        right = len(s) -1
        while left <= right :
            if s[left] == s[right]:
                return left
            left = left + 1
            right = right - 1
        return -1
