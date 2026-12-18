operations = 0

def factorial(n):
    return 1 if n <= 1 else n * factorial(n-1)

def fibonacci(n):
    return n if n <= 1 else fibonacci(n-1) + fibonacci(n-2)

def list_sum(a):
    return 0 if not a else a[0] + list_sum(a[1:])

def greet(name="Student"):
    global operations
    operations += 1
    print("Hello", name)

n = int(input("Enter number: "))

print("Factorial:", factorial(n))
print("Fibonacci:", [fibonacci(i) for i in range(n)])
print("Default argument:", greet())
greet(name="Tejas")

a = list(map(int, input("Enter numbers: ").split()))

print("Sum:", list_sum(a))
print("Even numbers:", list(filter(lambda x: x % 2 == 0, a)))

clean = list(filter(lambda x: x >= 0, a))
print("Squared:", list(map(lambda x: x*x, clean)))
print("Discounted:", list(map(lambda x: x*0.9, clean)))

print("Operations:", operations)