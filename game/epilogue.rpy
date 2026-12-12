## Epilogue, endings, recap, and credits.

label epilogue:
    scene bg hallway_night with longdissolve
    play music "audio/hallway_muffled.ogg" fadein 3.0
    $ heard_music += 1
    "That night, the hallway is quiet."
    "Except it isn't. The afrobeats are back."
    "Same song as move-in day. Same warmth, like it's coming from inside the walls."
    if met_jt:
        "JT's door is dark. If they heard it, they'd be out here dancing."
    if met_destiny:
        "Destiny's door is cracked. I could swear I see a shimmer of silver, and then nothing. Like she was never there."
    think "Nobody else hears it. I'm sure of that now."
    think "So why do I?"
    play sound "audio/sfx/phone.ogg"
    pause 1.0
    phone "So? How was day one?"
    if strikes == 0:
        mc "I think I'm gonna be okay here."
    else:
        mc "Rough. But I'm still standing."
    mc "Hey. The driver who picked me up is my professor. He says this makes you even."
    "Silence on the line. Long enough that I check if the call dropped."
    phone "...He said that?"
    phone "Get some sleep, Rookie. I'll tell you everything. Soon."
    think "She's never told me everything. But for the first time, it sounds like she wants to."
    stop music fadeout 3.0
    scene bg black with longdissolve
    jump act_one_recap

label bad_ending_failout:
    scene bg classroom with longdissolve
    play music "audio/exam_tension.ogg" fadein 1.0 volume 0.5
    chef "Two tries. Two times I've tasted nothing."
    chef "Wicker Academy isn't for everyone. Go home."
    "The walk back to the dorm is the longest walk of my life."
    "I call my sister. She doesn't say {i}I told you so.{/i} She doesn't say anything at all for a while."
    phone "Come home. We'll cook. We'll figure out what's next."
    "Every challenge here was a test and a checkpoint. I didn't pass this one."
    "But I know exactly what I'd do differently."
    stop music fadeout 2.0
    window hide
    call screen ending_card("Bad Ending", "Fail Out of School", "Even in failure, the story's yours. Load a save, or start over and try another dish.")
    jump credits

label act_one_recap:
    window hide
    $ _closest = max([("Destiny", love_destiny if met_destiny else -99), ("Zion", love_zion), ("JT", bond_jt if met_jt else -99)], key=lambda x: x[1])
    call screen act_one_recap(_closest)
    jump credits

screen ending_card(kind, title, body):
    if _wa_autotest:
        timer 0.3 action Return(True)
    modal True
    add Solid("#1a0e08")
    add "props/glow.png" xalign 0.5 yalign 0.4 zoom 4.0 alpha 0.3
    vbox:
        xalign 0.5 yalign 0.45
        spacing 20
        text kind font "fonts/Fredoka.ttf" size 48 color "#ff8a7a" xalign 0.5 bold True
        text title font "fonts/Fredoka.ttf" size 110 color "#fff1de" xalign 0.5 bold True outlines [(6, "#3b2417", 0, 0)]
        text body style "wa_card_body" xmaximum 1200
        null height 30
        textbutton "Continue" style "wa_big_button" action Return(True) xalign 0.5

screen act_one_recap(closest):
    if _wa_autotest:
        timer 0.3 action Return(True)
    modal True
    add Solid("#1a0e08")
    add "props/glow.png" xalign 0.5 yalign 0.3 zoom 4.0 alpha 0.3
    vbox:
        xalign 0.5 ypos 70
        spacing 18
        text "End of Act One" font "fonts/Fredoka.ttf" size 110 color "#ffb347" xalign 0.5 bold True outlines [(6, "#3b2417", 0, 0)]
        text "[player_name]'s first week at Wicker Academy" style "wa_card_body"
        null height 20
        hbox:
            xalign 0.5
            spacing 80
            vbox:
                spacing 10
                text "Badges" font "fonts/Fredoka.ttf" size 36 color "#ffd36b" xalign 0.5
                text "[badges]" font "fonts/Fredoka.ttf" size 80 color "#fff1de" xalign 0.5 bold True
            vbox:
                spacing 10
                text "Strikes" font "fonts/Fredoka.ttf" size 36 color "#ff8a7a" xalign 0.5
                text "[strikes] / 3" font "fonts/Fredoka.ttf" size 80 color "#fff1de" xalign 0.5 bold True
            vbox:
                spacing 10
                text "Exam" font "fonts/Fredoka.ttf" size 36 color "#ffd36b" xalign 0.5
                text "[exam_score]" font "fonts/Fredoka.ttf" size 80 color "#fff1de" xalign 0.5 bold True
            vbox:
                spacing 10
                text "Popularity" font "fonts/Fredoka.ttf" size 36 color "#ffd36b" xalign 0.5
                text "[popularity]" font "fonts/Fredoka.ttf" size 80 color "#fff1de" xalign 0.5 bold True
        null height 10
        if closest[1] > 0:
            text "Closest bond: {color=#ffb347}[closest[0]]{/color}" style "wa_card_body" size 44
        frame:
            style "wa_card"
            xalign 0.5 xsize 1300
            vbox:
                spacing 12
                text "Coming in Act Two" font "fonts/Fredoka.ttf" size 40 color "#ffb347"
                text "Five core storylines and over 150 unique paths. Three good endings and two bad ones." style "wa_card_body" xalign 0.0 text_align 0.0
                text "Why does only [player_name] hear the music? What do Zion's gold eyes and Destiny's silver marks mean? And who was the guy in your sister's photos?" style "wa_card_body" xalign 0.0 text_align 0.0
        textbutton "Continue" style "wa_big_button" action Return(True) xalign 0.5

label credits:
    $ quick_menu = False
    scene bg black
    play music "audio/starting-music.mp3" fadein 2.0
    show screen credits_roll
    $ renpy.pause(1.0 if _wa_autotest else 16.0)
    hide screen credits_roll
    stop music fadeout 2.0
    $ quick_menu = True
    if _wa_autotest:
        $ print("AUTOTEST_DONE")
    return

screen credits_roll():
    add Transform("bg/classroom.jpg", matrixcolor=BrightnessMatrix(-0.45) * SaturationMatrix(0.6))
    vbox at credits_scroll:
        xalign 0.5
        spacing 18
        add "ui/logo_whisked.png" xalign 0.5 zoom 0.5
        add "ui/logo_away.png" xalign 0.5 zoom 0.5
        null height 40
        text "A romantic visual novel and cooking simulator" style "wa_card_body"
        null height 40
        text "Created, written, and designed by" style "wa_card_controls"
        text "Kamryn Tate" font "fonts/Fredoka.ttf" size 64 color "#fff1de" xalign 0.5 bold True
        null height 30
        text "Story, characters, art direction, minigame design" style "wa_card_controls"
        text "Kamryn Tate" style "wa_card_body"
        null height 30
        text "Web edition, minigame programming, original music and sound" style "wa_card_controls"
        text "Built with Ren'Py 8" style "wa_card_body"
        null height 30
        text "Thank you for playing." font "fonts/Fredoka.ttf" size 60 color "#ffb347" xalign 0.5 bold True

transform credits_scroll:
    ypos 1100
    linear 15.0 ypos -1300
