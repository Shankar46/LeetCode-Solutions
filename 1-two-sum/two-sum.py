class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map={}
        for i,j in enumerate(nums):
            temp=target-j
            if temp in hash_map:
                return [hash_map[temp],i]
            hash_map[j]=i
        return []
        