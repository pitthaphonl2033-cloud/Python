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
    print("The merchant looks at you angrily while you walk away.")
    score = score+5
elif answer=="2":
    print("The merchant calls you back and takes 50 coins from you.")
    coins= coins - 50
    print("Coins:", coins)
elif answer=="3":
    print("The merchant thanks you and gives you a mysterious potion.")
    score = score+10
    potion = True
else:
    print("Answer invalid!")

print("==== Hour 2 ====")
print("Beyond the Portal")
print("You walked and reached the portal entrance and you walk in.")
print("The sky turns a gloomy shade of purple and huge glowing crystals float around you.")
print("Suddenly, a strange creature steps out of the darkness")
print("Its eyes glow red and scary, but it appears to be injured.")
print('The creature says, "Please... help me."')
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
        print("The creature drinks the potion and its wounds immediately heal.")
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
else:
    print("Answer invalid!")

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
    print("You quietly approach the gem but you accidentally step on the dragon's tail.")
    print("The sleeping dragon wakes up and sees you and your companion.")
    print("It starts to get ready to attack you.")
    if guardian==True:
        print("Suddenly, your companion jumps in front of you and draws out his sword to stab the dragon.")
        print("But the dragon attacked first and a stream of fire shot straight at you and your companion.")
        print("You and your companion are still alive, but burned.")
        health=health-40
        guardianhealth=guardianhealth-40
        print("Health:", health)
        print("Companion Health:", guardianhealth)
    else:
        print("You start running but the dragon shot a stream of fire straight at you.")
        print("You're still alive, but burned.")
        health=health-40
        print("Health:", health)
        score=score-20
else:
    print("Answer invalid!")

print("==== Hour 4 ====")
print("The Strange Noise")
print("You continue through the cave and find its end.")
print("You walk through it and discover a small village.")
print("You hear a noise coming from a small cottage ahead of you.")
print("1. Enter the cottage")
print("2. Continue walking")
print("3. Buy supplies from a shop.")
answer=input("What will you do?")
magicalpotion=False
sword=False
if answer=="1":
    print("You discover an old villager inside.")
    print("The villager tells you about the crystal at the end of the village.")
    print("The crystal is the cause of all the noises.")
    print("The villager gives you a health potion for the journey.")
    health=min(health+20, 100)
    print("Health:", health)
    score=score+20
    print("You continue on your journey.")
elif answer=="2":
    print("You decide not to enter the cottage.")
    print("You continue your journey to the end of the village.")
elif answer=="3":
    print("You find a nearby shop in the village.")
    print("The shopkeeper offers you three things:")
    print("a magical potion, bread, and a sword.")
    print("You buy them and give the shopkeeper 500 coins.")
    coins=coins-500
    print("Coins:", coins)
    food= food+1
    print("Food:", food)
    magicalpotion = True
    sword=True
    score=score+15
else:
    print("Answer invalid!")

