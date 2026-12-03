a=int(input())
b=int(input())
if a>b or a>999 or a<0:
    
    print("Invalid Input")
elif  b>999 or b<1:
    print("Invalid Input")
else:
    count=0
    res=[]
    temp=b
    while temp>0:
        dig=temp%10
        count+=1
        temp=temp//10
    for i in range(a,b+1):
        res.append(f"{i:0{count}d}")
    print(" ".join(map(str,res)))
