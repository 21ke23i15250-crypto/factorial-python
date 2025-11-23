def factorial(n):
    if n == 0:
          return 1
    else:
         return n* factorial(n-1)
    
num = int(input("Enter your number to check the facotrial"))
print("The facotrial sum is:", factorial(num))