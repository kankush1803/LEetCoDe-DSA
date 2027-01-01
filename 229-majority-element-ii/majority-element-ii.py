class Solution:
    def majorityElement(self, nums: list[int]) -> list[int]:
        ans=[]
        freq={}

        for num in nums:
            if num not in freq:
                freq[num]=0

            freq[num]+=1

            if freq[num] > len(nums)//3:
                if num not in ans:
                    ans.append(num)

        return ans
        