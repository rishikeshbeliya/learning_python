def fact_rec (num):
    if num == 1:
        return 1
    else:
        fact = num * fact_rec(num - 1)
        return fact

num = int(input("Enter a number: "))
print (f"Factorial of {num} is {fact_rec(num)}")