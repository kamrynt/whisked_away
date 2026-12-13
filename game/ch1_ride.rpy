## Chapter One: the ride to the academy.

label chapter_one:
    call chapter("Chapter One", "Move In")
    play music "audio/city_night.ogg" fadein 2.0
    scene bg car with longdissolve
    think "Wow. I'm heading to the academy. Why couldn't she come here with me?"
    think "Everything is so much quieter without her."
    think "Too quiet. Like the world forgot to turn the volume back up."
    play sound "audio/sfx/engine.ogg"
    "A loud car rumbles up behind us, then swerves and cuts us off."
    play sound "audio/sfx/horn.ogg"
    with vpunch
    "The driver leans on the horn."
    dr "I'm sorry if that scared you. So many assholes once you get to the city."
    mc "Haha, you're good. At least we have some good people to even it out."

    menu:
        dr "I like your mindset. We need more people like you."
        "Thank you.":
            $ driver_route = "thanks"
            jump ride_thanks
        "We?":
            $ driver_route = "we"
            jump ride_we
        "Anyone would say the same thing.":
            $ driver_route = "humble"
            jump ride_humble
        "I hate assholes as much as the next guy.":
            $ driver_route = "assholes"
            jump ride_assholes

label ride_thanks:
    dr "You're welcome. At the academy there are always people like that. Guys who don't care who they have to hurt to achieve their goal."
    mc "Oh wow. Is it really that cutthroat?"
    dr "There's a lot of hurt people who believe the academy will heal them."
    dr "In a lot of ways it can. Only if you accept it, for better and worse."
    mc "Kind of like a toxic marriage."
    dr "Exactly like a toxic marriage."
    dr "Have you been accepted into the academy yet?"
    mc "No. I'm taking the exam in the morning."
    dr "Good luck. I hear you want to be mindful of how much flavor you can create in such a short amount of time."
    mc "Do you drive a lot of students?"
    dr "Yeah. Move-in is my favorite part of the school year. Everyone is so cheerful and fresh."
    mc "And by week two, half of them are crying into their dorm pillows."
    dr "Exactly."
    dr "Once I drop you off, tell your sister that this makes us even."
    call ride_sister_reveal
    dr "I was only supposed to get you here, and now I've given you some leverage for the exam. I could lose my job for this."
    mc "They'd fire a driver for giving advice?"
    dr "Haha. She told you nothing."
    dr "Pass the exam, and then we can keep talking about your sister."
    $ bump("respect", 1)
    jump dropoff

label ride_we:
    dr "Um, yeah. {i}We.{/i}"
    dr "Did your sister not tell you anything?"
    call ride_sister_reveal
    mc "And you know so much because...?"
    dr "We were in the same year."
    mc "YOU WENT TO THE ACADEMY?"
    dr "Me and the academy go hand in hand."
    mc "Can you give me any advice?"
    dr "Do you want me to lose my job?"
    dr "I won't be an ass today. Time isn't on your side."
    dr "Flavor is."
    $ bump("respect", 1)
    jump dropoff

label ride_humble:
    dr "Give yourself a little credit."
    dr "No one who has passed the exam was like anyone else."
    mc "How do I know if I'm different?"
    dr "You have to believe it first."
    jump dropoff

label ride_assholes:
    dr "HA! They're the worst."
    dr "You're just like your sister."
    call ride_sister_reveal
    mc "How do you know so much?"
    dr "If you're so much like your sister, then we can talk more after you pass this exam."
    dr "It's the first step to proving you can hold up your name."
    jump dropoff

label ride_sister_reveal:
    mc "You know my sister?"
    dr "Everyone here knows the princess and her golden tongue."
    think "Of course they do. She probably gave the city its name while she was at it."
    mc "She's always kept her academy experience secret because she didn't want me to feel too pressured."
    mc "If that's just a taste, maybe I should keep our relationship a secret."
    dr "At least until you can handle the power that comes with being her sister."
    if driver_route == "assholes":
        mc "No pressure there..."
        dr "It's the truth."
    return

label dropoff:
    stop music fadeout 2.0
    scene bg campus with longdissolve
    play music "audio/campus_day.ogg" fadein 2.0
    dr "Looks like we're here."
    mc "That was fast. Thank you!"
    think "Weirdest pep talk I've ever gotten."
    play sound "audio/sfx/engine.ogg"
    "Then a familiar rumble rolls into the lot."
    mc "Of course. The asshole's here too."
    "The same flashy car screeches into the lot. A guy steps out, sunglasses and confidence like armor."
    show zion neutral at right with dissolve
    "He stares. Silent smirk."
    think "God. Even his silence has ego."

    menu:
        "Head to the dorm.":
            jump zion_head_to_dorm
        "Are you just gonna stare?":
            jump zion_stare
        "Nice ride. Compensating for something?":
            jump zion_compensating

label zion_head_to_dorm:
    "I grab my bags and turn toward the dorms."
    z "Need some help?"
    mc "Nah."
    "He shrugs and walks away."
    hide zion with dissolve
    think "Didn't even get his name. Good."
    jump dorm

label zion_stare:
    think "Of course. The loudest one in the parking lot. Figures he'd end up here too."
    z happy "You lost, or just casing the place?"
    mc "Neither. Trying to figure out who'd be dumb enough to drive like that on move-in day."
    z annoyed "Bold of you to talk trash before you even unpack. You always this mouthy, or is it first-day nerves?"
    mc "Only when people almost run me over."
    z neutral "{i}Almost.{/i} Key word. You're fine. Not even a scratch."
    think "God, he's smug. The kind of smug that makes you want to argue just to wipe the grin off his face."
    mc "So this is your way of welcoming new students? Speed, scare, sarcasm?"
    z happy "Nah, that's just me being efficient. Why drag out introductions when we can start with honesty?"
    mc "Honesty? Fine. You're a menace with questionable taste in music."
    z annoyed "And you're a headache I'll probably see too often."
    "A beat of silence hangs. Charged. Heavier than it should be."
    show zion flash at right
    with goldflash
    "His eyes catch the light. Gold flashes, quick enough to doubt it happened."
    think "What was that? A trick of the sun... right?"
    show zion neutral at right
    z happy "Anyway, enjoy the dorms, newbie. Don't trip over your expectations."
    mc "Wouldn't dream of it."
    hide zion with dissolve
    "He walks away, careless swagger hiding something knotted and unsure."
    "I tell myself it's annoyance crawling under my skin. Not interest."
    $ bump("love_zion", 1)
    jump dorm

label zion_compensating:
    z annoyed "Nothing for me to compensate for."
    z happy "I can show you, if you'd like."
    mc "In your dreams."
    z "Then I better get some sleep, huh?"
    mc "Is this how you talk to everyone you meet for the first time?"
    z annoyed "I could ask you the same thing."
    mc "I was just curious if it was confidence or delusion."
    z happy "Whichever keeps me interesting."
    hide zion with dissolve
    $ bump("love_zion", 1)
    $ bump("popularity", 1)
    jump dorm

label dorm:
    scene bg hallway with longdissolve
    mc "Home sweet home."
    think "At least there's time for myself."
    think "I'm gonna unpack and freshen up. I wanna hit the ground running and meet my neighbors."
    stop music fadeout 1.5
    jump chapter_two
