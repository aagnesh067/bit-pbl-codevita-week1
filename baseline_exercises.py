# Week 1 Baseline: Conditionals & Loop Exercises (TCS CodeVita)


nums = [12, 7, 25, 40, 9]
even = [n for n in nums if n % 2 == 0]
odd = [n for n in nums if n % 2 != 0]
print("Even:", even, "| Odd:", odd)


n = 5
fact = 1
for i in range(1, n + 1):
    fact *= i
print(f"Factorial of {n}:", fact)


print("Sum of squares (1-5):", sum(i * i for i in range(1, 6)))
