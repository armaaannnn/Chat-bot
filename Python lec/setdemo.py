setobj={1,2,3,4,"armaan","MIT","MCA"}
sobj={2,3,1,5,4} #Output will be in ascending order
setvar=set()
print(type(setvar))
print("Set: ",setobj)

for val in setobj:
    print(val,end=" ")
    
sobj={"armaan"}
sobj.add("MCA")
