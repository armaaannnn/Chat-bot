
nums=[8,1,2,2,3]

temp=[1,2,2,3,8]

d={}

for i,num in enumerate(temp):
    d[num]=i
    
ret=[]

for i in nums:
    ret.append(d[i])

