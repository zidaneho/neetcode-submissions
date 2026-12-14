class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if len(s) <= 0:
            return 0
        left = 0
        longest_substr = 1
        dupe_set = set()
        dupe_set.add(s[left])
        for right in range(1,len(s)):
            if s[right] not in dupe_set:
                dupe_set.add(s[right])
            else:
                while s[left] != s[right]:
                    dupe_set.remove(s[left])
                    left += 1
                #now left must be the duplicate value
                left += 1
            longest_substr = max(longest_substr, right - left+1)
        return longest_substr