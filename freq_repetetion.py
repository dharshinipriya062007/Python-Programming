n,target=map(int,input().split())
arr=list(map(int,input().split()))
freq={}
for i in range(len(arr)):
    freq[arr[i]]=freq.get(arr[i],0)+1
ans=freq.get(target,0)
if ans>=2:
    print(ans-1)
else:
    print("0")
