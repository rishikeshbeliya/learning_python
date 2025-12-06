y = 0
print("We can now add range numbers in sequence")
a= int (input("Enter from the start: "))
b= int (input("Enter from the end: "))
for i in range (a,b+1):
    y=i+y

print(f"Addition of numbers from {a} to {b} is {y}")