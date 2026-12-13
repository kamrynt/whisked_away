## Character presets (the closet) and the tutorial dish picker.

default mc_look = "cozy"

init -3 python:
    WA_LOOK_ORDER = ["chef", "cozy", "nightout", "glam"]
    WA_LOOKS = {
        "chef": dict(name="Chef Whites", desc="Crisp, buttoned and serious.", perk="+1 Respect", stat="respect",
                     react="Chef whites on day one? Somebody came to work."),
        "cozy": dict(name="Cozy Hoodie", desc="Comfort first. Flour-proof.", perk="+1 Sister bond", stat="bond_sister",
                     react="Is that MY hoodie? ...Keep it. It looks better on you anyway."),
        "nightout": dict(name="Night Out", desc="Dark jacket, gold buttons. Main character energy.", perk="+1 Popularity", stat="popularity",
                         react="Oh, we're dressing for the academy AND the after party. I see you."),
        "glam": dict(name="Soft Glam", desc="Warm, flowy and a little extra.", perk="+1 Popularity", stat="popularity",
                     react="Look at you, glowing. Don't get sauce on that."),
    }

    WA_TUTORIAL_DISHES = {
        "quesadilla": dict(name="Chicken Fajita Quesadilla", img="props/kam/quesadilla_plate.png", open=True,
                           line="Fajitas? Bold. Spicy. A little chaotic, just my type.", sold_out=""),
        "boil": dict(name="Seafood Boil", img="props/dish/dish_boil.png", open=True,
                     line="You know I don't play about seafood boil. A little messy, but the potential is limitless.",
                     sold_out="...But the market was out of shrimp this morning. Pick again."),
        "ramen": dict(name="Ramen", img="props/dish/dish_ramen.png", open=True,
                      line="Excellent test of skill. It may not be great in a timed scenario.",
                      sold_out="...And the pork belly needs hours we don't have. Pick again."),
        "alfredo": dict(name="Chicken Alfredo", img="props/dish/dish_alfredo.png", open=True,
                        line="Comfort food. Soft spot for this one.",
                        sold_out="...Except somebody used all the heavy cream. Pick again."),
    }
    WA_DISH_ORDER = ["quesadilla", "boil", "ramen", "alfredo"]

style wa_pick_button is button:
    background Frame(Solid("#2a1810ee"), 0, 0)
    hover_background Frame(Solid("#4a2a18f2"), 0, 0)
    padding (24, 24)
    xsize 400
    ysize 680

screen closet():
    modal True
    add Transform("bg/kitchen.jpg", blur=24, matrixcolor=BrightnessMatrix(-0.3))
    vbox:
        xalign 0.5 ypos 60
        spacing 6
        text "The Closet" style "wa_card_title"
        text "First impressions matter. What are you wearing today?" style "wa_card_body"
    hbox:
        xalign 0.5 ypos 250
        spacing 40
        for key in WA_LOOK_ORDER:
            $ look = WA_LOOKS[key]
            button:
                style "wa_pick_button"
                action Return(key)
                vbox:
                    spacing 10
                    xalign 0.5
                    add Transform("props/prep/outfit_%s.png" % key, fit="contain", xysize=(300, 440)) xalign 0.5
                    text look["name"] style "wa_card_name" xalign 0.5 size 40
                    text look["desc"] style "wa_card_body" size 26
                    text look["perk"] style "wa_card_controls" size 24

screen dish_picker():
    modal True
    add Transform("bg/kitchen.jpg", blur=18, matrixcolor=BrightnessMatrix(-0.3))
    vbox:
        xalign 0.5 ypos 70
        spacing 6
        text "What are we cooking?" style "wa_card_title"
        text "Pick the dish you'll practice for the entrance exam." style "wa_card_body"
    hbox:
        xalign 0.5 ypos 260
        spacing 40
        for key in WA_DISH_ORDER:
            $ dish = WA_TUTORIAL_DISHES[key]
            button:
                style "wa_pick_button"
                ysize 470
                action Return(key)
                vbox:
                    spacing 14
                    xalign 0.5
                    fixed:
                        xysize (352, 300)
                        add "props/plate.png" xalign 0.5 yalign 0.5 zoom 0.4
                        add Transform(dish["img"], fit="contain", xysize=(300, 260)) xalign 0.5 yalign 0.5
                    text dish["name"] style "wa_card_name" xalign 0.5 text_align 0.5 size 36
                    if dish["open"]:
                        text "In stock" style "wa_card_controls" size 26
                    else:
                        text "Out of stock today" style "wa_card_controls" color "#ff8a7a" size 26
