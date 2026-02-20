def maxsumkunique(nums,k):
    freq={}
    left=0
    curr_sum=0
    maxsum=0
    
    for right in range(len(nums)):
        freq[nums[right]]=freq.get(nums[right],0)+1
        curr_sum= curr_sum+nums[right]
        
        
        if right-left+1 > k:
            freq[nums[left]] -=1
            curr_sum -=nums[left]
            
            if freq[nums[left]]==0:
                del freq[nums[left]]
        
            left=left+1
            
        if right-left+1 == k:
            if len(freq)== k:
                maxsum=max(maxsum,curr_sum)
            
            
          
    return maxsum        
        
        
        
        
nums=[1,2,3,4,3]