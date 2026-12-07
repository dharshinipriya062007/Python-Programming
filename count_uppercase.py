# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
count=0
for i in range(len(s)):
    if s[i]>="A" and s[i]<="Z":
        count+=1
print(count)
