# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
arr=list(map(int,input().split()))
lst=set(arr)
seen=[]
found=False
if len(lst)<3:
   
    found=True
if found:
     print("-1")
else:
    for word in lst:
        
        seen.append(word)
    first=float('-INF')
    second=float('-INF')
    third=float('-INF')
    for i in range(0,len(seen)):
        if seen[i]>first:
            
            third=second
            second=first
            first=seen[i]
        elif seen[i]>second:
            third=second
            second=seen[i]
        elif seen[i]>third:
            third=seen[i]
    print(third)
    
    
