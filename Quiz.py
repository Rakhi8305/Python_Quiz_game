score = 0

print("Welcome to Python Quiz")

# Question 1
print("\nQ1. Python is?")
print("a) Low level")
print("b) High level")
print("c) Machine language")

ans = input("Enter answer: ")

if ans == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

# Question 2
print("\nQ2. Which symbol is used for comments?")
print("a) //")
print("b) #")
print("c) /*")

ans = input("Enter answer: ")

if ans == "b":
    print("Correct!")
    score += 1
else:
    print("Wrong!")

print("\nFinal Score:", score)