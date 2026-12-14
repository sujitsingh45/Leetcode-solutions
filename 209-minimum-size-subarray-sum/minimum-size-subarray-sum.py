class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        left=0 #to access from the left side 
        min_length=float('inf')
        total=0 #to get the total sum
        for right in range(len(nums)):
            total+=nums[right] #expand the array
            while total>=target: #to shrin and calculate minimal length of the array
                min_length=min(min_length,right-left+1) #calculate the minimum length
                total-=nums[left] #decrease the size when its greater the the target
                left=left+1
        if min_length==float('inf'):  #return 0 if not subarray dosen't exist
            return 0
        return min_length #return the length

        #time complexity:O(n)
        #space complexity:O(1)


        