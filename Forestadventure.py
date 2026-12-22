print("A grand adventure awaits you... \n\nYou have a travelling kit with a flashlight, medkit, and a compass. going into the forest you face east, and see a large boulder marking the standard entrance. \n")
print("You have 2 choices: (1) You can go through the standard path, or (2) go through the advanced route with minimal stop points")
x = input("Enter number: ")
if x == "1": #1
    print("The safe path huh.\n Thats alright, the advanced path isn't for everyone. \n")
    print("As you walk, you see many small critters, and many small plants. The sun's rays shining through the canopy of the forest, the quiet rustling of leaves, all collectively making the hike a pleasant experience.")
    print("Right before reaching a small hill about 2 miles in, you find an injured hiker named Mira.")
    print('"Oh thank the stars, I thought i was the only one here. Do you have anything to help with my sprain? I tripped on some acorns earlier."')
    print("You have a medkit, but you aren't sure if you should give it to her, since you might need it later in the hike")
    print("You have 3 choices: (1) You can give her the med kit, or (2) you can keep the med kit to yourself, or (3) give a part of your med kit.")
    x = input("Enter number: ")
    if x == "1": # You give the full medkit, 2
        print("You chose to give the full medkit to her. Selfless and kind, she will defenitely appreciate that.")
        print('"The whole thing? Are you sure? You don’t know how long you’ll be out here."')
        print('"You\'re hurt. You need it more than I do right now."')
        print('"Thank you. Really."')
        print('"I can walk if we take it slow. And since you saved my skin, I’m going to tell you a secret. You saw that large boulder at the east entrance, right? The one with the faint spiral carved into it?"')
        print('"Yeah, I walked right past it. I didn\'t even notice the spiral, Why?"')
        print('"Its a beacon, a seal of a sort. My grandpa was a ranger a long time ago when this place was still in commision. It\'s at the top of the hill, not this one, a one farther, and larger. We have to light it. The forest changes in the night, and not for the good. Many people have come in. None have come out. People change drastically. They go insane."')
        print('"Wait, a beacon? I thought this was just a normal hiking trail, and how do we get there, i didnt bring a full days worth of food with me."')
        print('"It was, but the rangers have long since abandoned the place after the the first person went missing."')
        print('"If you want to save the place, we have to go to the beacon soon, and it must be before night. Do you want to come with me?"')
        x = input("Enter your choice: (1) Yes, I want to help, or (2) No, I want to continue on my hike alone:")
        if x == "1": #3
            print("You chose to help her.")
            print("It looks to be taking multiple hours to walk toward the beacon. You both start to walk towards the beacon. ")
            print("After around 2 hours you come to a large river stopping you from going forward. You have 2 choices. (1) You can try to find a way across the river, or (2) you can try to find a way across the river.")
            x = input("Enter your choice: ")

    elif x == "2": # You keep the full medkit to yourself, 4
        print("You chose to keep the full medkit to yourself. You might need it more than she does right now, and you have a long hike ahead of you.")
        print('"I\'m sorry, but I can\'t give you my medkit. I might need it later in the hike."')
        print('"I\'ll manage, I\'ve been through worse, and I have a med kit in my car. I\'ll just have to go back to it."')
        print('"As you walk forward, you see her go back, and you continue on your hike. You see many more trees, and even a small creek. \n the sun is starting to set, and you need to get back to your car to get a tent or you can go back to your home."')
        print("You have 2 choices: (1) You can go back to your car and get your tent, or (2) you can go back to your home.")
        x = input("Enter your choice: ")
        if x == "1": #5
            print("You chose to go back to your car and get your tent.")
            print("As you walk back to your car, you hear trees rustle very loudly, and you see a shadowed figure moving through the trees.")
            print("You run faster, but the trees move around, and you have this feeling of immense doom.")
            print("you start to sprint as fast as you can, trees start slamming into the floor trying to attack you, the shadowed figure is getting closer and closer, and you have a sense of impending doom.")
            print("you narrowly reach your car, and you enter, locking the doors fully. as you sit down, the forest seemingly goes quiet and returns to normal.")
            print("you have 3 choices: (1) You can go back to your home and spend the night there, (2) you can get your tent and set up camp in the forest, or (3) you can stay in your car and spend the night there.")
            x = input("Enter your choice: ")
            if x == "1": #6
                print("You start driving back to your home, You start driving back to your home. the road is dark and endlessly winding, and you have this semi-real expectation to see the figure again")
                print("But you don't see it.")
                print("You reach your neighborhood. the streetlights flicker as you pass by, you pull into your driveway, and just sit.")
                print("You have a sense of relief, but you still have this uneasy feeling that will follow you.")
                print("You have reached the safe ending. \n\nYou have survived the forest, but you still have this uneasy feeling that will follow you for the rest of your life. \n\nYou have reached the end of the game. \n\nThank you for playing!")
            if x == "2": #7
                print("You set up your tent, and try to sleep, but your ongoing uneasy feeling restricts you from sleeping.")
                print("after setting up your tent, you feel the area around you get noticeably colder, not forcasted by the weather, and you feel this sense of overwhelming dread.")
                print("You hear an unnatural rustling of the trees, and you see the same shadowed figure from earlier, and it seems to be starving. everything around you seemingly is shadowed into nothingness, and you have a sense of impending doom.")
                print("You have reached a bad ending. \n\nYou have died in the forest, and the figure ate you. \n\nYou have reached the end of the game. \n\nThank you for playing!")
            if x == "3": #8
                print("You stay in your car, and try to sleep, but ")
        elif x == "2": #9
            print("You chose to go back to your home.")
            print("As you walk back to your car, you hear the wind rustle loudly through the trees, and you see the sun start to slightly set. you have an uneasy sense, and you start to walk faster. You start to drive home, but you don't see the moon ever rise up. You reach your home, double check your doors are locked, and safely rest. You have a sense of relief, but you still have this uneasy feeling that will follow you.")
            print("You have reached the safe ending. \n\nYou have survived the forest, but you still have this uneasy feeling that will follow you for leaving Mira alone. \n\nYou have reached the end of the game. \n\nThank you for playing!")
elif x == "2": # You go the advanced path, 10
    print("The advanced path... \n You think you can handle that?")
    print("You push through thick ferns, branches scratching your arms. the forest gets quiet.")
    print("after about an hour of tedious hiking, you see a deep ravine, with the bridge completely destroyed.")
    print("You have 2 choices: (1) You can try to find a way around the ravine, or (2) you can try to jump across the ravine.")
    x = input("Enter number: ")
    if x == "1": # You try to find a way around, 11
        print("you try to to find a way aroun the ravine, and after 30 minutes of gathering, you collect many small trees to make a rudementary bridge to cross the ravine.")
        print("You cross the ravine, and continue on your hike.")
    elif x == "2": # You try to jump across the ravine, 12
        print("You try to jump across the ravine, and you barely make it across, but are injured in the process. You have a sprained ankle, and your shoe fell into the ravine.")
        print("You have 2 choices: (1) you can use the medkit to treat your ankle, or (2) you can continue on the hike with your sprained ankle.")
        x = input("Enter number: ")
        if x == "1": # You use the medkit to treat your ankle, 13
            print("You use the plaster from your medkit to treat your ankle, and after a few hours of hiking, you reach a small clearing with a stream. You set up camp for the night.") # placeholder
        elif x == "2": # You continue on the hike with your sprained ankle, 14
            print("You continue on the hike with your sprained ankle, and after a few hours of hiking, you reach a small clearing with a stream. You set up camp for the night.") # placeholder