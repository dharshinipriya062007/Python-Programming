# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
i=0
vowel={'a','e','i','u','o','A','E','I','O','U'}
while i<len(s):
    if s[i] in vowel:
        s=s.replace(s[i],"")
        i+=1
    else:
        i+=1
print(s)
    
