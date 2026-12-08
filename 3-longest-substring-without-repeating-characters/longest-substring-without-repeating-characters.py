class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left=0
        total=0
        hash_set=set()
        for i in range(len(s)):
            while s[i] in hash_set:
                hash_set.remove(s[left])
                left+=1
            total=max(total,i-left+1)
            hash_set.add(s[i])
        return total