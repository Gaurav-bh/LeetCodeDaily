class Solution:
    def maximumAND(self, nums: List[int], k: int, m: int) -> int:
        ops = [0] * len(nums)  # Number of operations for each number
        ans = 0
        max_width = (max(nums) + k // m).bit_length()
        for bit in range(max_width - 1, -1, -1):
            target = ans | (1 << bit)  # Note: target includes the bits already set in ans
            for i, x in enumerate(nums):
                j = (target & ~x).bit_length()
                # j-1 is the highest bit where target is 1 and x is 0
                mask = (1 << j) - 1
                ops[i] = (target & mask) - (x & mask)

            # Greedy: pick the smallest m operation counts
            ops.sort()
            if sum(ops[:m]) <= k:
                ans = target  # This bit of the answer can be set to 1
        return ans