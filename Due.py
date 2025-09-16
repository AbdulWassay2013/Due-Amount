b = 1000 
print("Your Bill is", b)
n = int(input("Please Pay The Bill "))
if n < b:
    b = b - n 
    print("The Bill Is Left ", b)
else:
    print("The Bill is Paid")