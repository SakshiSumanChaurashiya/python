# n = int(input("Enter a number: "))
# count = 0
# for i in range(1, n + 1):
#     if n % i == 0:
#         count += 1
# if count == 2:
#     print("Prime")
# else:
#     print("Not Prime")


# n = int(input("Enter a number: "))
# if n > 0:
#     print("positive")
# elif n < 0:
#     print("negative")
# else:
#     print("zero")



# n = int(input("Enter a number: "))
# sum = 0
# if i % 2 == 0:
#     sum = sum + (i - 10)
# else:    
#     sum = sum + (i + 20)
#     i = i + 1
# print(sum)

# arr = [10, -5, 0, 8, -2]
# z=0
# p=0
# n=0
# for i in arr:
#     if (i == 0):
#         z = z + 1
#     elif (i > 0):
#         p = p + 1
#     else:
#         n = n + 1
        
# print(p, n, z)  




# arr = [-4, 0, 1, -2]
# for i in range(len(arr)):
#     while arr[i] > 0:
#         arr[i] -= 1
#     while arr[i] < 0:
#         arr[i] += 1

# print(arr)


# n = int(input("Enter a number:"))
# if n % 3 == 0:
#     print("Divisible by 3")
# else:
#     print("Not Divisible by 3")


# n = int(input("Enter a number:"))
# if n % 3 == 0 and n % 7 == 0:
#     print("both")
# elif n % 3 == 0:
#     print("three")
# elif n % 7 == 0:
#     print("seven")
# else:
#     print("not divisible")      


# arr = [3, 6, 7, 9, 14, 21, 28, 35]

# found = False

# for num in arr:
#     if(num % 3 == 0 or num % 7 == 0) and not (num % 3 == 0 and num % 7 == 0):
#         print(num)
#         found = True
# if not found:
#     print("No valid numbers found.")        


# arr = [4, 0, 4]
# print(sum(arr))


# num = int(input("Enter a number: "))
# sum = 0
# while num > 0:
#     digit = num % 10
#     sum = sum + digit 
#     num = num // 10
# print("sum of digits =", sum)    



# word = "HELLO"

# result = ""

# for ch in word:
#     if ch in "AEIOUaeiou":
#         result += "*"
#     else:
#         result += ch

# print(result)


# ////


# num = int(input("Enter a number: "))

# last_digit = num % 10

# if last_digit == 9:
#     print("The number ends with 9.")
# else:
#     print("The number does not end with 9.")


# num = int(input("Enter a number: "))

# num = abs(num)

# if num % 10 == 9:
#     print("Valid 9-ender")
# else:
#     print("Invalid")


# while True:
#     num = int(input("Enter a number: "))

#     if num % 10 == 9:
#         print("You found the magic number!")
#         break
#     else:
#         print("Try again!")


# num = 0

# while num % 10 != 9:
#     num = int(input("Enter a number: "))

#     if num % 10 == 9:
#         print("You found the magic number!")
#     else:
#         print("Try again!")    



# count = 0

# for i in range(5):

#     num = int(input("Enter a number: "))

#     if num % 10 == 9:
#         count = count + 1

# if count > 0:
#     print("You entered", count, "numbers ending in 9.")
# else:
#     print("No numbers ended in 9.")



# numbers = []
# ending9 = []

# for i in range(10):
#     num = int(input("Enter a number: "))
#     numbers.append(num)

# for num in numbers:
#     if num % 10 == 9:
#         ending9.append(num)

# print("Original Array:", numbers)

# if len(ending9) > 0:
#     print("Filtered Array:", ending9)
# else:
#     print("No numbers ending in 9 were found in the dataset.")    




# f = open("demo.txt", "r")
# data = f.read(5)
# print(data)
# print(type(data))
# f.close()




# mrp = int(input("Enter MRP: "))
# discount = int(input("Enter Discount Percentage: "))

# if discount >= 0 and discount <= 100:
#     selling_price = mrp - (mrp * discount / 100)
#     print("Selling Price =", selling_price)
# else:
#     print("Invalid Discount")



# mrp = float(input("Enter MRP: "))
# discount = float(input("Enter Discount Percentage: "))

# selling_price = mrp - (mrp * discount / 100)

# print("Selling Price =", selling_price)


# for i in range(1, 6):
#     print("Product", i)

#     mrp = float(input("Enter MRP: "))
#     discount = float(input("Enter Discount Percentage: "))

#     selling_price = mrp - (mrp * discount / 100)

#     print("Selling Price =", selling_price)
#     print()



# for i in range(1, 2):
#     for j in range(1, 3):
#         mrp = int(input("Enter MRP: "))
#         discount = int(input("Enter Discount Percentage: "))

#         if discount >= 0 and discount <= 100:
#             selling_price = mrp - (mrp * discount / 100)
#             print("Selling Price =", selling_price)
#         else:
#             print("Invalid Discount")


