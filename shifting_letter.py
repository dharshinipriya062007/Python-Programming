# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
num=""
new_s=""
i=0
while i<len(s):
    num=""
    if s[i]>="0" and s[i]<="9":
        num+=s[i]
        k=i+1
        while k<len(s) and s[k]>="0" and s[k]<="9":
            num+=s[k]
            k+=1
        new_s+=chr(ord(s[i-1])+int(num))
        i=k 
    else:
        new_s+=s[i]
        i+=1
    
    
print(new_s)
