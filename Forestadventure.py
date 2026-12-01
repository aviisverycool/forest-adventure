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
        print('"You’re hurt. You need it more than I do right now."')
        print('"Thank you. Really."')
        print('"I can walk if we take it slow. And since you saved my skin, I’m going to tell you a secret. You saw that large boulder at the east entrance, right? The one with the faint spiral carved into it?"')
        print('"Yeah, I walked right past it. I didn\'t even notice the spiral, Why?"')
        print('"Its a beacon, a seal of a sort. My grandpa was a ranger a long time ago when this place was still in commision. It\'s at the top of the hill, not this one, a one farther, and larger. We have to light it. The forest changes in the night, and not for the good. Many people have come in. None have come out. People change drastically. They go insane."')
        print('"Wait, a beacon? I thought this was just a normal hiking trail, and how do we get there, i didnt bring a full days worth of food with me.    "')

    
elif x == "2": # You go the advanced path
    print("The advanced path... \n You think you can handle that?")