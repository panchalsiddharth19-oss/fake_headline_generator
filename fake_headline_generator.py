# 1- import the randome module
import random

# 2- create subjects
subjects= [
    "Ranveer Singh",
    "Virat Kohli",
    "M.S. Dhoni",
    "Autorickshaw driver from Ahmedabad",
    "A Group of cows",
    "PM Narendra Modi",
    "A truck driver from Kerala"
] 

actions= [
    "eats",
    "plays garba",
    "dance",
    "cancels",
    "goes viral",
    "wins IPL trophy",
    "breaks the internet"
]

places_or_things = [
    "in government office",
    "at red Fort",
    "at city center",
    "in mumbai local train",
    "during ipl match",
    "at riverfront",
    "inside gandhi ashram"
]

#start the headline generation loop
while True:
    subject = random.choice(subjects)
    action = random.choice(actions)
    place_or_thing = random.choice(places_or_things)

    headline = f" BREAKING NEWS: {subject} {action} {place_or_thing} " 
    print("\n" + headline)

    user_input = input("\nDo you want another headline? (yes/no)").strip().lower()
    if user_input == "no":
        break

#print goodbye message
print("\nThanks for using Fake News Headline Generator. Have a Great Day")


