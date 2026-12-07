s=input()
a=input()
b=input()
res=""
for i in range(len(s)):
    if s[i]==a:
        res+=b
    elif s[i]==b:
        res+=a
    else:
        res+=s[i]
print(res)
