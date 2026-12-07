s=input()
def digitcount(s):
    for i in range(1,len(s)):
        if s[i]>="0" and s[i]<="9":
            return True
    return False
def iscapital(s):
    for i in range(0,len(s)):
        if s[i]>="A" and s[i]<="Z":
            return True
    return False
def slash(s):
    for i in range(0,len(s)):
        if s[i]=="/":
            return True
    return False
        

count=0
if not (s[0]>="0" and  s[0]<="9"):
    count+=1

if len(s)>=4:
    count+=1
if digitcount(s):
    count+=1
if len(s.split(" "))==1:
    count+=1
if iscapital(s):
    count+=1
if not slash(s):
    count+=1
if count==6:
    print("Your Password is Valid")
else:
    print("Your Password is Invalid")
