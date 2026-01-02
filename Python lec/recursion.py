'''def fibonnaci(n):
    if n<=0:
        return "Inavild Output"
    elif n==1:
        return 0
    elif n==2:
        return 1
    else:
        return fibonnaci(n-1)+fibonnaci(n-2)

print(fibonnaci(7))'''

'''def is_palindrome(s):
    if len(s)<=1:
        return True
    elif s[0] != s[-1]:
        return False
    else:
        return is_palindrome(s[1:-1])
    
print(is_palindrome("madam"))
print(is_palindrome("hello"))'''

'''def revNum(num):
    if num>0:
        rem=num%10
        num=num//10
        print(rem)
        revNum(num)

revNum(1234)''' 

def strrev(str,len):
    if len!=0:
        print(str[len-1],end="")
        strrev(str,len=len-1)
        
strrev("Armaan",6)