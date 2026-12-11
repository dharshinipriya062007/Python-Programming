# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
lst=set(arr)
seen=list(lst)
first=float('-INF')
found=False
second=float('-INF')
if len(lst)<2:
    
    found=True
if found:
    print("-1")
else:
    for i in range(0,len(seen)):
        if first<seen[i]:
            second=first
            first=seen[i]
        elif second<seen[i]:
            second=seen[i]
    print(second)
