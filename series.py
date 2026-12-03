n=int(input())
inc_number=2
res=[1]
for i in range(0,n-1):
    res.append(res[-1]+inc_number)
    inc_number+=1
print(f"Number series from 1 to {n} is {" ".join(map(str,res))}")
