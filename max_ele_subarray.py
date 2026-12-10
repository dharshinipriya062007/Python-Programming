arr=list(map(int,input().split()))
k=int(input())
max_val=float('-INF')
res=[]
for i in range(0,len(arr)-k+1):
    max_val=0
    for j in range(i,i+k):
        max_val=max(arr[j],max_val)
    res.append(max_val)
print(" ".join(map(str,res)))
