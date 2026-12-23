import random

n = random.randint(1,100)
a = -1
gusses = 0
while (a != n ):
    gusses += 1

    a = int(input("Guess the number : "))

    if (a > n):
        print("Guess the lower number than it")
  
    else:
        print("Guess the higher number than it")
        
print(f"Your guess is correct the number is {n} the gusses are used by you is : {gusses}")