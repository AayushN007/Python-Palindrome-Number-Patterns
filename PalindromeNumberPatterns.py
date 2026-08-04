def reverse(n):
    rev = 0
    while n != 0:
        rem = n % 10
        rev = rev * 10 + rem
        n //= 10
    return rev

if __name__ == "__main__":
    rows = 7
    num = 1

    for i in range(1, rows + 1):
        for j in range(i):
            while reverse(num) != num or num == 101:
                num += 1

            print(num, end=" ")
            num += 1
        print()