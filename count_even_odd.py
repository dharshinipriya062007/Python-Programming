n=int(input())
arr=list(map(str,input().split()))
freq={}
found=False
for i in range(0,len(arr)):
    freq[arr[i]]=freq.get(arr[i],0)+1
for key,value in freq.items():
    if value%2!=0:
        print(key)
        found=True
        break
if not found:
    print("All are even")
