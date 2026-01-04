# Write a program that:

# Takes a number as input

# Prints whether it is positive, negative, or 

# a=int (input("Enter the no.:"))

# if a>0:
#     print("Positive")
# elif a<0:
#     print("Negative")    
# else:
#     print("Zero")    



# Write a program that:

# Takes age and citizenship status

# Checks if a person is eligible to vote using logical operators

# age=int(input("Enter age:"))
# citizen=input("Enter citizenship:")

# if age>=18 and citizen=="Indian" :
#     print("Eligible")
# else:
#     print("Not eligible")    



# Exercise 3 (Challenging)

# Write a program that:

# Takes marks in 3 subjects

# If total ≥ 90%, check if all subjects ≥ 75

# Print Distinction, Pass, or Fail using nested conditions


sub1=int(input("Enter marks of sub1:"))
sub2=int(input("Enter marks of sub2:"))
sub3=int(input("Enter marks of  suub3:"))

total=sub1+sub2+sub3

per =total/3
print (f"Percentage:{ per:.2f}%")

if per <50:
   
    print("Fail")
     
elif per >=90:
   if sub1>=75 and sub2>=75 and sub3>=75 :
            print("Distinction")
else:
   print("Pass")                           
