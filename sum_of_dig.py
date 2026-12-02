n=int(input())
s=str(n)
arr=[]
for i in range(0,len(s)):
    arr.append(int(s[i]))
if n>=100 or n<=8:
    print("Invalid Input")
else:
    
    
    print(f"Sum of Digit {n} is {sum(arr):03d}")
