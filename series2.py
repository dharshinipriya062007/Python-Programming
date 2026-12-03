
# Enter your code here. Read input from STDIN. Print output to STDOUT
n=int(input())  


res=[]


for i in range(1,n+1):
   
    res.append(i*2)
print(f"Number series from 1 to {n} is {" ".join(map(str,res))}")
