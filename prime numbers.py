- Prime Numbers in a Range
n = int(input("Enter range (e.g. 50): "))

print(f"Prime numbers up to {n} are:")
for num in range(2, n+1):
    for i in range(2, num):
        if num % i == 0:
            break
    else: # for loop break avvakapote ne idi run avutundi
        print(num, end=" ")
