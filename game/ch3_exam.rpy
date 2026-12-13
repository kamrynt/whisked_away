## Chapter Three: exam day at Wicker Academy.

default prepped = False
default exam_attempts = 0

init python:
    WA_DISHES = {
        "quesadilla": dict(name="Chicken Fajita Quesadilla", plate="props/kam/quesadilla_plate.png", bonus=8,
                           knife=lambda: [wa_onion(), wa_pepper(), wa_chicken()], seconds=10.0,
                           season=[("Season the Vegetables", ["Olive Oil", "Salt", "Pepper", "Garlic", "Onion Powder", "Chili Flakes", "MSG"], 2),
                                   ("Season the Chicken", ["Olive Oil", "Salt", "Pepper", "Garlic", "Onion Powder", "Chili", "Lime Juice", "Herbs", "MSG", "Paprika", "Brown Sugar", "Cayenne"], 1.5)],
                           fill="props/kam/chicken_cubes.png",
                           heat=[("Toast the Tortilla", "props/prep/tortilla_raw.png", "props/prep/tortilla_golden.png"),
                                 ("Cook the Chicken", "props/kam/chicken_cubes.png", "props/kam/chicken_cooked.png")],
                           zone=0.24, wander=0.6, need=6.5, limit=16.0),
        "grits": dict(name="Homestyle Shrimp and Grits", plate="props/dish/grits_plate.png", bonus=4,
                      knife=lambda: [wa_onion(), wa_pepper(), wa_shrimp()], seconds=9.5,
                      season=[("Season the Shrimp", ["Olive Oil", "Salt", "Pepper", "Garlic", "Paprika", "Cayenne", "Lemon"], 1.5),
                              ("Finish the Grits", ["Butter", "Salt", "Cheddar", "Cream", "Pepper", "Chives"], 1.5)],
                      fill="props/dish/shrimp_raw.png",
                      heat=[("Simmer the Grits", "props/dish/grits_raw.png", "props/dish/grits_cooked.png"),
                            ("Sear the Shrimp", "props/dish/shrimp_raw.png", "props/dish/shrimp.png")],
                      zone=0.22, wander=0.7, need=6.5, limit=16.0),
        "wellington": dict(name="Beef Wellington", plate="props/dish/wellington_plate.png", bonus=0,
                           knife=lambda: [wa_onion(), wa_beef(), wa_mushroom()], seconds=8.0,
                           season=[("Season the Beef", ["Salt", "Pepper", "Olive Oil", "Garlic", "Thyme", "Mustard", "Salt"], 1),
                                   ("Mushroom Duxelles", ["Butter", "Shallot", "Garlic", "Thyme", "Salt", "Pepper", "Sherry", "Cream", "Salt", "Pepper"], 1)],
                           fill="props/dish/mushrooms.png",
                           heat=[("Sear the Beef", "props/dish/beef_raw.png", "props/dish/beef_seared.png"),
                                 ("Bake the Pastry", "props/dish/wellington_raw.png", "props/dish/wellington_baked.png")],
                           zone=0.18, wander=0.85, need=7.0, limit=15.0),
    }

label chapter_three:
    call chapter("Chapter Three", "Exam Day")
    if late:
        jump exam_late
    jump exam_on_time

label exam_late:
    scene bg hallway with dissolve
    play sound "audio/sfx/phone.ogg"
    "My phone is buzzing. Loudly. Repeatedly."
    think "Why is the sun so bright... why is it so {i}bright?{/i}"
    with vpunch
    think "THE EXAM."
    "I don't remember getting dressed. I don't remember the stairs. I just remember running."
    scene bg classroom with longdissolve
    play music "audio/exam_tension.ogg" fadein 1.0
    "Every station is already full. Every head turns when the door slams behind me."
    chef "How nice of you to join us."
    chef "Latecomers don't choose. You'll be making the dish nobody wants."
    chef "Beef Wellington. Clock's already running."
    think "Destiny literally told me she's never made this successfully. Ever."
    $ bump("respect", -1)
    $ exam_dish = "wellington"
    jump exam_cook

