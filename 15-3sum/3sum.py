class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:
        ans=[]
        nums.sort()

        for i in range(len(nums)-1):
            if i >0 and nums[i]==nums[i-1]:
                continue
            j=i+1
            k=len(nums)-1
            while j<k:
                summ=nums[i]+nums[j]+nums[k]
                if  summ==0:
                    ans.append([nums[i],nums[j],nums[k]])
                    j+=1
                    k-=1
                    while j < k and nums[j] == nums[j-1]:
                        j += 1

                    # Skip duplicate right elements
                    while j < k and nums[k] == nums[k+1]:
                        k -= 1
                elif summ>0:
                    k-=1
                else:
                    j+=1
                
        return ans





