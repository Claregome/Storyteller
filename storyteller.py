name = input("What is your name? ")
print("Hello" + name)
gender = input("Are you a female or a male?")
print("You are a" + gender)

day = input("What day of the week is it?")
print("Today is" + day)

if gender == "female":
    pronoun = "she"
elif gender == "male":
    pronoun = "he"
else:
    pronoun = "it"

names = ["Tanya", "Sarah", "David", "Riley", "Dylan", "Yasmine", "Lana", "Lisa", "Jasmine", "Jennifer"]
roles = ["Doctor", "Lawyer", "Teacher", "Actor", "Accountant", "Programmer", "Architect", "Engineer"]
action = ["Performing surgery", ""]