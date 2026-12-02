print("A grand adventure awaits you... \n\nYou have a travelling kit with a flashlight, medkit, and a compass. going into the forest you face east, and see a large boulder marking the standard entrance. \n")
print("You have 2 choices: (1) You can go through the standard path, or (2) go through the advanced route with minimal stop points")
x = input("Enter number: ")
if x == "1":
    print("The safe path huh.\n Thats alright, the advanced path isn't for everyone. \n")
    print("As you walk, you see many small critters, and many small plants. The sun's rays shining through the canopy of the forest, the quiet rustling of leaves, all collectively making the hike a pleasant experience.")
    print("Right before reaching a small hill about 2 miles in, you find an injured hiker named Mira.")
    print('"Oh thank the stars, I thought i was the only one here. Do you have anything to help with my sprain? I tripped on some acorns earlier."')
    print("You have a medkit, but you aren't sure if you should give it to her, since you might need it later in the hike")
    print("You have 3 choices: (1) You can give her the med kit, or (2) you can keep the med kit to yourself, or (3) give a part of your med kit.")
    x = input("Enter number: ")
    if x == "1": # You give the full medkit
        print("You chose to give the full medkit to her. Selfless and kind, she will defenitely appreciate that.")
        print('"The whole thing? Are you sure? You don’t know how long you’ll be out here."')
        print('"You\'re hurt. You need it more than I do right now."')
        print('"Thank you. Really."')
        print('"I can walk if we take it slow. And since you saved my skin, I’m going to tell you a secret. You saw that large boulder at the east entrance, right? The one with the faint spiral carved into it?"')
        print('"Yeah, I walked right past it. I didn\'t even notice the spiral, Why?"')
        print('"Its a beacon, a seal of a sort. My grandpa was a ranger a long time ago when this place was still in commision. It\'s at the top of the hill, not this one, a one farther, and larger. We have to light it. The forest changes in the night, and not for the good. Many people have come in. None have come out. People change drastically. They go insane."')
        print('"Wait, a beacon? I thought this was just a normal hiking trail, and how do we get there, i didnt bring a full days worth of food with me.    "')
        print('"It was, but the rangers have long since abandoned the place after the the first person went missing."')
        print('"If you want to save the place, we have to go to the beacon soon, and it must be before night. Do you want to come with me?"')
    elif x == "2": # You keep the full medkit to yourself
        print("You chose to keep the full medkit to yourself. You might need it more than she does right now, and you have a long hike ahead of you.")
        print('"I\'m sorry, but I can\'t give you my medkit. I might need it later in the hike."')
        print('"I\'ll manage, I\'ve been through worse, and I have a med kit in my car. I\'ll just have to go back to it."')
        print('"As you walk forward, you see her go back, and you continue on your hike. You see many more trees, and even a small creek. \n the sun is starting to set, and you need to get back to your car to get a tent or you can go back to your home."')
        print("You have 2 choices: (1) You can go back to your car and get your tent, or (2) you can go back to your home.")
        x = input("Enter your choice: ")
        if x == "1":
            print("You go back to your car and get your tent. You set up camp for the night.") # placeholder
        elif x == "2":
            print("You go back to your home and spend the night there.") # placeholder

elif x == "2": # You go the advanced path
    print("The advanced path... \n You think you can handle that?")
    print("You push through thick ferns, branches scratching your arms. the forest gets quiet.")
    print("after about an hour of tedious hiking, you see a deep ravine, with the bridge completely destroyed.")
    print("You have 2 choices: (1) You can try to find a way around the ravine, or (2) you can try to jump across the ravine.")
    x = input("Enter number: ")
    if x == "1": # You try to find a way around
        print("you try to to find a way aroun the ravine, and after 30 minutes of gathering, you collect many small trees to make a rudementary bridge to cross the ravine.")
        print("You cross the ravine, and continue on your hike.")
    if x == "2": # You try to jump across the ravine
        print("You try to jump across the ravine, and you barely make it across, but are injured in the process. You have a sprained ankle, and your shoe fell into the ravine.")
        print("You have 2 choices: (1) you can use the medkit to treat your ankle, or (2) you can continue on the hike with your sprained ankle.")
        x = input("Enter number: ")
        if x == "1": # You use the medkit to treat your ankle
            print("You use the medkit to treat your ankle, and continue on your hike.") # placeholder
        elif x == "2": # You continue on the hike with your sprained ankle
            print("You continue on the hike with your sprained ankle, and after a few hours of hiking, you reach a small clearing with a stream. You set up camp for the night.") # placeholder