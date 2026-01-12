# Write code below 💖

name = input("Type your name: ")
print("Hello ", name, "Welcome to magical talking hat at Hogwarts School of Witchcraft and Wizardry. \nThe hat decides which of the four Houses each first-year student goes to: ")

print("The maximum score you get in a house will be yours")

Gryffindor_score = 0
Ravenclaw_score = 0
Hufflepuff_score = 0
Slytherin_score = 0

print("\nA. Do you like Dusk or Dawn? \nType 1 for Dawn. \nType 2 for Dusk. ")

answer = int(input("\nEnter your preferred output (1 - 2): "))

if answer == 1:
  Gryffindor_score += 1
  Ravenclaw_score += 1
elif answer == 2:
  Hufflepuff_score += 1
  Slytherin_score += 1
else:
  print("Wrong input")

print("\nB. When I'm dead, I want people to remember me as? \nType 1 for Good. \nType 2 for Great. \nType 3 for wise. \nType 4 for Bold.")

answer = int(input("\nEnter your preferred output (1 - 4): "))

if answer == 1:
  Hufflepuff_score += 2
elif answer == 2:
  Slytherin_score += 2
elif answer == 3:
  Ravenclaw_score += 2
elif answer == 4:
  Gryffindor_score += 2
else:
  print("Wrong input")


print("\nC. Which kind of instrument most pleases your ear? \nType 1 for Violin. \nType 2 for trumpet. \nType 3 for piano. \nType 4 for drum.")

answer = int(input("\nEnter your preferred output (1 - 4): "))

if answer == 1:
  Slytherin_score += 4 
elif answer == 2:
  Hufflepuff_score += 4
elif answer == 3:
  Ravenclaw_score += 4
elif answer == 4:
  Gryffindor_score += 4
else:
  print("Wrong input")

print("Your Gryffindor match is: ", Gryffindor_score) 
print("Your Ravenclaw match is: ", Ravenclaw_score)
print("Your Hufflepuff match is: ", Hufflepuff_score)
print("Your Slytherin match is: ", Slytherin_score)