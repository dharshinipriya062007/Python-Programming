# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
count=0
ans=0
arr=list(map(int,input().split()))
for i in range(0,len(arr)):
    count=0
    for j in range(0,i):
        if arr[i]>arr[j]:
            count+=1
    if count==i:
        ans+=1
print(ans)
    
