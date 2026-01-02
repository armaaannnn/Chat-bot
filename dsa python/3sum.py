
def threeSum(nums):
    
    triplets=[]
    
    nums.sort()
    
    for index,val in enumerate(nums):
        
        if (index>0) & (val==nums[index-1]):
            continue
        
        left=index+1
        right=len(nums)-1
        
        while left>right:
            currentsum=val+nums[left]+nums[right]
            
            if currentsum>0:
                right-=1
            elif currentsum<0:
                left+=1
            else:
                triplets.append(val,nums[left],nums[right])
                left+=1

                while(left<right)&(nums[left]==nums[left-1]):
                    left+=1
    return triplets