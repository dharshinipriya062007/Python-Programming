# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())
k=1
res=[]
j=1
for i in range(1,n+1):
    if i%2!=0:
        res.append(2*k)
        k+=1
    else:
        res.append(3*j)
        j+=1
        
print(f"Number series from 1 to {n} is {" ".join(map(str,res))}")