label exam_on_time:
    scene bg classroom with longdissolve
    play music "audio/exam_tension.ogg" fadein 1.0
    "Wicker Academy. The most cutthroat culinary school in the nation."
    "Thirty stations. Thirty hopefuls. One head chef pacing between us like a shark that went to culinary school."
    if prepped:
        "At the station next to mine: Bryson, from the dorm kitchen. He winks."
    else:
        "At the station next to mine, a guy in crisp chef whites with long locs is already sharpening his knife. He doesn't even look at the blade."
    chef "You have one hour. Cook something that tells me who you are."
    chef "Or cook something that tells me you don't belong here. Either way, I'll know."

    menu:
        think "Decide what to cook."
        "Chicken fajita quesadilla, the dish I practiced with my sister.":
            $ exam_dish = "quesadilla"
            think "Something true to me. Something I understand."
            $ bump("bond_sister", 1)
        "Homestyle shrimp and grits, like Destiny said." if met_destiny:
            $ exam_dish = "grits"
            think "A dish with the right feel. Thanks, Destiny."
            $ bump("love_destiny", 1)
        "Beef Wellington. Go big or go home.":
            $ exam_dish = "wellington"
            think "If I'm gonna be a legend, I might as well start now."
            $ bump("popularity", 1)
    jump exam_cook

label exam_cook:
    $ exam_attempts += 1
    $ _d = WA_DISHES[exam_dish]
    $ _dish_name = _d["name"]
    "[_dish_name]. Let's go."
    call minigame_knife(_d["knife"](), seconds=_d["seconds"], title="Exam: Knife Skills")
    $ _k = _return
    call minigame_season(_d["season"], bowl_fill=_d["fill"], title="Exam: Seasoning Sync")
    $ _s = _return
    call minigame_heat(_d["heat"], zone=_d["zone"], wander=_d["wander"], need=_d["need"], limit=_d["limit"], title="Exam: Heat Control")
    $ _h = _return
    $ exam_score = int(min(100, (_k + _s + _h) / 3.0 + _d["bonus"] + (5 if prepped else 0) - (5 if late else 0)))
    play music "audio/exam_tension.ogg" fadein 0.5
    "The head chef stops at my station. Takes one bite."
    "Chews. Forever."
    if exam_score >= 55:
        $ _comment = "Maybe you do have some potential."
    else:
        $ _comment = "I have never, ever, ever, ever believed in someone as little as I do you."
    window hide
    call screen minigame_result(_d["plate"], exam_score, _comment, judge="Head Chef")
    if exam_score >= 55:
        jump exam_pass
    jump exam_fail

label exam_fail:
    stop music fadeout 1.0
    play sound "audio/sfx/sting_bad.ogg"
    scene bg black with longdissolve
    if exam_attempts >= 2:
        jump bad_ending_failout
    $ strikes += 1
    "I failed."
    "I call my sister from the steps outside. I can hear how disappointed she is before she even says anything."
    phone "...Okay."
    phone "Okay. Give me an hour."
    "She calls in connections. Somebody owes the princess a favor, apparently."
    "I get one more try. Tomorrow at dawn. No second chances after that."
    if exam_dish == "wellington":
        menu:
            think "Do I try the Wellington again?"
            "Go back to the quesadilla. The dish I know.":
                $ exam_dish = "quesadilla"
            "Run it back. I'm not scared of a pastry.":
                pass
    $ late = False
    scene bg classroom with longdissolve
    play music "audio/exam_tension.ogg" fadein 1.0
    chef "Back again. Your sister must really love you."
    chef "Don't make her regret it."
    jump exam_cook

