n = int(input("How many terms? "))
if n == 0:
    print("Fibonacci series till", n, "terms:", "")
elif n == 1:
    print("Fibonacci series till", n, "terms:", "0")
else:
    n1, n2 = 0, 1
    print("Fibonacci series till", n, "terms:", n1, ",", n2, end = ",")
    for i in range (2, n):
        n3 = n1 + n2
        n1 = n2
        n2 = n3

        print(n3, end = ",")