# //oops practice
# class Student:
#     name = "Aaditya"
# s1 = Student()
# print(s1.name)    


# class Car:
#     color = "blue"
#     brand = "mercedes"
# car1 = Car()
# print(car1.color)
# print(car1.brand)    


# class Student:
#     def __init__(self, name):
#         self.name = name

# s1 = Student("Sakshi")
# print(s1.name)

# s2 = Student("Aaditya")
# print(s2.name)

# class Student:
#     def __init__(self, name, marks):  
#         self.name = name
#         self.marks = marks

#     @staticmethod
#     def hello():
#         print("hello")


#     def get_avg(self):
#         total = 0
#         for val in self.marks:
#             total += val
#         print("Hi", self.name, "your average score is:", total / len(self.marks))

# s1 = Student("Tony Stark", [99, 98, 97])
# s1.get_avg()


# class Calculator:

#     @staticmethod
#     def add(a, b):
#         return a + b

# print(Calculator.add(10, 20))


# class Account:
#     def __init__(self, bal, acc):
#         self.balance = bal
#         self.account_no = acc


# acc1 = Account(10000, 12345)
# print(acc1.balance)
# print(acc1.account_no)


# n = int(input("Enter a number: "))

# if n % 5 == 0:
#     print("Hello")
# else:
#     print("Bye")    


# n = int(input("Enter a number: "))
# if n >= 100 and n <= 999:
#     print("It is a three digit number")
# else:
#     print("It is not a three digit number")        


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if (a >= b and a <= c) or (a >= c and a <= b):
#     print("Second maximum =", a)
# elif (b >= a and b <= c) or (b >= c and b <= a):
#     print("Second maximum =", b)
# else:
#     print("Second maximum =", c)        



# class Account:
#     def __init__(self, acc_no, acc_pass):
#         self.acc_no = acc_no
#         self.acc_pass = acc_pass
# acc1 = Account("12345", "abcde")        
# print(acc1.acc_no)
# print(acc1.acc_pass)


# class Animal:
#     def eat(self):
#         print("Animal is eating")
# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")
# dog = Dog()
# dog.eat()    
# dog.bark() 



# mrp = [100, 200, 150, 80, 300]
# discount = [10, 15, 20, 5, 25]

# for i in range(5):
#     selling_price = mrp[i] - (mrp[i] * discount[i] / 100)
#     print("Product", i + 1, "Selling Price=", selling_price)


# mrp = [
#     [100, 200, 300, 400],
#     [150, 250, 350, 450],
#     [120, 220, 320, 420]
# ]

# discount = [
#     [10, 20, 30, 40],
#     [10, 15, 20, 25],
#     [5, 10, 15, 20]
# ]

# selling_price = []

# for i in range(3):
#     row = []

#     for j in range(4):
#         price = mrp[i][j] - (mrp[i][j] * discount[i][j] / 100)
#         row.append(price)

#     selling_price.append(row)

# for row in selling_price:
    # print(row)        





# mrp = [100, 200, 150, 80, 300, 500]
# discount = [10, 15, 20, 5, 25, 110]

# for i in range(6):
#     if discount[i] >= 0 and discount[i] <= 100:
#         selling_price = mrp[i] - (mrp[i] * discount[i] / 100)
#         print("Product", i+ 1, "Selling Price=", selling_price)
#     else:
#         print("Product", i + 1, "Invalid Discount")



# mrp = [
#     [100, 200, 300, 400],
#     [150, 250, 350, 450],
#     [120, 220, 320, 420]
# ]

# discount = [
#     [10, 20, 30, 40],
#     [10, 15, 20, 25],
#     [12, 22, 32, 42]
# ]

# selling_price = []

# for i in range(3):
#     row = []

#     for j in range(4):
#         price = mrp[i][j] - (mrp[i][j] * discount[i][j] / 100)
#         row.append(price)

#     selling_price.append(row)

# for row in selling_price:
#     print(row)




# CP = int(input("Enter a number: "))
# SP = int(input("Enter a number: "))
# if SP >= CP:
#     Profite = SP - CP
#     Percentage = (Profite/CP) * 100
#     print("Profit percentage =", Percentage, "%")
# else:
#     print("Invalid")    




# def calculate_profit(cp, sp):
#     if sp > cp:
#         profit = sp - cp
#         percentage = (profit / cp) * 100
#         print("Profit Percentage =", percentage, "%")
#     else:
#         print("Invalid")
# #Product 1
# CP = int(input("Enter CP for Product 1: "))
# SP = int(input("Enter SP for Product 1: "))
# calculate_profit(CP, SP)
# # Product 2
# CP = int(input("Enter CP for Product 2: "))
# SP = int(input("Enter SP for Product 2: "))
# calculate_profit(CP, SP)
# # Product 3
# CP = int(input("Enter CP for Product 3: "))
# SP = int(input("Enter SP for Product 3: "))
# calculate_profit(CP, SP)
# # Product 4
# CP = int(input("Enter CP for Product 4: "))
# SP = int(input("Enter SP for Product 4: "))
# calculate_profit(CP, SP)
# # Product 5
# CP = int(input("Enter CP for Product 5: "))
# SP = int(input("Enter SP for Product 5: "))
# calculate_profit(CP, SP)



