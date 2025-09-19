import random

name = input("What is your name? ")
print("Hello " + name)
gender = input("Are you a female or a male?")
print("You are a" + gender)

day = input("What day of the week is it?")
print(" Today is " + day)


if gender == "female":
    pronoun = "she"
elif gender == "male":
    pronoun = "he"
else:
    pronoun = "it"

names = ["Tanya", "Sarah", "David", "Riley", "Dylan", "Yasmine", "Lana", "Lisa", "Jasmine", "Jennifer"]
roles = ["Doctor", "Lawyer", "Teacher", "Actor", "Accountant", "Programmer", "Architect", "Engineer"]
places = ["Malaysia", "Thailand", "France", "Spain", "Italy", "Russia", "Nigeria", "South Africa", "Germany", "Denmark"]
actions = ["Examine", "Defend", "Teach", "Acting", "Analysis", "Programming", "Designing", "Inspection"]

actor_name = random.choice(names)
actor_roles = random.choice(roles)
quest = random.choice(actions)
magic_place = random.choice(places)

story = " Once upon a time there was a " + actor_roles + " called " + name + " . " + pronoun + " and some friends found themselves in the magic land of " + magic_place + ".This land ruled by " + actor_name + " the " + actor_name + " the " + actor_roles + ". Allow a sudden a mysterious voice spoke to them from high in the sky and said you must " + quest + " " + actor_name + " the " + actor_roles + " to lift the curse of not being able to use technology "
print(story)
