class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        curr_sum =0
        res =0
        prefix = {0:1}
        for n in nums:
            curr_sum+=n
            diff = curr_sum -k
            if diff in prefix:
                res+=prefix.get(diff,0)
            prefix[curr_sum]=prefix.get(curr_sum,0)+1
        return res