# for i in range(1, 4):
#     CP = int(input("Enter CP for product " + str(i) + ": "))
#     SP = int(input("Enter SP for product " + str(i) + ": "))
#     if SP > CP:
#         profit = SP - CP 
#         percentage = (profit / CP) * 100
#         print("Product", i, "Profit Percentage =", percentage, "%")
#     else:
#         print("Product", i, "Invalid")



# category = 3
# product = 3

# for i in range(category):
#     for j in range(product):

#         CP = int(input("Enter CP: "))
#         SP = int(input("Enter SP: "))

#         if SP > CP:
#             Profit = SP - CP
#             Percentage = (Profit / CP) * 100
#             print("Profit percentage =", Percentage, "%")
#         else:
#             print("Invalid")



# num = int(input("Enter a number: "))

# if num % 2 == 0:
#     print("Even")
# else:
#     print("Odd")


# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))

# if a > b:
#     print("Largest number is:", a)
# else:
#     print("Largest number is:", b)



# a = int(input("Enter first number: "))
# b = int(input("Enter second number: "))
# c = int(input("Enter third number: "))

# if a > b and a > c:
#     print("Largest number is:", a)

# elif b > c:
#     print("Largest number is:", b)

# else:
#     print("Largest number is:", c)




# num = int(input("Enter a number: "))

# sum = 0

# while num > 0:
#     digit = num % 10
#     sum = sum + digit
#     num = num // 10

# print("Sum of digits:", sum)



# num = int(input("Enter a number: "))

# factorial = 1

# for i in range(1, num + 1):
#     factorial = factorial * i

# print("Factorial is:", factorial)



# num = int(input("Enter a number: "))

# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# print("Reverse number is:", reverse)


# num = int(input("Enter a number: "))

# original = num
# reverse = 0

# while num > 0:
#     digit = num % 10
#     reverse = reverse * 10 + digit
#     num = num // 10

# if original == reverse:
#     print("Palindrome")
# else:
#     print("Not Palindrome")



# n = int(input("Enter a number: "))
# sq = n ** 2
# print(sq)

# import math
# n = int(input("Enter a number: "))
# result = int(math.sqrt(n))
# print(result)



# numbers = [1, 2, 3, 4, 5, 6]
# total = 0
# for num in numbers:
#     if num % 2 == 0:
#         total = total + num ** 2
# print(total)


# attempts = ["Success", "Fail", "Fail", "Success", "Fail", "Fail", "Fail"]

# fail = 0

# for i in range(len(attempts)):
#     if attempts[i] == "Fail":
#         fail += 1
#     else:
#         fail = 0

#     if fail == 3:
#         print("Account locked at index", i)
#         break


# times = [180, 190, 250, 150, 170, 190, 300, 100, 120]

# streak = 0
# longest = 0

# for time in times:
#     if time < 200:
#         streak += 1

#         if streak > longest:
#             longest = streak
#     else:
#         streak = 0

# print("Longest healthy streak =", longest)


# attendance = [[1,1,0,1,1], [0,0,1,1,1], [1,1,1,1,1]]
# names = ["A", "B", "C"]

# max_absent = 0
# name = ""

# for i in range(3):
#     absent = attendance[i].count(0)

#     if absent > max_absent:
#         max_absent = absent
#         name = names[i]

# print("Employee", name, "has the most absences:", max_absent)



# numbers = [12, 5, 23, 8, 19]
# largest = numbers[0]
# for num in numbers:
#     if num > largest:
#         largest = num
# print(largest)



# numbers = [5, 12, 8, 20, 15, 3]
# total = 0
# for num in numbers:
#     if num > 10:
#         total += num
# print(total)



# numbers = [10, 5, 20, 8, 20, 15]

# largest = None
# second_largest = None

# for num in numbers:
#     if num == largest:
#         continue

#     if largest is None or num > largest:
#         second_largest = largest
#         largest = num

#     elif second_largest is None or num > second_largest:
#         second_largest = num

# print(second_largest)


# age = int(input("Enter age here: "))
# gender = input("Enter gender male or female here: ")
# workingDays = int(input("Enter workingDays here: "))

# if (age > 18 and age < 40):
#     if gender.lower() == "female":
#         wages = workingDays * 750
#     elif gender.lower() == "male":
#         wages = workingDays * 700
#     else:
#         print("Invalid gender")
#         wages = 0
#     print("wages=", wages)
# else:
#     print("Enter appropriate age")


