# Enter your code here. Read input from STDIN. Print output to 
n=int(input())
arr=list(map(int,input().split()))
res=[]

for i in range(0,len(arr)):
    found=False
    for j in range(i+1,len(arr)):
        if arr[i]>arr[j]:
            res.append(arr[j])
            found=True
            break
    if not found:
        res.append("-1")
    
print(*res)
