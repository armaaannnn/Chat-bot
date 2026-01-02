'''def sortedSquares(self,nums):
    
    nums:List[Int]
    sq_list=[num**2 for num in nums]
    sq_list.sort()
    
    return sq_list'''

'''def sortedSqaures(self,A):
    answer=collections.deque()
    l,r=0,len(A)-1
    
    while l<=r:
        left,right=abs[A[l]],abs[A(r)]
        
        if left>right:
            answer.appendleft(left*left)
            l+=1
        else:
            answer.appendright(right*right)
            r-=1
        
    return list(answer)'''
    
#enumerate example
colors = ("red", "green", "blue")
for index,color in enumerate(colors):
    print(color,index)
