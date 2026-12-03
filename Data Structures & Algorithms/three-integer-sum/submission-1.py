class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n):
            # if list only consists of positive numbers, no 0s
            # if starting point is postive since sorted
            if nums[i] > 0:
                break 
            #check for duplicates 
            elif i > 0 and nums[i] == nums[i-1]:
                continue # restart loop and increment i
            
            low, high = i+1, n-1
            while low < high:
                sum = nums[low] + nums[high] + nums[i]
                if sum == 0:
                    res.append([nums[low],nums[high],nums[i]])
                    low, high = low + 1, high - 1
                    #check for duplicates 
                    while low < high and nums[low] == nums[low-1]:
                        low += 1
                    #check for duplicates 
                    while low < high and nums[high] == nums[high+1]:
                        high -= 1
                elif sum < 0:
                    low += 1
                else:
                    high -= 1
        return res
            
