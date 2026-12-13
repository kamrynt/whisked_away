## Prologue: your sister's restaurant kitchen, and the tutorial cook.

screen name_entry(prompt=""):
    modal True
    add Transform("bg/kitchen.jpg", blur=24, matrixcolor=BrightnessMatrix(-0.25))
    frame:
        style "wa_card"
        xalign 0.5 yalign 0.45
        xsize 1000
        vbox:
            spacing 30
            text "Before the day begins..." style "wa_card_title"
            text "What's your name, chef?" style "wa_card_body"
            frame:
                background Frame(Solid("#fff1de"), 0, 0)
                xalign 0.5 xsize 640
                padding (24, 16)
                input id "name_input" default "" length 16 allow "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz '-" font "fonts/Fredoka.ttf" size 52 color "#3b2417" xalign 0.5
            text "Type your name and press Enter. Leave it blank to stay \"Rookie.\"" style "wa_card_controls"

transform blurred:
    blur 30

label prologue:
    scene bg kitchen at blurred
    with Dissolve(1.5)
    play music "audio/starting-music.mp3" fadein 2.0
    "A summer morning. Somewhere outside, people are bustling and birds won't stop gossiping."
    "A bell rings. The chatter swells."
    "Everything feels right. I'm in my zone."
    window hide
    if _wa_autotest:
        $ player_name = "tester"
    else:
        $ player_name = (renpy.input("What's your name, chef?", screen="name_entry", length=16) or "").strip() or "Rookie"
    $ player_name = player_name[:1].upper() + player_name[1:]
    if _wa_autotest:
        $ mc_look = renpy.random.choice(list(WA_LOOKS.keys()))
    else:
        $ mc_look = renpy.call_screen("closet")
    $ bump(WA_LOOKS[mc_look]["stat"], 1)
    $ quick_menu = True
    play sound "audio/sfx/thwack.ogg"
    scene bg kitchen
    with vpunch
    show expression Text("THWACK!", font="fonts/Fredoka.ttf", size=170, bold=True, color="#ffb347", outlines=[(8, "#3b2417", 0, 0)]) as thwack at truecenter
    with flash
    pause 0.6
    hide thwack
    think "What the—"
    show sister happy at right
    with Dissolve(0.5)
    "My sister. Joyful as ever. My best friend."
    $ _react = WA_LOOKS[mc_look]["react"]
    s "[_react]"
    s "Come on, Rookie, let's get a move on."
    s "Instead of dazing off into space and catching flying ladles, let's get our head in the game."
    think "I'm so nervous about this exam. The day I've been waiting for has finally arrived."
    mc "I'm so scared."
    s teasing "{i}Anxious.{/i}"
    s neutral "You're nervous about the unknown. You don't even know what it actually is that you're afraid of."
    mc "I guess you're right."
    s teasing "I've never been wrong."
    mc "I'm recalling a time when you were so convinced you should store hot sauce in the pantry."
    s happy "I don't give a fuck what the bottle says. I'm not having cold hot sauce."
    s neutral "Jokes aside, you got this..."
    s "Your journey is just beginning, and I'm gonna do everything in my power to see you flourish."

    menu:
        s "How do you feel about the test?"
        "I was born ready.":
            $ bump("bond_sister", 1)
            jump confident_true
        "I need more time.":
            jump confident_false
        "How exactly are you gonna help?":
            $ bump("bond_sister", 1)
            jump lore

label confident_true:
    s happy "That's the spirit."
    s "Don't you know who you're talking to? I'm not new to this, I'm true to this."
    "She laughs."
    think "She blossomed from a single rose into a whole bush full of them, but she's never told me everything. I never could get her to tell me why."
    call sister_album
    s "Let's start simple."
    jump tutorial

