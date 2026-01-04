
# Write a program that prints numbers from 1 to 20, skipping multiples of 5.

# for i in range(1 ,21):
#     if i % 5==0 :
#         continue
#     print(i)

# 🟡 Exercise 2 (Intermediate)

# Ask the user to enter numbers repeatedly until they enter a negative number. Count how many positive numbers were entered.

# count=0

# while True: 
#   a = int(input("Enter the  no:"))

#   if a < 0 :
#     print(a)
#     break
    
#   elif a > 0 :
#     count +=1
#   else:
#     continue
# print("count:",count)    


# Exercise 3 (Challenging)

# Given a list of integers, find the first number divisible by both 3 and 7. Stop the loop once it is found. Ignore negative numbers.

# b=(input("Enter the no with comma and space:"  ))
# a=[int(x) for x in b.split()]
# print(a)
# found = False
# for  i in  a:
#     if i < 0 :
#         continue
#     if i%3==0 and i% 7==0:
#         print(i)
#         found =True
#         break
# if not found:
#     print("No is not found")



# a=[1,23,4,5]
# for x in a:
#     print (x)

# a=input("enter n.:" )
# b=[int(x) for x in a.split()]


# for x in b: 

#     if x%2!=0:
#         continue

#     print(x)



# a=input("enter n.:" )
# b=[int(x) for x in a.split()]

# for x in b:
#     if x < 0:
#         continue
    
#     if x==0 :

#         break
#     print(x)

# For ass


# count=0
# a=input("Enter no.:")
# b=[int(x) for x in a.split(",")]

# for x in b :
#     if  x>0:
#         count +=1
#         print ("count:",count ,"no.:",x)
#     if x ==0:
#         continue
#     if x<0:
#         break    


#first take a lsit of no
#repeat loop over values 
#if no is greater than 100 then break
# if no divide by 3 and 4 then print


# a=[2,4,12]
# # found=False
# for x in a:
#     if x>100:
#         break
#     if x%3==0 and x% 4==0 :
#         # found=True
#         print(x)    

# while ass

# x=10
# count=0
# while x>=1:
    
#   print(x)
#   x-=1


# x=20
# count=0
# while x>=5:
#     if x%2==0:
#       print(x)
#       count+=1

#     x-=1
    
# print( "count:",count)    


# a = int(input("enter no.:"))

# sum=0
# while True:
#   sum = sum + a

#   if a ==0:
#    break
 
 
# Start from number 5

# Print numbers up to 25

# Print only multiples of 5

# i=5
# while i<=25:
#   if i % 5==0:

#     print(i)
#   i+=1
   

# Ask the user to enter numbers repeatedly

# Stop when the user enters -1

# Ignore 0

# Count how many positive numbers were entered

# Print the count at the end

# count=0
# while True:
#     n=int(input("Enter no.:"))
#     if n<0:
#         break
#     if n==0:
#         continue
#     if n>0:
#         count +=1
# print("count",count)



# Start from 1

# Use a while loop till 50

# Print numbers that are divisible by 3 or 7

# Stop the loop immediately if a number divisible by both 3 and 7 appears

# i=1
# found=False
# while i<=50:
#     if i%3==0 and i%7==0:
        
#         print(i)
#         found=True
#         break
#     i+=1


# NESTEDD LOOPS

# for i in range(2):
#     for j in range (3):
#       print("*" ,end=" ")
#     print()    



# for i in range(1,5):
#     for j in range(1,i+1):
#         print(j,end=" ")
#     print()    

# for i in range(3,0,-1):
#     for j in range(3):
#         print(i,end=" ")
#     print()    

# Solid Square
# for i in range(3):
#     for j in range(3):
#         print("*" ,end="")
#     print()    

# # Number Grid
# for i in range(3):
#     for j in range(1,4):
#         print(j,end="")
#     print()

#Same Number Row
# for  i in range(1,4,1):
#     for j in range(3):
#         print(i,end="")
#     print()            

# Triangle Pattern
# for i in range(1,4):
#     for j in range(1,i+1):
#         print("*",end="")
#     print()    


#Inverted Triangle
# for i in range(4,1,-1):
#     for j in range(i-1):
#         print("*",end="")
#     print()    


# Number Triangle
# for i in range(1,4) :
#     for j in range(1,i+1):
#         print(j,end="")
#     print()    


#Multiplication Table
# for i in range(1,4):
#     for j in range(1,4):
#         print(i*j,end=" ")
#     print()     

#Break in Nested Loop

count = 1
found = False

for i in range(2):          # rows
    for j in range(3):      # columns
        print(count, end=" ")
        if count == 5:
            found = True
            break
        count += 1
    print()
    if found:
        break