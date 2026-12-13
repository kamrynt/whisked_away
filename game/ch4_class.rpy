## Chapter Four: first day of class and the seafood boil.

label chapter_four:
    call chapter("Chapter Four", "First Day")
    scene bg hallway with longdissolve
    play music "audio/campus_day.ogg" fadein 2.0
    "First day of class. Uniform pressed. Badge pinned."
    "Well. Almost pressed."

    menu:
        "Take extra time to get ready.":
            jump extra_time
        "Head straight to class.":
            jump first_day_of_class

label extra_time:
    "I take the extra twenty minutes. Edges laid. Fit checked. Badge polished until it catches the light."
    think "Damn. We look good."
    $ bump("popularity", 1)
    scene bg academy_kitchen with longdissolve
    "Class is in the academy kitchen. And class has two cuties in it."
    show stranger neutral at left with dissolve
    "One is tall, quiet, leaning on a station like he owns the building. He nods at me and says nothing."
    show zion neutral at right with dissolve
    "The other is the menace from the parking lot."
    "Everyone notices how good I look. Including him."
    z happy "Well, well. The headache passed."
    z "You clean up nice, newbie."

    menu:
        "Reject Zion.":
            mc "And you still drive like a menace. Excuse me."
            z annoyed "Ouch. Okay. I respect it."
            "He grins anyway. The guy can't take a hint, but he can take a loss."
            $ bump("popularity", 1)
        "Flirt back.":
            mc "You noticed? I thought you only looked at your own reflection."
            z happy "Only when there's nothing better to look at."
            z "There's something better to look at today."
            $ bump("love_zion", 2)
    hide stranger with dissolve
    jump professor_reveal

label first_day_of_class:
    "No time for extras. I'm out the door."
    scene bg academy_kitchen with longdissolve
    "I slide into the last open station just as the bell rings."
    play sound "audio/sfx/bell.ogg"
    jump professor_reveal

label professor_reveal:
    hide zion
    "The professor walks in."
    "I know that walk. I know that voice."
    show professor neutral at center with dissolve
    prof "Morning, first years. Welcome to Foundations of Flavor."
    think "...The taxi driver."
    think "The professor is the taxi driver. What kind of sick joke is this?"
    if driver_route == "we":
        prof "Some of you already know me. Me and the academy go hand in hand."
        "He looks straight at me when he says it."
    elif driver_route == "thanks":
        prof stern "Some of you have already gotten free advice from me. Don't get used to it."
        "He looks straight at me when he says it."
    elif driver_route == "assholes":
        prof "And some of you have opinions about the city's drivers. We'll see if you cook as loud as you talk."
    else:
        prof happy "And some of you are humble. Good. Humble keeps you alive in here."
    show professor neutral at left with move
    show zion neutral at right with dissolve
    prof "This is my teaching assistant, Zion. He'll be watching your stations. Closely."
    z happy "Very closely."
    "The cocky teacher's assistant. Of course."
    hide zion with dissolve
    jump first_cook

label first_cook:
    stop music fadeout 1.0
    play music "audio/exam_tension.ogg" fadein 1.0
    prof "First cook of the year. Seafood boil. Pairs."
    prof "You'll be graded on flavor, timing, and whether I want a second bowl."
    hide professor with dissolve
    show angie neutral at left with easeinleft
    "My partner is Angie. Thirty, poised, headwrap and a smile like a fireplace."
    ang happy "Don't you worry, baby. We gonna make this pot sing."
    ang neutral "I promised my family I'd graduate and open my own place. I'm not losing to a boil on day one."
    "Across the aisle, Bryson's station is perfect. Of course it is."
    "His pot is at the exact right simmer, and nobody is watching it."

    menu:
        think "Bryson's burner knob is right there..."
        "Crank up Bryson's flame. Nobody's looking.":
            jump sabotage
        "Focus on our own pot.":
            ang stern "Mm-hm. Eyes on your own pot. That's my girl."
            $ bump("respect", 1)
            jump boil_cook

