# Armstrong check using map + lambda
num = 153
order = len(str(num))
result = sum(map(lambda d: int(d) ** order, str(num)))

print("Armstrong" if result == num else "Not Armstrong")


from functools import reduce

num = 9474
order = len(str(num))
result = reduce(lambda x, y: x + int(y) ** order, str(num), 0)

print("Armstrong" if result == num else "Not Armstrong")


# Armstrong numbers from 1 to 10000
armstrong_nums = list(filter(lambda n: sum(int(d)**len(str(n)) for d in str(n)) == n, range(1, 10000)))

print("Armstrong numbers:", armstrong_nums)

# One-liner Armstrong checker
is_armstrong = lambda n: n == sum(int(d)**len(str(n)) for d in str(n))

print(is_armstrong(153))   # True
print(is_armstrong(9474))  # True
print(is_armstrong(123))   # False
