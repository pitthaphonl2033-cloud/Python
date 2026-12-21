print("=========================")
print("Beyond the Dark Portal")
print("=========================")

name=input("Enter Your Hero Name...")
coins=1000
food=1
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
print("The creature utters," "Please... help me.")
print("What will you do?")
print("1. Attack the creature")
print("2. Give the creature 1 food")
print("3. Use the mysterious potion")
print("4. Ignore the creature and continue")
answer=input("Choose 1, 2, 3, or 4.")
guardian = False
if answer=="1":
    print("The creature fights back!")
    health= health-30
    print("Health:", health)
    score=score-5
elif answer=="2":
    print("The creature accepts your food and trusts you.")
    print("The creature decides to join your adventure.")
    guardian=True
    guardianhealth = 50
    food= food-1
    print("food:", food)
    score=score+10
elif answer=="3":
    if potion==True:
        print("You give the creature the mysterious potion.")
        print("The creature drinks the potion and its wounds immediately heals.")
        print("The creature thanks you and joins your adventure.")
        potion=False
        guardian=True
        guardianhealth=100
        score=score+20
    else:
        print("You don't have a potion!")
        print("The creature looks at you helplessly and walks away.")
elif answer=="4":
    print("You walk away and ignore the creature.")
    print("You hear a strange growl behind you as you walk away.")

print("==== Hour 3 ====")
print("The Cave")
print("You encounter a strange cave opening in front of you.")
print("You continue walking inside.")
print("There are two paths inside the cave.")
print("1. Left")
print("2. Right")
answer=input("Which way do you choose?")
if answer=="1":
    print("You walk down the left path and discover a huge amount of treasure with many gold, jewelry, and rare stones.")
    print("You collect some of it and leave the rest to collect later.")
    coins=coins+500
    print("Coins:", coins)
    score=score+50
elif answer=="2":
    print("You walk down the right path and encounter a sleeping dragon guarding a big gem.")
    print("You quietly walk to get the gem but you step on the dragon's tail.")
    print("The sleeping dragon wakes up and sees you and your companion.")
    print("It starts to get ready to attack you.")
    if guardian==True:
        print("Suddenly, your companion jumps in front of you and draws out his sword to stab the dragon.")
        print("But the dragon attacked first and a row of fire shot straight at you and your companion.")
        print("You and your companion is alive, but burned.")
        health=health-40
        guardianhealth=guardianhealth-40
        print("Health:", health)
        print("Companion Health:", guardianhealth)
    else:
        print("You start running but the dragon shot a row of fire straight at you.")
        print("You're alive, but burned.")
        health=health-40
        print("Health:", health)
        score=score-20

print("==== Hour 4 ====")
print("The Strange Noise")
print("You continue through the cave and found its end.")
print("You walk through it and discover a small village.")
print("You hear a noise coming from a small cottage ahead of you.")
print("1. Enter the cottage")
print("2. Continue walking")
print("3. Buy supplies from a shop.")
answer=input("What will you do?")
magicalpotion=False
if answer=="1":
    print("You discover an old villager inside.")
    print("The villager tells you about the crystal at the end of the village.")
    print("The crystal is the cause of all the noises.")
    print("The villager gives you a health potion for the journey.")
    health=health+20
    print("Health:", health)
    score=score+20
    print("You continue on your journey.")
elif answer=="2":
    print("You decide not to enter the cottage.")
    print("You continue your journey to the end of the village.")
elif answer=="3":
    print("You find a nearby shop in the village.")
    print("The shopkeeper offers you two things:")
    print("a magical potion and bread.")
    print("You buy them and give the shopkeeper 400 coins.")
    coins=coins-400
    print("Coins:", coins)
    food= food+1
    print("Food:", food)
    magicalpotion = True
    score=score+15
print("==== Hour 5 ====")
print("The Crystal")
print("You walk to the end of the village and discover a small room.")
print("Inside the room, there is a big, glowing crystal.")
print('Your companion then walked in front of you and said,"You have come so far, hero, but do you know what you are about to destroy?"')
print("I am the guardian of this crystal.")
print("Long ago, I fought an evil creature in this land.")
print("It took me weeks to seal the creature in that crystal.")
print("I guarded it ever since, but lately it has been trying to break the crystal.")
print("It injured me and I went out to look for medicine.")
print("The noises you heard were from this crystal.")
print("The fate of this kingdom fall on you,",name)
print("1. Destroy the crystal")
print("2. Touch the crystal")
print("3. repair the crystal")
answer=input("What is your choice,"+name+"?")
if answer=="1":
