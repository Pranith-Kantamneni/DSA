class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        freq: dict[str, int] = {}
        left = 0
        max_freq = 0
        maxi = 0

        for right in range(len(s)):
            ch = s[right]
            freq[ch] = freq.get(ch, 0) + 1
            max_freq = max(max_freq, freq[ch])

            # Number of characters that need replacement in s[left:right+1]
            # is (right - left + 1) - max_freq
            while (right - left + 1) - max_freq > k:
                freq[s[left]] -= 1
                left += 1

            maxi = max(maxi, right - left + 1)

        return maxi