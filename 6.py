print("=========================")
print("Beyond the Dark Portal")
print("=========================")

name=input("Enter Your Hero Name...")
coins=1000
food=10
health=100
score=0

print("Welcome,", name)
print("A mysterious dark portal just appeared in the kingdom.")
print("Every night, sound of creatures come out and disturb the villagers.")
print("Who knows what might be lurking in there.")
print("You have a limited amount of coins, food, and health.")
print("Find what causes the noise and close the portal.")
print("Your destiny awaits...")
print("Coins:", coins)
print("Food:", food)
print("Health:", health)

print("==== Hour 1 ====")
print("The Village Marketplace")
print("You quickly left to go to the portal but bumped into a merchant and knocked down the things he was carrying.")
print("What will you do?")
print("1. Apologize and quickly walk away")
print("2. Walk away")
print("3. Apologize and offer to carry his things")
answer=input("Choose 1, 2, or 3")
potion = False
if answer=="1":
    print("The merchant looks at you annoyingly while you walk away.")
    score = score+5
elif answer=="2":
    print("The merchant calls you back and takes 50 coins from you.")
    coins= coins - 50
    print("Coins:", coins)
elif answer=="3":
    print("The merchant thanks you and gives you a mysterious potion.")
    score = score+10
    potion = True

print("==== Hour 2 ====")
print("Beyond the Portal")
print("You walked and reached the portal entrance and you walk in.")
print("The sky turns a gloomy shade of purple and huge glowing crystals float around you.")
print("Suddenly, a strange creature steps out of the darkness")
print("Its eyes glows red and scary, but it appears to be injured.")
print("The creature utters, "Please... help me."")
print("What will you do?")
print("1. Attack the creature")
print("2. Give the creature 1 food")
print("3. Use the mysterious potion")
print("4. Ignore the creature and continue")
answer=input("Choose 1, 2, 3, or 4.")
guardian = False
if answer=="1":
    ("The creature fights back!")
    health= health-30
    print("Health:", health)
elif answer=="2":
    print("The creature accepts your food and trusts you.")
    print("The creature decides to join your adventure.")
    guardian=True
    guardianhealth = 50
elif answer="3":
