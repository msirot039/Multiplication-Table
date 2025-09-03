print("Enter number of rows: ")
row = int(input())

print("Enter number of columns: ")
col = int(input())

print("Enter number to search: ")
search = int(input())

for x in range(1, row + 1):
    for y in range(1, col + 1):
        num = x * y
        if num == search:
            print(f"[{num}]", end="  ")
        else:
            print(num, end="  ")
    print()
