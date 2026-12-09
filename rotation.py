# Enter your code here. Read input from STDIN. Print output to STDOUT
s=input()
goal=input()
found=False
for i in range(len(s)):
    t=s[i+1:]+s[:i+1]
    if t==goal:
        print("true")
        found=True
        break
if not found:
    print("false")
