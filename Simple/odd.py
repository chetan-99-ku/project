a = (input("Enter number: "))
a.isdigit();
c = 0

while a > 0:
    b = a % 10
    c = c + b
    a = a // 10   # remove last digit

print(c)
