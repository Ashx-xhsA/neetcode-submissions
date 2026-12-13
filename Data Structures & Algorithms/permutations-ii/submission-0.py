class Solution:
    def permuteUnique(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        used = [False for _ in range(len(nums))]
        track = []
        def backtrack():
            for i in range(len(nums)):
                if len(track) == len(nums):
                    res.append(track.copy())
                    return
                if used[i]:
                    continue
                
                if i >= 1 and nums[i] == nums[i-1] and not used[i-1]:
                    continue
                
                track.append(nums[i])
                used[i] = True

                backtrack()

                track.pop()
                used[i] = False
        backtrack()
        return res

        