# for i in range(5):
#     age = int(input("Enter age here: "))
#     gender = input("Enter gender male or female here: ")
#     workingDays = int(input("Enter workingDays here: "))

#     if age >= 18 and age <= 40:
#         if gender == "male":
#             wage = workingDays * 700
#         elif gender == "female":
#             wage = workingDays * 750
#         else:
#             print("Invalid gender")
#             continue

#         print("Total wages:", wage)
#     else:
#         print("Enter appropriate age")




# for department in range(1, 4):
#     print("Department", department)

#     for worker in range(1, 2):
#         age = int(input("Enter age: "))
#         gender = input("Enter gender male or female: ")
#         workingDays = int(input("Enter working days: "))

#         if age >= 18 and age <= 40:
#             if gender == "male":
#                 wage = workingDays * 700
#             elif gender == "female":
#                 wage = workingDays * 750
#             else:
#                 print("Invalid gender")
#                 continue

#             print("Worker", worker, "wages =", wage)
#         else:
#             print("Enter appropriate age")



# workers = [
#     [
#         [[20, "M", 10], [25, "F", 10], [30, "M", 10]],
#         [[35, "F", 10], [22, "M", 5], [40, "F", 6]]
#     ],
#     [
#         [[28, "F", 7], [32, "M", 9], [17, "M", 10]],
#         [[19, "F", 6], [31, "M", 10], [26, "M", 7]]
#     ]
# ]

# for branch in workers:
#     for department in branch:
#         for worker in department:

#             age = worker[0]
#             gender = worker[1]
#             days = worker[2]

#             if gender == "M":
#                 wage = 500 * days
#             else:
#                 wage = 600 * days

#             print(age, gender, days, wage)



# age = [20, 25, 30, 40, 17]
# gender = ["M", "F", "M", "F", "M"]
# days = [10, 10, 10, 10, 10]

# for i in range(5):
#     if gender[i] == "M":
#         wage = 500 * days[i]
#     else:
#         wage = 600 * days[i]

#     print("Age:", age[i], "Gender:", gender[i], "Days:", days[i
# ], "Wage:", wage)


# arr = [
#     [[20, "M", 10], [25, "F", 10], [30, "M", 10]],
#     [[35, "F", 10], [22, "M", 5], [40, "F", 6]],
#     [[28, "F", 7], [32, "M", 9], [17, "M", 10]]
# ]

# for department in arr:
#     for worker in department:

#         age = worker[0]
#         gender = worker[1]
#         days = worker[2]

#         if gender == "M":
#             wage = 500 * days
#         else:
#             wage = 600 * days

#         print("Age:", age, "Gender:", gender, "Days:", days, "Wage:", wage)


# Hardness = int(input("Enter number of hardness: "))
# Carbon = float(input("Enter number of carbon: "))
# Tensil = int(input("Enter number of tensil: "))

# if Hardness > 50 and Carbon > 0.7 and Tensil > 5600:
#     print("Grade 10")
# elif Hardness > 50 and Carbon > 0.7:
#     print("Grade 9")
# elif Carbon > 0.7 and Tensil > 5600:
#     print("Grade 8")      
# elif Hardness > 50 and Tensil > 5600:
#     print("Grade 7")
# else:
#     print("Grade 0")        



# for i in range(5):

#     Hardness = int(input("Enter number of hardness: "))
#     Carbon = float(input("Enter number of carbon: "))
#     Tensil = int(input("Enter number of tensil: "))

#     if Hardness > 50 and Carbon > 0.7 and Tensil > 5600:
#         print("Grade 10")
#     elif Hardness > 50 and Carbon > 0.7:
#         print("Grade 9")
#     elif Carbon > 0.7 and Tensil > 5600:
#         print("Grade 8")      
#     elif Hardness > 50 and Tensil > 5600:
#         print("Grade 7")
#     else:
#         print("Grade 0")        


# for production in range(3):
#     print("Production Line", production + 1)
#     for steel_sample in range(3):
#         print("Sample", steel_sample + 1)
#         Hardness = int(input("Enter number of hardness: "))
#         Carbon = float(input("Enter number of carbon: "))
#         Tensil = int(input("Enter number of tensil: "))

#         if Hardness > 50 and Carbon > 0.7 and Tensil > 5600:
#             print("Grade 10")
#         elif Hardness > 50 and Carbon > 0.7:
#             print("Grade 9")
#         elif Carbon > 0.7 and Tensil > 5600:
#             print("Grade 8")      
#         elif Hardness > 50 and Tensil > 5600:
#             print("Grade 7")
#         else:
#             print("Grade 0")        


# n = int(input("Enter a number: "))

# for i in range(n):
#     for j in range(n):

#         print("*", end=" ")
#     print()    


# n = int(input("Enter a number: "))
# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end=" ")
#     print()        




# n = int(input("Enter a number: "))
# for i in range(1, n + 1):
#     for j in range(1, i + 1):
#         print(j, end=" ")
#     print()        




