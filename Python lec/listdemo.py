#insert(i,), append(), extend()

#insert and append
'''alist=["armaan",21,90.90]
#alist[2]="MCA"
alist.insert(3,"MCA")#shift the values to right

alist.insert(4,"Pune")
alist.insert(8,"abc@gmail.com")
alist.insert(-1,"987736851")
alist.append("MIT")

print(alist)'''

'''#Extend 
alist=["armaan",21,90.90]
blist=list((77.99,"FY ","DIV C"))
print(alist)
print(blist)
alist.extend(blist)
print("After Extend: ",alist)'''

#remove will remove the first occurance of the word in the list

'''def removeword(word,alist):
    if word in alist:
        alist.remove(word)
        removeword(word,alist)
    else:
        print(alist)
        
removeword("the",alist)'''
        
'''alist=["the","name","of","the","school","is","the"]
word="the"


def removewords(word,alist):
    while word in alist:
        alist.remove(word)
        print(alist)
        
removewords(word,alist)'''

'''alist=["armaan",21,90.90]
print("Before pop()",alist)
alist.pop(2)
alist.pop(-1)
print("After pop()",alist)'''

'''alist=["armaan",198,"MCA","Pune",21]
print(alist)
del alist[4]
print(alist)
del alist[-1]
print(alist)
del alist[2:-1]
print(alist)
del alist
print("list elements : ",alist)'''

alist=["armaan",198,"MCA","Pune",21]
print(alist)
alist.clear()
print("list elements : ",alist)

alist=[67,68,24,561,43,23]
print(alist)
alist.sort()
print(alist)
alist.sort(reverse=True)
print(alist)
alist.reverse()
print(alist)

#you have to create two list(heterogeneous).write a program to sort the list and also seperate the heterogenous list.
