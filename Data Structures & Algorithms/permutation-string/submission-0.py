class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        s1_freq = {}
        s2_freq = {}

        n = len(s1)

        if n > len(s2):
            return False

        for ch in s1:
            s1_freq[ch] = s1_freq.get(ch, 0) + 1

        for i in range(n):
            s2_freq[s2[i]] = s2_freq.get(s2[i], 0) + 1

        left = 0
        right = n - 1

        while right < len(s2):
            if s1_freq == s2_freq:
                return True

            s2_freq[s2[left]] -= 1

            if s2_freq[s2[left]] == 0:
                del s2_freq[s2[left]]

            left += 1
            right += 1

            if right < len(s2):
                s2_freq[s2[right]] = s2_freq.get(s2[right], 0) + 1

        return False