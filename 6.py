def start_game():   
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
    print("Every night, the sounds of creatures coming from the portal disturb the villagers.")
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
    while answer not in ["1", "2", "3"]:
        print("Invalid Answer! Please Try Again.")
        answer=input("Choose 1, 2, or 3")
        
    potion = False
    if answer=="1":
        print("The merchant looks at you angrily while you walk away.")
        score = score+5
    elif answer=="2":
        print("The merchant calls you back and takes 50 coins from you.")
        coins= coins - 50
        print("Coins:", coins)
        score=score-5
    elif answer=="3":
        print('Merchant: "Thank you for helping me! I will give you this potion as a reward."')
        score = score+10
        potion = True
    
    print("==== Hour 2 ====")
    print("Beyond the Portal")
    print("You reach the portal entrance and walk inside.")
    print("The sky turns a gloomy shade of purple and huge glowing crystals float around you.")
    print("Suddenly, a strange creature steps out of the darkness")
    print("Its eyes glow red and it looks terrifying, but it appears to be injured.")
    print('Mysterious Creature: "Please... help me."')
    print("What will you do?")
    print("1. Attack the creature")
    print("2. Give the creature 1 food")
    print("3. Use the mysterious potion")
    print("4. Ignore the creature and continue")
    answer=input("Choose 1, 2, 3, or 4.")
    while answer not in ["1", "2", "3", "4"]:
        print("Invalid Answer! Please Try Again.")
        answer=input("Choose 1, 2, 3, or 4.")
    guardian = False
    if answer=="1":
        print("The creature fights back!")
        health= health-30
        print("Health:", health)
        score=score-10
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
        score=score-10
    
    print("==== Hour 3 ====")
    print("The Cave")
    print("You encounter a strange cave opening in front of you.")
    print("You continue walking inside.")
    print("There are two paths inside the cave.")
    print("1. Left")
    print("2. Right")
    answer=input("Which way do you choose?") 
    while answer not in ["1", "2"]:
        print("Invalid Answer! Please Try Again.")
        answer=input("Which way do you choose? Press 1 or 2.")
        
    if answer=="1":
        print("You walk down the left path and discover a huge amount of treasure including gold, jewelry, and rare stones.")
        print("You collect some of it and leave the rest to collect later.")
        coins=coins+500
        print("Coins:", coins)
        score=score+50
    elif answer=="2":
        print("You walk down the right path and encounter a sleeping dragon guarding a big gem.")
        print("You quietly approach the gem but you accidentally step on the dragon's tail.")
        print("The sleeping dragon wakes up and sees you.")
        print("It starts to get ready to attack you.")
        if guardian==True:
            print("Suddenly, your companion jumps in front of you and draws his sword to stab the dragon.")
            print("But the dragon attacked first and a stream of fire shot straight at you and your companion.")
            print("You and your companion are still alive, but burned.")
            health=health-40
            guardianhealth=guardianhealth-40
            score=score-20
            print("Health:", health)
            print("Companion Health:", guardianhealth)
        else:
            print("You start running but the dragon shot a stream of fire straight at you.")
            print("You're still alive, but burned.")
            health=health-40
            print("Health:", health)
            score=score-20
    
    print("==== Hour 4 ====")
    print("The Strange Noise")
    print("You continue through the cave and find its end.")
    print("You walk through it and discover a small village.")
    print("You hear a noise coming from a small cottage ahead of you.")
    print("1. Enter the cottage")
    print("2. Continue walking")
    print("3. Buy supplies from a shop.")
    answer=input("What will you do?")
    while answer not in ["1","2", "3"]:
        print("Invalid Answer! Please Try Again.")
        answer=input("What will you do? Press 1, 2, or 3.")
        
    magicalpotion=False
    sword=False
    if answer=="1":
        print("You discover an old villager inside.")
        print('Old Villager: "There is a crystal at the end of this village."')
        print("""Old Villager: "The crystal is the cause of all the noises you've been hearing.""")
        print("The old villager gives you a health potion for the journey.")
        health=min(health+20, 100)
        print("Health:", health)
        score=score+20
        print("You continue on your journey.")
    elif answer=="2":
        print("You decide not to enter the cottage.")
        print("You continue your journey to the end of the village.")
        score=score-5
    elif answer=="3":
        print("You find a nearby shop in the village.")
        print("You find a shopkeeper inside.")
        print('Shopkeeper: "I offer you 3 things for 500 coins: a magical potion, a sword, and bread."')
        print("You buy them and give the shopkeeper 500 coins.")
        coins=coins-500
        print("Coins:", coins)
        food= food+1
        print("Food:", food)
        magicalpotion = True
        sword=True
        score=score+15
    
    print("==== Hour 5 ====")
    print("The Crystal")
    print("You walk to the end of the village and discover a small room.")
    print("Inside the room, there is a big, glowing crystal.")
    if guardian==True:
        print("Your companion steps in front of you.")
        print('Companion: "You have come so far, hero, but do you know what you are about to destroy?"')
        print('Companion: "I am the guardian of this crystal."')
        print('Guardian: "Long ago, I fought an evil creature in this land."')
        print('Guardian: "It took me weeks to seal the creature in that crystal."')
        print('Guardian: "I guarded it ever since, but lately it has been trying to break the crystal."')
        print('Guardian: "It injured me and I went out to look for medicine."')
        print('Guardian: "The noises you heard were from this crystal."')
        print('Guardian: "This crystal is about to break and release the creature, as you can see by the cracks on the crystal and the room shaking."')
        print(f'Guardian: "The fate of this kingdom falls on you, {name}."')
        print("1. Destroy the crystal")
        print("2. Touch the crystal")
        print("3. Repair the crystal")
        answer=input(f'Guardian: "What is your choice, {name}?"')
        while answer not in ["1", "2", "3"]:
            print("Invalid Answer! Please Try Again.")
            answer=input(f'Guardian: "What is your choice, {name}?" Press 1, 2, or 3.')
            
        if answer=="1":
            if sword==True:
                print("You jump and raise your sword to hit the crystal.")
                print("You hit it and the crystal breaks.")
                print("The creature is freed and it destroys everything in its path.")
                health=health-50
                score=score-20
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
            print('Creature: "I promised them victory like I always did. I always protected them."')
            print('Creature: "And look what they did to me, they imprisoned me, locked me away like I did something terrible."')
            print('Guardian: "He was once the greatest protector this kingdom had ever known. But somewhere along the way, he forgot what he was fighting for."')
            print("The room began shaking again, as more cracks started appearing.")
            print("The guardian used all of his remaining power to seal the crystal once more.")
            print("The room stopped shaking right after the crystal was repaired, and the fallen protector remains locked in the crystal.")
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
                print(f'{name}: "I know what I need to do to stop this crystal from breaking."')
                print('Guardian: "How?"')
                print(f'{name}: "I can become the new guardian and then with my new power, I can seal the cracks better than you did."')
                print('Guardian: "But you will be stuck here forever."')
                print(f"""{name}: "I'll do it, for you, for all of the people." """)
                print("Then the guardian begins an enchantment that would transfer the guardian's power to you.")
                print("You feel a surge of energy flowing through you.")
                print("When the guardian finishes the enchantment, you begin channeling energy and seal the cracks.")
                print("In the end, the cracks were sealed, the room stopped shaking, the creature remains sealed forever, and you become a hero that will not be forgotten.")
                score=score+50
                print("THE END")
            else:
                print("Together, you and the guardian tried to seal the cracks of the crystal but failed miserably.")
                print("The crystal started forming more cracks.")
                print(f'{name}: "I know what I need to do to stop this crystal from breaking."')
                print('Guardian: "How?"')
                print(f'{name}: "I can become the new guardian and then with my new power, I can seal the cracks better than you did."')
                print('Guardian: "But you will be stuck here forever."')
                print(f"""{name}: "I'll do it, for you, for all of the people." """)
                print("Then the guardian begins an enchantment that would transfer the guardian's power to you.")
                print("You feel a surge of energy flowing through you.")
                print("When the guardian finishes the enchantment, you begin channeling energy and seal the cracks.")
                print("In the end, the cracks were sealed, the room stopped shaking, the creature remains sealed forever, and you become a hero that will not be forgotten.")
                score=score+50
                print("THE END")
    else:
        print("You slowly approach the crystal.")
        print("Suddenly, a strange voice echoes through the room.")
        print('Creature: "Please... help me."')
        print("You look around, but there is nobody else in the room.")
        print('Creature: "I have been waiting for someone to come."')
        print("The crystal begins glowing brighter.")
        print('Creature: "Tell me, hero. Do you know why this crystal is here?"')
        print(f'{name}: "No, I do not know."')
        print('Creature: "The people here trapped me inside this crystal when I had done nothing wrong."')
        print('Creature: "I will give you power and wealth if you free me."')
        print('Creature: "We will rule this kingdom together!"')
        print("A list of choices forms in your head.")
        print("1. Break the crystal")
        print("2. Touch the crystal")
        print("3. Take the creature's deal")
        answer=input('Creature: "So... will you help me?"')
        while answer not in ["1", "2", "3"]:
            print("Invalid Answer! Please Try Again.")
            answer=input('Creature: "So... will you help me?" Press 1, 2, or 3.')
        if answer=="1":
            print("You strike the crystal with all your strength.")
            print("The crystal shatters into pieces and a strange liquid starts flowing out.")
            print("""Creature: "At last... I'm free!" """)
            print('Creature: "And now nothing can stop me from destroying this world!"')
            print(f'{name}: "But what about your promise? My power, my wealth, you promised me!"')         
            print("At that moment, you suddenly realized that it was all a lie.")
            print("The creature went on to destroy everything in the portal world")         
            score=score-20
            health=health-50
            if health<=0:
                print("Health:", health)
                print("You didn't survive.")
                print("GAME OVER...")
            else:
                print("Health:", health)
                print("You barely manage to escape through the portal.")
                print("Luckily, you survived.")
                print("But it is coming for your world next; your world is doomed.")
                print("GAME OVER...")
        elif answer=="2":
            print("You step forward and touch the crystal.")
            print("The room disappears and a picture starts forming in your mind.")
            print("An army general leading his army to battle.")
            print("You watch as the battle ends in defeat.")
            print("The army general returns with his surviving soldiers to their king.")
            print('King: "You promised us a victory against the enemy. You failed to keep that promise."')
            print('Army General: "I brought you many victories and the one time I failed to keep my promise you turn against me?"')
            print('King: "Lock him up, and he will be kept imprisoned forever!"')
            print("The army general was imprisoned in a crystal forever to pay for their defeat.")
            print("A machine was hidden in the walls of the room the crystal was in to run a strange liquid into the crystal.")
            print("The liquid would strengthen the crystal and prevent it from breaking easily.")
            print("The vision stops. You return to the same room holding the crystal.")
            print("You find the machine hidden in the wall. A pump hums quietly inside it.")
            print("The machine is still in perfect condition.")
            print("You decide to leave the creature imprisoned.")
            print("You turn away from the crystal and walk back through the portal.")
            print("You return to the village in the busy market.")
            print("A villager came up to you asking about the noise.")
            print('Villager: "So what was the noise in the portal?"')
            print(f'{name}: "Just a machine doing its job. Nothing to worry about anymore."')
            score=score+30
            print("THE END")
        elif answer=="3":
            print("You decide to trust the creature.")
            print("You strike the crystal with all your strength.")
            print("The crystal shatters into pieces and a strange liquid flows out.")
            print("""Creature: "At last... I'm free!" """)
            print(f'Creature: "Thank you, {name}. I will never forget your kindness."')
            print('Creature: "Return to Erdwyn, your world, and wait for me. I shall follow you soon."')
            print('Creature: "I promise I will return with unimaginable wealth and power for you."')
            print("You smile, believing that your life would change greatly.")
            print("You walk through the portal and return to your world.")
            print("Days turn into weeks.")
            print("And weeks turn into months, and yet no sign of the creature.")
            print("Then you finally realize...")
            print("You have been tricked.")
            score=score+20
            print("THE END.")
    print("===============")
    print("  Game Report")        
    print("===============")
    print()
    print("Hero name:", name)
    print()
    print("--- Final Resources ---")
    print("Coins:", coins)
    print("Food:", food)
    print("Health:", health)
    print()
    print("Score:", score)
    if score>=130:
        print("Spectacular!")
        print("The King's Best Hero")
        print("You would be remembered as a true hero for generations to come!")           
        print("Have you ever chose a bad decision before?")
    elif score>=100:
        print("Great Job!")
        print("A Worthy Hero")          
        print("The king would definetly reward you for your decisions and score.")
    elif score>=70:
        print("A Trusted Adventurer")
        print("Capable of making good decisions.")            
        print("I wonder what would happen if you start making bad ones...")        
    elif score>=55:
        print("A Worthy Effort...")
        print("You actually made decent decisions!")
        print("It wouldn't hurt to try get a better score, right?")
    elif score>=-10:
        print("The kingdom will remember your questionable decisions.")
        print("Your choices really matter!")
    elif score<=-15:
        print("Seriously?")
        print("The kingdom put their trust on this hero with a negative score?")
        print("Try better next time...")


while True:
    start_game()
    replay=input("Would you like to play again? (Yes/No)").lower()
    while replay not in ["yes", "no"]:
        print("Invalid Answer! Please type yes/no.")
        replay=input("Would you like to play again? (Yes/No)").lower()
    if replay=="no":
        print("Thanks for playing!")
        break