label confident_false:
    s concerned "All good. Take a second to gather yourself and come see me when you're ready."
    s "Don't take too long, though."
    hide sister with dissolve
    scene bg bathroom with longdissolve
    think "It's a little shocking that I'm feeling so nervous. Maybe that's how I've always been."
    think "Scared to fail."
    "I duck into the restaurant bathroom to give myself a pep talk."
    "Then I see it. A picture of me and my sister in front of the academy, on her first day."
    scene bg photo with longdissolve
    think "We were so little."
    pause 1.0
    "I leave the bathroom feeling ready to keep going."
    scene bg kitchen with longdissolve
    show sister happy at right with dissolve
    mc "What are we working on first?"
    s teasing "Took you long enough. Let's get this show on the road. The exam isn't gonna prep itself."
    $ bump("bond_sister", 1)
    jump tutorial

label lore:
    s "Don't you know who you're talking to? I'm not new to this, I'm true to this."
    "She laughs."
    think "She blossomed from a single rose into a whole bush full of them, but she's never told me everything. I never could get her to tell me why."
    call sister_album
    s happy "I remember my days at the academy like it was yesterday."
    mc "Hasn't it been almost four years?"
    s "Yeah, yeah. Four years ago changed my whole life."
    s neutral "The academy is going to unlock your untapped potential. The first thing you need to do is pass."
    s "So I'm going to make sure you pass by practicing a dish with you that you can use for the entrance exam."
    jump tutorial

label sister_album:
    "She pulls out her phone and opens her academy album."
    play sound "audio/sfx/shutter.ogg"
    "She had so much fun. She's surrounded by so many people."
    play sound "audio/sfx/shutter.ogg"
    "There's a picture of her in a trio."
    play sound "audio/sfx/shutter.ogg"
    "Some food pics."
    play sound "audio/sfx/shutter.ogg"
    "A picture of her with a dude."
    play sound "audio/sfx/shutter.ogg"
    "A picture of her graduating."
    think "Who's the guy? She scrolls past him way too fast."
    return

label tutorial:
    show sister happy at right
    s "First step is to relax and remember that you have been ready."
    s "We just gotta do a little studying so the exam is a walk in the park."
    s "First rule: clean kitchen, clean conscience. You won't have to do this at the academy, but we aren't at the academy yet, are we?"

    call minigame_steps("Kitchen Prep", "Every cook starts with a clean station. Wash the veggies and the chicken, sharpen the knife, and get everything where it belongs.", "Drag each item to its stations in order. The glowing outline shows where it goes next.", wa_kitchen_prep_steps())
    $ _prep = _return
    show sister happy at right
    if _prep >= 60:
        s "Nice. The Board of Health would actually eat here."
        s @ teasing "Barely."
    else:
        s @ concerned "The Board of Health just shut us down in my head. We'll work on it."
    s "Now pick what we're cooking. I'm getting hungry."

label tutorial_pick:
    window hide
    if _wa_autotest:
        $ _dish_pick = renpy.random.choice(["boil", "quesadilla", "ramen", "alfredo"])
    else:
        $ _dish_pick = renpy.call_screen("dish_picker")
    $ _pick = WA_TUTORIAL_DISHES[_dish_pick]
    $ _pick_line = _pick["line"]
    $ _pick_out = _pick["sold_out"]
    show sister happy at right
    s "[_pick_line]"
    if not _pick["open"]:
        s "[_pick_out]"
        if _wa_autotest:
            $ _dish_pick = "quesadilla"
        jump tutorial_pick
    s "Alright, let's dance."
    jump expression "tutorial_" + _dish_pick