print("==== Hour 5 ====")
print("The Crystal")
print("You walk to the end of the village and discover a small room.")
print("Inside the room, there is a big, glowing crystal.")
if guardian==True:
    print('Your companion then walked in front of you and said,"You have come so far, hero, but do you know what you are about to destroy?"')
    print("I am the guardian of this crystal.")
    print("Long ago, I fought an evil creature in this land.")
    print("It took me weeks to seal the creature in that crystal.")
    print("I guarded it ever since, but lately it has been trying to break the crystal.")
    print("It injured me and I went out to look for medicine.")
    print("The noises you heard were from this crystal.")
    print("This crystal is about to break and release the creature, as you can see by the cracks on the crystal and the room shaking.")
    print("The fate of this kingdom falls on you,",name)
    print("1. Destroy the crystal")
    print("2. Touch the crystal")
    print("3. Repair the crystal")
    answer=input("What is your choice,"+name+"?")
    if answer=="1":
        if sword==True:
            print("You jump and raise your sword to hit the crystal.")
            print("You hit it and the crystal breaks.")
            print("The creature is freed and it destroys everything in its path.")
            health=health-50
            if health<=0:
                print("Health:", health)
                print("The creature destroys everything in the portal world.")
                print("You didn't survive.")
                print("GAME OVER...")
            else:
                print("Health:", health)
                print("The creature breaks free from the crystal and destroys everything in the portal world.")
                print("You barely manage to escape through the portal.")
                print("It is coming for your world next; your world is doomed.")
                print("GAME OVER...")
        else:
            print("You jump and raise your fist to punch the crystal.")
            print("You punch it and the crystal breaks.")
            print("The creature is freed and it destroys everything in its path.")
            score=score-20
            health=health-50
            if health<=0:
                print("Health:", health)
                print("The creature destroys everything in the portal world.")
                print("You didn't survive.")
                print("GAME OVER...")
            else:
                print("Health:", health)
                print("The creature breaks free from the crystal and destroys everything in the portal world.")
                print("You barely manage to escape through the portal.")
                print("It is coming for your world next; your world is doomed.")
                print("GAME OVER...")
    elif answer=="2":
        print("You touch the crystal and suddenly a picture starts forming in your mind.")
        print("A protector of this kingdom commanding an army to battle,")
        print("Then you see a defeated army with the protector.")
        print('The creature then spoke, "I promised them victory like I always did. I always protected them."')
        print("And look what they did to me, they imprisoned me, locked me away like I did something terrible.")
        print('"He was once the greatest protector this kingdom had ever known. But somewhere along the way, he forgot what he was fighting for," the guardian spoke.')
        print("The room began shaking again, as more cracks started appearing.")
        print("The guardian used all of his remaining power to seal the crystal once more.")
        print("The room stopped shaking right after the crystal was fixed again, and the fallen protector remains locked in the crystal.")
        print("You returned through the portal to your village.")
        print("The portal closed and the noises faded away.")
        print("THE END")
        score=score+30
    elif answer=="3":
        if magicalpotion==True:
            print("You use your magical potion on yourself and the guardian to repair the crystal together.")
            print("Together, you and the guardian sealed the cracks of the crystal.")
            print("The room stopped shaking for a moment, but a moment later, it started shaking again.")
            print("The crystal started forming cracks again.")
            print(f"{name}: I know what I need to do to stop this crystal from breaking.")
            print("Guardian: How?")
            print(f"{name}: I can become the new guardian and then with my new power, I can seal the cracks better than you did.")
            print("Guardian: But you will be stuck here forever.")
            print(f"{name}: I'll do it, for you, for all of the people.")
            print("Then the guardian begins an enchantment that would transfer the force of a guardian to you.")
            print("You feel a surge of energy flowing through you.")
            print("When the guardian finishes the enchantment, you begin channeling energy and seal the cracks.")
            print("In the end, the cracks were sealed, the room stopped shaking, the creature remains sealed forever, and you become a hero that will not be forgotten.")
            print("THE END")
        else:
            print("Together, you and the guardian tried to seal the cracks of the crystal but failed miserably.")
            print("The crystal started forming more cracks.")
            print(f"{name}: I know what I need to do to stop this crystal from breaking.")
            print("Guardian: How?")
            print(f"{name}: I can become the new guardian and then with my new power, I can seal the cracks better than you did.")
            print("Guardian: But you will be stuck here forever.")
            print(f"{name}: I'll do it, for you, for all of the people.")
            print("Then the guardian begins an enchantment that would transfer the force of a guardian to you.")
            print("You feel a surge of energy flowing through you.")
            print("When the guardian finishes the enchantment, you begin channeling energy and seal the cracks.")
            print("In the end, the crack was sealed, the room stopped shaking, the creature remains sealed forever, and you become a hero that will not be forgotten.")
            print("THE END")
    else:
        print("Answer invalid!")
else:
    print("You slowly approach the crystal.")
    print("Suddenly, a strange voice echoes through the room.")
    print('Creature: "Please... help me."')
    print("You look around, but there is nobody else in the room.")
    print('Creature: "I have been waiting for someone to come."')
    print("The crystal begins glowing brighter.")
    print('Creature: "Tell me, hero. Do you know why this crystal is here?"')
    print(f"{name}: No, I do not know.")
    print('Creature: "The people here trapped me inside this crystal when I had done nothing wrong."')
    print('Creature: "I will give you power and wealth if you free me."')
    print('Creature: "We will rule this kingdom together!"')
    print("A list of choices forms in your head.")
    print("1. Break the crystal")
    print("2. Touch the crystal")
    print("3. Take the creature's deal")
    answer=input('Creature: So... will you help me?")
