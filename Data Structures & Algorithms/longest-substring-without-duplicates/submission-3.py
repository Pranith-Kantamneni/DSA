class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        se = set()
        maxi = 0
        left = 0
        right =0
        while right<len(s):
            if s[right] not in se:
                se.add(s[right])
                right = right +1
            else: 
                se.remove(s[left])
                left = left +1
            maxi =  max((right - left),maxi)
        return maxi
