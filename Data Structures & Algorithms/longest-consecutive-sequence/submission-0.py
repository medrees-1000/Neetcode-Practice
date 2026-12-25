class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        unique = set(nums)
        longest = 0
        for x in unique:
            curr = x
            streak = 1
            if x-1 in unique:
                continue 
            while curr+1 in unique: 
                curr += 1
                streak += 1
                
            longest = max(longest, streak)
        return longest 