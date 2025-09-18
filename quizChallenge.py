import random

# exam_score = int(input("Enter your score (0-100): "))

# if exam_score > 90:
#     print("Excellent")
# elif exam_score >= 70:
#     print("Good")
# else: 
#     print("Needs Improvement")


# name = "john"
# greeting = 'Hello!'
# age = 30
# multi_line = '''This is a 
# multi-line string'''



# word = "Python"
# print(word[0])

# first_name = "John"
# last_name = "Doe"
# full_name = first_name + ' ' + last_name
# print(full_name)

# exclamation = "Wow!" *3
# print(exclamation)

# print(len(name))

# message = "    Hello World    "
# print(message.upper())
# print(message.lower())
# print(message.strip())
# print(message.replace("World", "Python"))
# print(message.split())


# words = ['Python', 'is', 'fun']
# sentence = " ".join(words)


# my_string = '            Coding temple is the best bootcamp ever!      '

# print(my_string.upper().strip())
# print(my_string.lower().strip())
# print(my_string.split())


# print("My name is {} and I am {} years old." .format(name, age))
# print(f"MY name is {name} and I am {age} years old.")

# first_names = ["Christian", "Dylan", "Travis", "Katelyn"]
# last_names = ["Sachs", "Katina", "Peck", "Mehner"]
# random_name = random.choice(first_names) + " " + random.choice(last_names)
# print(f"Random name: {random_name}")

# milk = 5
# eggs = 3
# coffee = 10
# total_cost = milk + eggs + coffee
# discount = total_cost * .1
# print(total_cost)
# print(total_cost - discount)

# print(2**3)
# print(pow(2,3))


# first_number = int(input("Please enter the first number"))
# second_num = int(input("Enter the second number"))

# add = first_number + second_num
# subtract = first_number - second_num
# multiply = first_number * second_num
# divide = first_number / second_num

# print(add)
# print(subtract)
# print(multiply)
# print(divide)


# weather = input("Hows the weather?")
# mood = input("How are you feeling today?")

# if (weather == 'sunny' and mood == 'happy'):
#     print("Go for a hike!")
# elif ( weather == 'raining' or mood == 'tired'):
#     print("Relax indoors!")

# num = 15

# if num > 0:
#     if num % 2 == 0:
#         print("The number is positive and even.")
#     else:
#         print("The number is positive and odd.")
# else:
#     print("The number is not positive.")

numbers = [1,2,3,4,5,6,7,8,9]
random_number = random.choice(numbers)
guess = int(input("Please enter a number betwen 1 and 9:  "))

if (guess == random_number):
    print("Congratulations, You guessed the secret number")
elif (guess > random_number):
    print("Too high")
else:
    print("Too low")



