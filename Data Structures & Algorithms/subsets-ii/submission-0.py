class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = [[]]
        for j in range(len(nums)):
            num = nums[j]
            for i in range(len(res)):
                if j > 0 and num == nums[j-1]:
                    if res[i] and res[i][-1] == num:
                        res.append(res[i]+[num])
                else:
                    res.append(res[i]+[num])
        return res