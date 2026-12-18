import math

while True:
    print("\n1.Prime  2.Armstrong/Palindrome  3.GCD/LCM  4.Pattern  5.Exit")
    ch = input("Enter choice: ")

    if ch == '1':
        n = int(input("Enter number: "))
        print("Prime" if n > 1 and all(n % i for i in range(2, int(math.sqrt(n))+1)) else "Not Prime")

        x, factors = n, []
        for i in range(2, n+1):
            while x % i == 0:
                factors.append(i)
                x //= i
        print("Prime factors:", factors)

    elif ch == '2':
        n = input("Enter number: ")
        print("Palindrome" if n == n[::-1] else "Not Palindrome")
        s = int(n)
        print("Armstrong" if s == sum(int(i)**len(n) for i in n) else "Not Armstrong")

    elif ch == '3':
        a, b = int(input("Enter two numbers: ")), int(input())
        print("GCD:", math.gcd(a, b))
        print("LCM:", abs(a*b)//math.gcd(a, b))

    elif ch == '4':
        for i in range(1, 6):
            for j in range(1, i+1):
                print(j, end=" ")
            print()

    elif ch == '5':
        break

    elif ch == '6':
        pass

    else:
        print("Invalid choice")
        continue