# users = [
#     {"id": 1, "name": "Rinki", "balance": 4500},
#     {"id": 2, "name": "Amit", "balance": 12000},
#     {"id": 3, "name": "Neha", "balance": 800}
# ]

# highest_user = users[0]

# for user in users:
#     if user["balance"] > highest_user["balance"]:
#         highest_user = user

# print(highest_user["name"], "-", "₹" + str(highest_user["balance"]))



# ids = [1, 2, 3, 5, 6, 8]
# missing = []
# for i in range(1, max(ids) + 1):
#     if i not in ids:
#         missing.append(i)
# print(missing)



# usernames = ["riya", "rinkinisha", "amit", "john"]

# longest = usernames[0]

# for username in usernames:
#     if len(username) > len(longest):
#         longest = username

# print(longest)



# def ticket_price(age, is_weekend, has_student_card):
#     if age < 5:
#         price = 0
#     elif age <= 11:
#         price = 150
#     elif age >= 60:
#         price = 100
#     else:
#         price = 250
#     if is_weekend:
#         price = price + 50
#     if has_student_card and age >= 12 and age <= 59:
#         price = price - 50
#     return price
# print(ticket_price(25, True, True))




# def is_palindrome(plate):
#     reverse = ""
#     for i in range(len(plate) - 1, -1, -1):
#         reverse = reverse + plate[i]
#     if plate == reverse:
#         return True
#     else:
#         return False
# print(is_palindrome("RACECAR"))
# print(is_palindrome("DL8CAF9"))



# from array import *
# val = "Rinki"
# for i in range(len(val) -1, -1, -1):
#     print(val[i], end=" ")


# def is_palindrome(plate):
#     reversed_plate = ""
#     for i in range(len(plate) - 1, -1, -1):
#         reversed_plate += plate[i]
#     return plate == reversed_plate
# print(is_palindrome("RACECAR"))
# print(is_palindrome("DL8CAF9"))



# files = [
#     "resume.pdf",
#     "photo.jpg",
#     "notes.pdf",
#     "logo.png",
#     "image.jpg"
# ]
# count = {}
# for file in files:
#     extension = file.split(".")[-1]
#     if extension in count:
#         count[extension] += 1
#     else:
#         count[extension] = 1
# print(count)


# word = "javascript"
# print(word.capitalize())


# username = input()
# reverse = " "
# for i in username:
#     reverse = i + reverse
# print(reverse)    


# word = "python"
# print(word.lower())


# word = "python"
# print(word.upper())


# username = input()
# print(username.upper())


# username = input()
# print(username.lower())



# data = {"apple": 30, "banana": 50, "mango": 45}
# max_value = 0
# key_value = ""
# for key in data:
#     if data[key] > max_value:
#         max_value = data[key]
#         key_value = key

# print(key_value)


# letters = "Hello World From India"
# count = 0
# for letter in letters:
#     if 'A' <= letter <= 'Z':
#         count += 1
# print(count)    



# words = "Akriti is eating an apple today"
# count = 0
# for word in words.split():
#     if word[0] in "aeiouAEIOU":
#         count += 1
# print(count)        


# arr = [-5, -2, 0, 3, 5, 7, 10]
# K = 5
# arr = [2, 7, 4, 5, 3, 8]
# K = 10
# pairs = []
# for i in range(len(arr)):
#     for j in range(i + 1, len(arr)):
#         if arr[i] + arr[j] == K:
#             a = min(arr[i], arr[j])
#             b = max(arr[i], arr[j])

#             if [a, b] not in pairs:
#                 pairs.append([a, b])
# pairs.sort()
# for pair in pairs:
#     print(pair[0], pair[1])


# requests = [
#     {"id": 1, "status": "Success"},
#     {"id": 2, "status": "Failed"},
#     {"id": 3, "status": "Success"},
#     {"id": 4, "status": "Failed"},
# ]
# failed_requests = []
# for request in requests:
#     if request["status"] == "Failed":
#         failed_requests.append(request)
# print(failed_requests)            


# currentTime = 1000
# tokens = [
#     {"id": 1, "expires": 900},
#     {"id": 2, "expires": 1200},
#     {"id": 3, "expires": 800}
# ]
# expired_tokens = []
# for timestamp in tokens:
#     if timestamp["expires"] < currentTime:
#         expired_tokens.append(timestamp)
# print(expired_tokens)


# arr = ["Rinki", "Amit", "Rinki", "Neha", "Rinki"]
# count = {}
# for user in arr:
#     if user in count:
#         count[user] += 1
#     else:
#         count[user] = 1
# print(count)


# n = int(input("Enter a number: "))
# for i in range(1, n + 1):
#     print(" " * (n - i) + "*" * i)


# n = int(input("Enter a number: "))
# for i in range(n, 0,-1):
#     print("*" * i)