label sabotage:
    $ sabotaged = True
    "I reach over and twist. Just a little. Okay, a lot."
    show zion neutral at right with dissolve
    z annoyed "You thought I was just gonna let you cheat?"
    think "Where did he come from?!"

    menu:
        "Kiss him.":
            "I don't think. I just grab his collar and kiss him."
            with goldflash
            show zion flash at right
            "His eyes flare gold. Bright, real gold this time. The pots on every burner rattle like the ground just shifted under us."
            show zion neutral at right
            z "...That's not gonna work on me."
            z happy "...It's gonna work on me a little."
            z "Fix his burner. I didn't see anything."
            $ zion_kissed = True
            $ bump("love_zion", 3)
            $ bump("popularity", 1)
            if met_destiny:
                "Somewhere behind me, someone gasps. By lunch, the whole floor will know."
                $ bump("love_destiny", -1)
        "Make something up.":
            mc "I was... checking his flame for him. As a friend."
            z "Uh huh. As a friend."
            z annoyed "Fix it. And don't let me catch you again, newbie."
            "He walks off. He definitely tells the professor."
            $ bump("respect", -1)
            $ bump("love_zion", 1)
    hide zion with dissolve
    "I turn Bryson's burner back down. Mostly."
    jump boil_cook

label boil_cook:
    call minigame_knife([wa_shrimp(), wa_corn()], seconds=9.0, title="Prep the Boil")
    $ _k = _return
    call minigame_season([
        ("Season the Boil", ["Old Bay", "Cajun", "Garlic", "Lemon", "Butter", "Cayenne", "Paprika", "Salt"], 1),
    ], bowl_fill="props/dish/shrimp_raw.png", title="Seasoning Sync")
    $ _s = _return
    call minigame_heat([
        ("Bring It to a Boil", "props/dish/pot_raw.png", "props/dish/pot_cooked.png"),
    ], zone=0.22, wander=0.75, need=7.0, limit=16.0, title="Heat Control")
    $ _h = _return
    $ first_cook_score = int(min(100, (_k + _s + _h) / 3.0 + 6 + (6 if sabotaged else 0)))
    "Angie tastes it first. She closes her eyes."
    show angie happy at left with dissolve
    ang "Mm. Mm-hm. That's somebody's grandmama in there."
    hide angie with dissolve
    show professor neutral at center with dissolve
    "The professor takes a bowl."
    if first_cook_score >= 55:
        $ _comment = "...Can I get a second bowl?"
    else:
        $ _comment = "You were in a hurry to get somewhere. Flavor wasn't it."
    window hide
    call screen minigame_result("props/dish/dish_boil.png", first_cook_score, _comment, judge="Professor")
    if first_cook_score >= 55:
        jump first_cook_pass
    jump first_cook_fail

label first_cook_pass:
    stop music fadeout 1.0
    play sound "audio/sfx/fanfare.ogg"
    $ badges += 1
    show screen badge_toast("First Cook: Seafood Boil") with flash
    pause 2.0
    hide screen badge_toast with dissolve
    $ bump("respect", 2)
    show professor happy at center
    prof "Not bad, [player_name]."
    if sabotaged:
        "Bryson's boil comes out scorched. He looks at his burner, then at me, for a long time."
        hide professor with dissolve
        show bryson angry at right with easeinright
        br "Precision doesn't lie. Somebody touched my flame."
        think "...He knows."
    else:
        hide professor with dissolve
        show bryson smug at right with easeinright
        "Bryson nods at me from across the aisle. Rival to rival."
    jump epilogue

label first_cook_fail:
    stop music fadeout 1.0
    play sound "audio/sfx/sting_bad.ogg"
    $ strikes += 1
    $ bump("respect", -1)
    show professor stern at center
    prof "That's a strike, [player_name]."
    prof "Three strikes and you're out of my academy. I don't care whose sister you are."
    think "He said it quietly. Only I heard the last part."
    jump epilogue
