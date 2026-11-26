age = int(input("Enter your age: "))

if age >= 18:
    if age <= 100:
        print("Eligible for Voting")
    else:
        print("Invalid Age")
else:
    print("Not Eligible for Voting")