# run = [1,4,0,2,6,1,0,4]
# Total_Score = sum(run)
# Boundaries = 0
# Dot_Balls = 0
# for run in run:
#     if run == 4 or run == 6:
#         Boundaries += 1
#     if run==0:
#         Dot_Balls +=1

# print(Total_Score) 
# print(Boundaries)
# print(Dot_Balls)


# num=1234
# sum_digit=0
# while num>0:
#     digit=num%10
#     sum_digit=sum_digit+digit
#     num=num//10
# print(sum_digit)



# for department in range(1, 4):
#     print("Department", department)

#     for worker in range(1, 2):
#         age = int(input("Enter age: "))
#         gender = input("Enter gender male or female: ")
#         workingDays = int(input("Enter working days: "))

#         if age >= 18 and age <= 40:
#             if gender == "male":
#                 wage = workingDays * 700
#             elif gender == "female":
#                 wage = workingDays * 750
#             else:
#                 print("Invalid gender")
#                 continue

#             print("Worker", worker, "wages =", wage)
#         else:
#             print("Enter appropriate age")


# def count_numbers(numbers):
#     positive = 0
#     negative = 0
#     zeros = 0

#     for num in numbers:
#         if num > 0:
#             positive += 1
#         elif num < 0:
#             negative += 1
#         else:
#             zeros += 1

#     return positive, negative, zeros

# input_list = [1, -2, 0, 3, -4, 0, 5]
# result = count_numbers(input_list)
# print(result)  


# original_dict = {"a": 1, "b": 2, "c": 3}
# inverted_dict = {}
# for key, value in original_dict.items():
#     inverted_dict[value] = key

# print(inverted_dict)    



# speeds = [45, 52, 48, 61, 55, 72, 49]
# highest = max(speeds)
# lowest = min(speeds)
# above_60 = 0
# for speed in speeds:
#     if speed > 60:
#         above_60 += 1

# avg_speed =  sum(speeds)/len(speeds)
# print( highest, lowest, above_60, )
# print("Avg:",avg_speed)




# message = "meet me at the old bridge at midnight"
# words = message.split()
# count_e = 0
# for word in words:
#     if 'e' in word:
#         count_e += 1

# longest = words[0]
# for word in words:
#     if len(word) > len(longest) : 
#         longest = word

# count_long = 0
# for word in words:
#     if len(word) > 4:
#         count_long += 1
# words_with_two_e = []
# for word in words:
#     if word.count('e') >= 2:
#         words_with_two_e.append(word)

# print(f"Words containing e: {count_e}")
# print(f"Longest word: {longest}")
# print(f"Words longer then 4: {count_long}")
# print(f"Words with 2+ e: {' '.join(words_with_two_e)}")



# seats = ["A12", "B07", "C15", "A03", "D09", "B14"]
# row_a_count = 0
# total = 0
# for seat in seats:
#     row = seat[0]
#     number = int(seat[1:])
#     print(row, "->", number)

#     if row == "A":
#         row_a_count += 1
#     total += number


# print("Row A Seats: ",row_a_count)
# print("Total Seat Number: ", total)



# passwords = ["cat123", "HELLO", "robot42", "sun", "Python99"]
# strong_count = 0
# for password in passwords:
#     has_digit = any(char.isdigit() for char in password)
#     if len(password) >= 6 and has_digit:
#         print(f"{password} -> Strong")
#         strong_count += 1
#     else:
#         print(f"{password} -> Weak")


# print(f"\nStrong Password: {strong_count}") 


# n = int(input())
# for i in range(n):
#     for j in range(n):
#         if i == 0 or i == n - 1 or j == 0 or j == n - 1:
#             print("*", end=" ")
#         else:
#             print(" ", end=" ")
#     print()                


   
# arr = [10, 5, 2, 7, 1, 9]
# k = 15
# max_length = 0
# for i in range(len(arr)):
#     total = 0
#     for j in range(i, len(arr)):
#         total += arr[j]

#         if total == k:
#             length = j - i + 1
#             max_length = max(max_length, length)

# print(max_length)            


# n = int(input())
# arr = list(map(int, input().split()))
# zeros = arr.count(0)
# ones = arr.count(1)
# result = [0] * zeros + [1] * ones
# print(result)


# n = int(input())
# a = 1
# b = 1
# for i in range(n):
#     a, b = b, a + b 
# print(a)


# def permutations(s):
#     def solve(current, remaining):
#         if len(remaining) == 0:
#             print(current)
#             return  
            
#         for i in range(len(remaining)):
#             char = remaining[i]
#             new_current = current + char
#             new_remaining = remaining[:i] + remaining[i+1:]
            
#             solve(new_current, new_remaining)
            
#     solve("", s)

# permutations("abc")                


# amount = int(input("Enter the purchase amount: "))

# if amount < 1000:
#     discount = 0          
# elif amount < 5000:
#     discount = 5      
# elif amount < 10000:
#     discount = 10       
# else:
#     discount = 15       

