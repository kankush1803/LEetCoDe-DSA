class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        freq={}
        ans=0
        max_count=0
        for num in nums:
            if num not in freq:
                freq[num]=0
            
            freq[num]+=1

                

            if freq[num]>max_count:
                max_count=freq[num]
                ans=num

            
        return ans

        