print("Enter no of semester:")
n = int(input())
print(n)

sem = []
for i in range(n):
    print(f"Enter no of subjects in {i+1} semester:")
    s = int(input())
    print(s)
    sem.append(s)

ans = []
for i in range(n):
    print(f"Marks obtained in semester {i+1}:")
    max_mark = float('-inf')
    invalid = False
    for j in range(sem[i]):
        mark = int(input())
        print(mark)
        if mark < 0 or mark > 100:
            invalid = True
        max_mark = max(max_mark, mark)
    if invalid:
        print("You have entered invalid mark.")
        exit()
    ans.append(max_mark)

for i in range(n):
    print(f"Maximum mark in {i+1} semester:{ans[i]}")