# discount_money = amount * discount/100
# final_amount = amount - discount_money

# print("Final Amount to pay: ₹", int(final_amount))



# n = int(input("Enter N: "))
# for i in range(1, n + 1):
#     if i % 2 == 0:
#         for j in range(1, 6):
#             print(j, end=" ")
#     else:
#         for j in range(5, 0, -1):
#             print(j, end=" ")

#     print()



# boys = ["Amit", "Rahul", "Kiran", "Arjun"]
# girls = ["Priya", "Neha", "Sneha", "Pooja"]

# alternating_list = [name for pair in zip(boys, girls) for name in pair]
# print(alternating_list)
# print("Total Names:", len(alternating_list))


# s = input()
# k = int(input())

# left = 0
# max_length = 0
# chars = {}

# for right in range(len(s)):
#     chars[s[right]] = chars.get(s[right], 0) + 1

#     while len(chars) > k:
#         chars[s[left]] -= 1

#         if chars[s[left]] == 0:
#             del chars[s[left]]

#         left += 1

#     max_length = max(max_length, right - left + 1)

# print(max_length)



# n = 5
# for i in range(1, n + 1):
#     if i == 1 or i == n:
#         for j in range(1, i + 1):
#             print(j, end=" ")  
#         print()                
        
#     else:
#         print(1, end="")
#         spaces = 1 + (i - 2) * 2
#         print(" " * spaces, end="")
#         print(i)




# def romanToInt(s):
#     roman_values = {
#         'I': 1,
#         'V': 5,
#         'X': 10,
#         'L': 50,
#         'C': 100,
#         'D': 500,
#         'M': 1000
#     }
    
#     total = 0
#     length = len(s)
    
#     for i in range(length):
#         current_value = roman_values[s[i]]
        
#         if i + 1 < length:
#             next_value = roman_values[s[i+1]]
            
#             if current_value < next_value:
#                 total -= current_value  
#             else:
#                 total += current_value  
#         else:
#             total += current_value
            
#     return total

# print(romanToInt("III"))     
# print(romanToInt("LVIII"))   
# print(romanToInt("MCMXCIV")) 



# roman = {'I': 1, 'V': 5, 'X': 10, 'L': 50, 'C': 100, 'D': 500, 'M': 1000}
# text = input("Enter Roman Numeral: ").upper()
# total = 0
# for i in range(len(text)):
#     if i + 1 < len(text) and roman[text[i]] < roman[text[i + 1]]:
#         total -= roman[text[i]]
#     else:
#         total += roman[text[i]]

# print("Number:", total)            



# sentence = "Hello World From Indis"
# count = 0

# for char in sentence:
#     if char.isupper():
#         count += 1

# print(count)



# sakshi = "aabbcddee"
# for i in range(len(sakshi)):
#     count = 0
#     for j in range(len(sakshi)):
#         if sakshi[i] == sakshi[j]:
#             count += 1
#     if count == 1:
#         print(sakshi[i])
#         break    



# word = "Hello"
# reversed_word = ""    
# for char in word:
#     reversed_word = char + reversed_word
# print(reversed_word)


# num = 1234
# digit_sum = 0
# while num > 0:
#     digit_sum += num % 10
#     num = num // 10
# print(digit_sum)    



# def check_palindrome(word):
#     word = word.lower()
#     return word == word[::-1]
# print(check_palindrome("Madam"))
# print(check_palindrome("Nitin"))
# print(check_palindrome("Apple"))


# text = "Madam"
# clean_text = text.lower()
# if clean_text == clean_text[::-1]:
#     print(True)
# else:
#     print(False)    



# def get_second_largest(arr):
#     largest = second_largest = float('-inf')
    
#     for num in arr:
#         if num > largest:
#             second_largest = largest
#             largest = num
#         elif num > second_largest and num != largest:
#             second_largest = num
            
#     return second_largest if second_largest != float('-inf') else None

# print(get_second_largest([10, 5, 20, 8, 20])) 





# def isValid(s):
#     stack = []
#     pairs = {')': '(', '}': '{', ']': '['}

#     for char in s:
#         if char in "({[":
#             stack.append(char)

#         elif char in pairs:
#             top = stack.pop() if stack else '#'

#             if pairs[char] != top:
#                 return False

#     return len(stack) == 0


# print(isValid("({[]})"))
# print(isValid("([)]"))
# print(isValid("()"))



# temperatures = [28, 31, 29, 29, 33, 30, 35]
# for i in range(1, len(temperatures)):
#     diff = temperatures[i] - temperatures[i - 1]
#     day = i + 1
#     if diff > 0:
#         print(f"Day {day}: Increased by {diff}")
#     elif diff < 0:
#         print(f"Day {day}: Decreased by {abs(diff)}")
#     else:
#         print(f"Day {day}: No Change")



