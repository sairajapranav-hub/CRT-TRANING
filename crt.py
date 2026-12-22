#Problem 1: College Student Marks Management System Beginner Scenario: A college wants to develop a simple student marks management system. Every student has to write examinations in five subjects: Python, Java, Database Management Systems, Operating Systems and Computer Networks. The faculty wants to maintain the marks of each student and calculate their academic performance. Instead of creating separate variables for every subject, the program should store all marks in a single list. Requirements: Ask the user to enter the student's name. Ask the user to enter marks in five subjects and store them in a list. Display all subject marks. Calculate and display the total marks. Calculate the average marks. Find the highest and lowest marks. Count how many subjects have marks greater than or equal to 80. Display the marks in ascending order. Display the marks in descending order. Ask the user whether they want to update any subject mark. If yes, accept the subject position and new mark and update the list. Display the final marks after updating. Expected concepts: append(), sum(), len(), max(), min(), sort(), indexing, updating list elements.
m=[]
n=int(input("no. of students:"))
for i in range(n):
  x=int(input("enter marks:"))
  m.append(x)
m.sort()
print("Sorted marks:", m)
print("Minimum:", min(m))
print("Maximum:", max(m))
print("Total Sum:", sum(m))
print("Average:", sum(m)/len(m) if len(m) > 0 else 0)
#Problem 2: Online Shopping Cart Management System Beginner Scenario: An online shopping company wants to develop a shopping cart feature. Whenever customers browse products, they can add products to their shopping cart. They may also remove products if they change their minds. You are assigned to develop the shopping cart functionality using Python lists. Requirements: Initially, create an empty shopping cart. Ask the customer how many products they want to purchase. Accept product names one by one and add them to the cart. Display all products in the cart. Display the total number of products. Allow the customer to add another product. Allow the customer to remove a product by entering its name. Check whether a particular product is available in the cart. Display the products in alphabetical order. Display the first three products using slicing. Display the last two products using negative slicing. Display the final shopping cart. Expected concepts: append(), remove(), insert(), sort(), len(), membership operator, indexing and slicing.
def menu():
  print(" 1.add products \n 2.remove products \n 3.display products \n 4.exit")
  choice=int(input("enter your choice:"))
  return choice
def addpro(products):
  product=input("enter product name:")
  products.append(product)
  print(products)
def removepro(products):
  product=input("enter product name:")
  if product in products:
    products.remove(product)
    print(products)
  else:
    print("product not found")
def displaypro(products):
  print(sorted(products))
products=[]
while True:
  choice=menu()
  if choice==1:
    addpro(products)
  elif choice==2:
    removepro(products)
  elif choice==3:
    displaypro(products)
  elif choice==4:
    break
  else:
    print("invalid choice")
