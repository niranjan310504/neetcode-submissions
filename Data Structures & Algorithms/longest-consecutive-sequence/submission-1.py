class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        bund = set(nums)
        length = 0
        for i in bund:
            if i-1 not in bund:
                curr_len = 1
                while i + curr_len in bund:
                    curr_len+=1
                length = max(curr_len, length)
        return length

            