label exam_pass:
    stop music fadeout 1.5
    play sound "audio/sfx/fanfare.ogg"
    $ badges += 1
    show screen badge_toast("Entrance Exam: Passed") with flash
    pause 2.0
    hide screen badge_toast with dissolve
    scene bg campus with longdissolve
    play music "audio/campus_day.ogg" fadein 2.0
    "I passed."
    "I actually passed."
    if exam_score >= 85:
        "Bryson walks past me on the way out. He doesn't say anything. He doesn't have to. His face says plenty."
        $ bump("popularity", 1)
    think "Okay. Who do I call first?"

    menu:
        "Call JT." if met_jt:
            jump call_jt
        "Call Destiny." if met_destiny:
            jump call_destiny
        "Call my sister.":
            jump call_sister

label call_sister:
    play sound "audio/sfx/phone.ogg"
    pause 1.0
    phone "Well??"
    mc "I PASSED!"
    phone "I KNEW IT. I never doubted you for one second."
    mc "You doubted me a little."
    phone "I doubted you a {i}normal{/i} amount. Now go celebrate. Somebody on that campus deserves to see you happy."
    $ bump("bond_sister", 2)
    jump chapter_four

label call_jt:
    play sound "audio/sfx/phone.ogg"
    pause 1.0
    show jt surprised at right with easeinright
    jt "TELL ME YOU PASSED."
    mc "I passed!"
    jt happy "AHHHHH! I said we were blacking out and I meant it!"
    scene bg campus_night with longdissolve
    "JT keeps that promise. A little too well."
    "By midnight we're sitting on the courtyard fountain, and the jokes have gotten quieter."
    show jt neutral at right
    jt "Can I tell you something? My family name opens every door on this campus."
    jt sad "And every single one of those doors expects me to be somebody I'm not."
    jt "I'm always the black sheep. Even when I win."
    "The gold rings around their neck give off the faintest glow. I don't think they notice."

    menu:
        think "What do I say?"
        "\"Then I'm your ride or die. Family name or not.\"":
            $ bump("bond_jt", 2)
            jt happy "...Okay, don't make me cry on a fountain. That's so corny. I love you."
        "\"Can't you use those doors to get ahead, though?\"":
            $ bump("bond_jt", -1)
            jt sad "Wow. Yeah. I guess I could."
            "They laugh, but it doesn't reach their eyes."
        "\"Maybe you should worry less about them and more about you.\"":
            $ bump("bond_jt", 1)
            jt happy "Taking care of what I love first. Starting with me. Yeah. Yeah, okay."

    play sound "audio/sfx/phone.ogg"
    if met_destiny:
        "My phone buzzes. Destiny."
        de "Heard a rumor somebody passed today. Come see me, cub."
        $ bump("love_destiny", 1)
    jump chapter_four

label call_destiny:
    play sound "audio/sfx/phone.ogg"
    pause 1.0
    de "Hello?"
    mc "Guess who has a badge now."
    de "No way! Cub! Congrats!"
    de "Okay, so... I'm going strawberry picking at the campus farm tomorrow afternoon. Come with me?"
    de "Full disclosure: I'm doing this thing called rejection therapy. I ask for stuff I want, and people get to say no."
    de "So you can say no. It's literally good for me."

    menu:
        think "Strawberry picking with Destiny..."
        "\"I'd love to.\"":
            $ bump("love_destiny", 2)
            de surprised "...Oh. Okay. Wow. That's not how rejection therapy is supposed to go."
            de happy "I'm not complaining."
            scene bg strawberry_field with longdissolve
            show destiny neutral at right with dissolve
            "The farm smells like sun and dirt and sugar. Destiny eats more strawberries than she picks."
            de "Dare me to do something."
            mc "I dare you to ask the farm manager if we can take a whole crate."
            show destiny glow at right
            "She marches over. Her silver marks flicker the whole way there."
            "She comes back with a crate."
            de happy "Rejection therapy is not working. I keep winning."
            $ bump("love_destiny", 1)
        "\"Sorry, I can't.\"":
            $ destiny_rejected = True
            de happy "See? That wasn't so bad. For me, I mean."
            de sad "...It was a little bad. Thank you for doing that."
            "Her voice sounds steadier than it did a second ago."
            $ bump("love_destiny", 1)
    jump chapter_four
