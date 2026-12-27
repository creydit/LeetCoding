class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        n = len(nums)
        already_seen = defaultdict(int)
        already_seen[0] = 1
        current_sum = 0
        ans = 0
        for i in range(n):
            current_sum += nums[i]
            remaining_sum = current_sum - k
            ans += already_seen[remaining_sum]
            already_seen[current_sum] += 1
        return ans