label tutorial_quesadilla:
    s "Fajita quesadilla, from scratch. That means tortillas first. The backbone of greatness."
    call minigame_steps("Make Dough", "The backbone of greatness: tortillas. Add the dry ingredients, salt it, make a well, add water and oil, knead on the beat, then let it rest.", "Drag, tap, circle, and tap on the beat. Each step tells you what to do.", wa_make_dough_steps())
    $ _dough = _return
    show sister happy at right
    if _dough < 40:
        show expression Solid("#fffaf0") as flourpoof
        with Dissolve(0.15)
        hide flourpoof
        with Dissolve(0.8)
        s @ happy "Flour. Everywhere. You look like a powdered donut, Rookie."
    else:
        s "Look at that dough. Smooth. Elastic. You love to see it."

    s "While that rests, prep the fillings."
    call minigame_knife([wa_onion(), wa_pepper(), wa_chicken()], seconds=11.0, title="Knife Skills")
    $ _knife = _return
    show sister happy at right
    if _knife >= 70:
        s @ happy "Perfect cuts. Colonel who?"
    else:
        s @ teasing "Chunky. Rustic. We'll call it a style choice."

    s "Okay, now we season. Listen to the music and let your hands follow."
    call minigame_season([
        ("Season the Vegetables", ["Olive Oil", "Salt", "Pepper", "Garlic", "Onion Powder", "Chili Flakes", "MSG"], 2),
        ("Season the Chicken", ["Olive Oil", "Salt", "Pepper", "Garlic", "Onion Powder", "Chili", "Lime Juice", "Herbs", "MSG", "Paprika", "Brown Sugar", "Cayenne"], 2),
    ], bowl_fill="props/kam/chicken_cubes.png", title="Seasoning Sync")
    $ _season = _return
    show sister happy at right
    if _season >= 70:
        s @ happy "Okay, I see you listening to the ancestors!"
    else:
        s @ teasing "We flirt with heat. We don't double text like we had one too many martinis."

    s "Dough's rested. Roll it out."
    call minigame_steps("Roll Out Dough", "Stretch the dough into a tortilla. Up and down three times, then left and right three times. Stay on the rhythm for a perfect circle. Off beat and it gets lopsided.", "Swipe in the direction of the arrow, or use the arrow keys.", wa_roll_out_steps())
    $ _roll = _return

    show sister happy at right
    s "Stove on. Medium heat, Rookie. Don't go starting fires."
    call minigame_heat([
        ("Toast the Tortilla", "props/prep/tortilla_raw.png", "props/prep/tortilla_golden.png"),
        ("Cook the Chicken", "props/kam/chicken_cubes.png", "props/kam/chicken_cooked.png"),
        ("Cook the Veg", "props/kam/pepper_strips.png", "props/kam/veg_cooked.png"),
    ], zone=0.28, wander=0.45, need=6.0, limit=18.0, title="Heat Control")
    $ _heat = _return
    show sister happy at right
    if _heat >= 70:
        s "The sizzle of success. Sounds expensive."
    else:
        s @ teasing "Toss it like your problems. Gracefully. And maybe a little less on fire."

    s "Last part. This is where quesadillas become legends."
    call minigame_steps("Cheese Crust Perfection", "Layer the quesadilla, add the cheese, and seal it. Then watch the melt meter and flip at the golden line. Too early is soggy. Too late is burnt ego. Finish by cutting clean wedges.", "Drag, shake, then click or press Space to flip. Swipe across the middle to cut.", wa_cheese_crust_steps())
    $ _crust = _return

    $ tutorial_score = int((_prep + _dough + _knife + _season + _roll + _heat + _crust) / 7)
    if tutorial_score >= 85:
        $ _comment = "Mmm-mm-mm. The tortilla? Divine. The cheese? Criminally good. You did that."
        $ bump("bond_sister", 1)
    elif tutorial_score >= 60:
        $ _comment = "That's a real quesadilla. Clean it up a little and you're golden."
    elif tutorial_score >= 35:
        $ _comment = "It's edible. The exam won't be this nice, but we've got time."
    else:
        $ _comment = "...We'll call this one a learning experience."
    window hide
    call screen minigame_result("props/kam/quesadilla_plate.png", tutorial_score, _comment, judge="Sister")
    jump tutorial_send_off

label tutorial_send_off:
    show sister happy at right
    s happy "Reminds me of Mom. I'm so happy we did this together."
    s "Thanks for the meal. I think you're gonna do great."
    s "And your ride is here. It's time for you to head to campus. Don't forget me when you're too cool for school."
    show sister concerned
    mc "I'll miss you."
    show sister happy at right, bob
    s happy "I love you! I'll be here. Always."
    s "Now go. Make them remember your name."
    stop music fadeout 2.0
    scene bg black with longdissolve
    jump chapter_one
