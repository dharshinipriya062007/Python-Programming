a=input()
if a>='A' and a<='Z':
    print(f"The Given Character {a} is Upper Case...")
elif a>='a' and a<='z':
    print(f"The Given Character {a} is Lower Case...")
elif a>='0' and a<='9':
    print(f"The Given Character {a} is Number...")
else:
    print(f"The Given Character {a} is Symbol...")
