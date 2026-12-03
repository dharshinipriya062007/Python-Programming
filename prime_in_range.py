a=int(input())
b=int(input())
if a>b:
    print("Provide valid input")
else:
    res=[]  
    for i in range(a,b+1):
        count=0
        for k in range(1,i+1):
            if i%k==0:
                count+=1
        if count==2:
            res.append(i)
     print(f"{" ".join(map(str,res))}")
        
        
