class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) == 0:
            return 0
        
        max_len = 1
        seen = set()
        left = 0

        for right in range(len(s)):
            if s[right] not in seen:
                seen.add(s[right])
                if right == len(s) - 1:
                    max_len = max(max_len, right - left + 1)
            else:
                max_len = max(max_len, right - left)
                # if right == len(s) - 2:
                #     break
                for checker in range(left, right):
                    if s[checker] != s[right]:
                        seen.remove(s[checker])
                    else:
                        left = checker + 1
                        break
            
        return max_len