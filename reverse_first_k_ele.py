# Enter your code here. Read input from STDIN. Print output to 
n=int(input())
arr=list(map(int,input().split()))
k=int(input()) 
temp=[]
res=[]
i=0
while i<len(arr):
    stop=i+k
    temp=[]
    while i<len(arr) and i<stop :
        temp.append(arr[i])
        i+=1
    temp.reverse()
    res=res+temp
    
print(*res)
