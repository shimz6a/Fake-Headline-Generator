#1 import randm module
import random

#2 create subjects
subjects = [
    "parrot",
    "cat",
    "dog",
    "amir",
    "ali",
]

actions =[
    "eat",
    "play",
    "walk",
    "read",
    "drive",
]

place_or_thing =[
    "at the gate",
    "the car",
    "to the road side",
    "a book",
    "in the garden"
]

#head line generator
while True:
    subject =random.choice(subjects)
    action = random.choice(actions)
    place = random.choice(place_or_thing)

    headline= f"BREAKING NEWS:{subjects} {action} {place_or_thing}"
    print("\n"+ headline)
    user_input = input("\n Do you want another headline? (yes/no)").strip().lower()
    if user_input=="no":
        break

#print goodbye message
print("\n thankyou for using our application")