# def print_hourglass(n):
#     for i in range(n):
#         print(" " * i + "*" * (2 * (n - i) - 1))
#     for i in range(n - 2, -1, -1):
#         print(" " * i + "*" * (2 * (n - i) - 1))
# print_hourglass(9)
# print_hourglass(4)



# def print_number_pyramid(n):
#     for i in range(1, n + 1):
#         row_numbers = " ".join(str(num) for num in range(1, i + 1))
#         print(" " * (n - i) + row_numbers) 

# print_number_pyramid(7)
# print_number_pyramid(5)



# temperatures = [28, 31, 29, 29, 33, 30, 35]

# total_temp = temperatures[0] 

# for i in range(1, len(temperatures)):
#     diff = temperatures[i] - temperatures[i - 1]
#     day = i + 1
    
#     total_temp += temperatures[i]
    
#     if diff > 0:
#         print(f"Day {day}: Increased by {diff}")
#     elif diff < 0:
#         print(f"Day {day}: Decreased by {abs(diff)}")
#     else:
#         print(f"Day {day}: No Change")

# print(f"\nTotal Temperature Sum: {total_temp}")
# print(f"Average Temperature: {total_temp / len(temperatures):.2f}")



# def longestSubstring(s):
#     result = 0
#     for i in range(len(s)):
#         temp = ""
#         for j in range(i, len(s)):
#             if s[j] in temp:
#                 break 
#             temp = temp + s[j]
#             result = max(result, len(temp))

#     return result       

# print(longestSubstring("abcabcbb"))



# n = 5
# for i in range(4):
#     if i % 2 == 0:
#         for j in range(1, n + 1):
#             print(j, end=" ")
#         else:
#             for j in range(n, 0, -1):
#                 print(j, end=" ")
#         print()        




# s = "aabbcde"

# for i in range(len(s)):
#     count = 0
#     for j in range(len(s)):
#         if s[i] == s[j]:
#             count += 1
#     if count == 1:
#         print(s[i])
#         break



# s = "Programming"
# vowel = 0
# consonants = 0
# for ch in s:
#     if ch.lower() in "aeiou":
#         vowel += 1
#     elif ch.isalpha():
#         consonants += 1
# print("Vowel:", vowel)
# print("Consonants:", consonants)        

    


# s = "aaaabbccc"
# count = {}
# for ch in s:
#     count[ch] = count.get(ch, 0) + 1
# values = sorted(count.values(), reverse=True)

# second_max = values[1]
# for ch in count:
#     if count[ch] == second_max:
#         print(ch)        



# s = "aaaabbccc"
# count = {}
# for ch in s:
#     if ch in count:
#         count[ch] = count[ch] + 1
#     else:
#         count[ch] = 1
# first = 0
# second = 0
# for ch in count:
#     if count[ch] > first:
#         second = first
#         first = count[ch]
#     elif count[ch] > second:
#         second = count[ch]
# for ch in count:
#     if count[ch] == second:
#         print(ch)




# letters = "abcdefghijklmnopqrstuvwxyz"
# missing_set = set("abcdefghijklmnopqrstuvwxyz") - set(letters.lower())
# missing = next(iter(missing_set), "No missind letters")
# print(missing)



# text = "Hello World JavaScript"
# revesed_text = text[::-1]
# print(revesed_text)



# text = "Hello World JavaScript"
# words = text.split(" ")
# reversed_words = [word[::-1] for word in words]
# output = " ".join(reversed_words)
# print(output)



# original_text = "dcba"
# sorted_characters = sorted(original_text)
# sorted_text = "".join(sorted_characters)
# print(sorted_text)



# s = "I love coding"
# trimmed = s.strip()
# result = trimmed.replace(" ", "")
# print(result)


# s = "I love coding"
# result = ""
# for ch in s:
#     if ch != " ":
#         result += ch
# print(result)        





# arr = [10, 20, 30, 40, 50]

# target = 30
# found = False

# for i in range(len(arr)):
#     if arr[i] == target:
#         print("Element found at index:", i)
#         found = True
#         break

# if not found:
#     print("Element not found")






# arr = [10, 20, 30, 40, 50, 60]

# target = 40

# low = 0
# high = len(arr) - 1

# while low <= high:

#     mid = (low + high) // 2

#     if arr[mid] == target:
#         print("Found at index:", mid)
#         break

#     elif arr[mid] < target:
#         low = mid + 1

#     else:
#         high = mid - 1




# text = "Sakshi"
# revesed_text = text[::-1]
# if text == reversed:
#     print("palindrome")
# else:
#     print("Not palindrome")  
     

# a = "programming"
# total = 0
# for ch in a:
#     if ch.lower() in "g":
#         total += 1
# print("total:", total)        





# n = int(input())
# for i in range(1, n + 1):
#     for j in range(i):
#         print("*", end="")    
#     print()    




    


