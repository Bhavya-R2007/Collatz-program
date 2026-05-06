def collatz(n):
    sequence = [n]

    while n != 1:
        if n % 2 == 0:
            n = n // 2
        else:
            n = 3 * n + 1
        sequence.append(n)

    return sequence


# Take input from user
num = int(input("Enter a positive integer: "))

if num <= 0:
    print("Please enter a positive integer.")
else:
    result = collatz(num)
    print("Collatz sequence:")
    print(result)
    print("Steps:", len(result) - 1)