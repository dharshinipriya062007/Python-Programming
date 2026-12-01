a,b,c,d=map(int,input().split())
print(f"Total Expenses: {b+c+d}")
print(f"Monthly Savings: {a-(b+c+d)}")
print(f"Annual Savings: {12*(a-(b+c+d))}")
