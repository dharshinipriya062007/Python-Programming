# Enter your code here. Read input from STDIN. Print output to STDOUT
a=int(input())
b=int(input())
if a<=1 or a>99:
    print("Invalid Input")
elif b<=1 or b>99:
    print("Invalid Input")
else:
    even_sum=0
    odd_sum=0
    for i in range(a,b+1):
        if i%2==0:
            even_sum+=i
        else:
            odd_sum+=i
    print(f"The Even Sum value is {even_sum:.2f}")
    print(f"The Odd Sum value is {odd_sum:.2f}")
        
        
