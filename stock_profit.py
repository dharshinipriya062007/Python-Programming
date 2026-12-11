n=int(input())
arr=list(map(int,input().split()))
max_val=float('-INF')
for i in range(0,n):
    for j in range(i+1,len(arr)):
        if arr[i]<arr[j]:
            max_val=max(arr[j]-arr[i],max_val)
print(max_val)
        
