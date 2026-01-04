# Ask the user for their name and age, then print a message saying how old they will be after 5 years.

# a= input ("Enter your name:")
# b= int (input ("Enter your age:"))

# print(a,b)
# print("how old you are after 5 years:",b+5)


#Take two numbers as input from the user, convert them to floats, and display their sum and average.
# a=float(input("Enter a no.:"))
# b=float(input("Enter a no.:"))



# sum = c+d
# avg = sum/2

# print(sum)
# print(avg)



# Ask the user for:

# total marks (out of 100)

# passing status (True or False)

# Convert inputs appropriately and display a formatted result report.

marks = int(input("Enter total marks (out of 100): "))
passed = bool(input("Enter passing status (True/False): "))

print("\n--- Result Report ---")
print("Total Marks:", marks)
print("Passing Status:", passed)

if passed and marks >= 50:
    print("Result: PASS")
else:
    print("Result: FAIL")

            
     
