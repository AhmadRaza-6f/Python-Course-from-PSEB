goalToReach   = 100
currentNumber = 0

while currentNumber < goalToReach:
    val = int(input("Enter your amount: "))
    if val < 0:
        print("Please enter a positive number.")
        continue
    currentNumber += val
print(f"Current total: {currentNumber}")