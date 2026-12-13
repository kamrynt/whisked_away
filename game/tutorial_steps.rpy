## Step lists for the Figma tutorial minigames. Each function returns a
## fresh list, because StepGame changes some values while it plays.

init -3 python:

    def wa_kitchen_prep_steps():
        return [
            dict(kind="drag", prompt="Get everything prepped",
                 hint="Drag each item to its first station, then to its second",
                 par=14.0,
                 targets=dict(
                     sink=dict(img=PREP + "sink.png", pos=(780, 450), size=(420, 300), label="Sink", verb="Rinsed!", puff="#bfe3ff"),
                     sharp=dict(img=PREP + "sharpener.png", pos=(780, 830), size=(340, 150), label="Sharpening Block", verb="Sharp!"),
                     colander=dict(img=PREP + "colander.png", pos=(1400, 300), size=(280, 190), label="Colander", verb="Drained!"),
                     board=dict(img="props/kam/board.png", pos=(1400, 580), size=(330, 206), label="Cutting Board", verb="Ready!"),
                     plate=dict(img="props/plate.png", pos=(1400, 850), size=(240, 240), label="Plate", verb="Plated!"),
                 ),
                 items=[
                     dict(name="Veggies: sink, then colander", img=PREP + "veggies.png", start=(270, 330), size=(220, 170), path=["sink", "colander"], dy=-20),
                     dict(name="Knife: sharpen, then board", img="props/kam/knife.png", start=(270, 600), size=(200, 196), path=["sharp", "board"], dy=-30),
                     dict(name="Chicken: sink, then plate", img="props/kam/chicken.png", start=(270, 860), size=(230, 155), path=["sink", "plate"], dy=-10),
                 ]),
        ]

    _BOWL = ("props/bowl.png", 960, 680, 600, 370)
    _BOWL_FRONT = [(PREP + "bowl_front.png", 960, 680, 600, 370)]

    def wa_make_dough_steps():
        flour = (PREP + "dough_flour.png", 960, 490, 420, 238)
        well = (PREP + "dough_well.png", 960, 490, 420, 238)
        shaggy = (PREP + "dough_shaggy.png", 960, 490, 420, 238)
        smooth = (PREP + "dough_smooth.png", 960, 490, 420, 238)
        bowl_t = dict(pos=(960, 600), size=(560, 340), verb="Plop!", puff="#ffffff")
        return [
            dict(kind="drag", prompt="Add the flour and baking powder", hint="Drag them into the bowl",
                 scene=[_BOWL], front=_BOWL_FRONT, layers=[], par=6.0,
                 targets=dict(bowl=bowl_t),
                 items=[
                     dict(name="Flour", img=PREP + "flour_bag.png", start=(500, 520), size=(190, 240), path=["bowl"], place=flour),
                     dict(name="Baking Powder", img=PREP + "bp_tin.png", start=(1420, 520), size=(150, 194), path=["bowl"], vanish=True),
                 ]),
            dict(kind="tap", prompt="Salt it", hint="Tap the salt twice. Just twice.",
                 scene=[_BOWL], front=_BOWL_FRONT, img=PREP + "salt_shaker.png", pos=(960, 320), size=(150, 240), need=2,
                 tap_text="Shake!", over_quip="Not a salt lick, Rookie.", par=3.0),
            dict(kind="circle", prompt="Make a well", hint="Hold and circle the flour until a crater forms",
                 scene=[_BOWL], front=_BOWL_FRONT, layers=[], center=(960, 490), img_a=flour[0], img_b=well[0], size=(420, 238),
                 ring=300, turns=2, par=6.0,
                 quip="Nice! Look at you summoning carbs like a pro."),
            dict(kind="drag", prompt="Add water and olive oil to the well", hint="Drag the jug and the bottle into the bowl",
                 scene=[_BOWL], front=_BOWL_FRONT, layers=[well], par=6.0,
                 targets=dict(bowl=dict(bowl_t, verb="Splash!", puff="#bfe3ff")),
                 items=[
                     dict(name="Water", img=PREP + "jug.png", start=(500, 520), size=(180, 220), path=["bowl"], vanish=True),
                     dict(name="Olive Oil", img="props/kam/oil.png", start=(1420, 520), size=(150, 204), path=["bowl"], place=shaggy),
                 ]),
            dict(kind="knead", prompt="Mix and knead", hint="Click, tap or press Space when the ring lands on the dough",
                 scene=[_BOWL], front=_BOWL_FRONT, layers=[], center=(960, 490), img_a=shaggy[0], img_b=smooth[0],
                 beats=8, period=0.72,
                 quip="Knead it, like it scalped all of the Maarteen concert tickets."),
            dict(kind="drag", prompt="Let it rest", hint="Drag the towel over the bowl",
                 scene=[_BOWL], front=_BOWL_FRONT, layers=[smooth], par=4.0,
                 targets=dict(bowl=dict(bowl_t, verb="Nap time.", puff=None)),
                 items=[
                     dict(name="Towel", img=PREP + "towel.png", start=(1420, 520), size=(300, 150), path=["bowl"],
                          place=(PREP + "towel.png", 960, 520, 580, 250)),
                 ],
                 quip="Let it nap. We all perform better after a little rest."),
        ]

    def wa_roll_out_steps():
        return [
            dict(kind="swipe", prompt="Roll out the tortilla", hint="Swipe in the arrow's direction, on the rhythm. Arrow keys work too.",
                 img=PREP + "tortilla_raw.png", center=(960, 580), tempo=0.8,
                 seq=["up", "down"] * 3 + ["left", "right"] * 3,
                 quip="Look at that form! You're giving me a run for my money."),
        ]

    _PAN_C = (900, 580)
    _SKILLET = (PREP + "skillet_top.png", 964, 580, 700, 571)

    def wa_cheese_crust_steps():
        cx, cy = _PAN_C
        tort = (PREP + "tortilla_raw.png", cx, cy, 470, 470)
        pan = dict(pos=_PAN_C, size=(470, 470))
        return [
            dict(kind="drag", prompt="Layer it: tortilla, chicken, veg", hint="Drag them into the pan in order",
                 scene=[_SKILLET], layers=[], ordered=True, par=8.0,
                 targets=dict(pan=dict(pan, verb="Sizzle!", puff="#ffffff")),
                 items=[
                     dict(name="Tortilla", img=PREP + "tortilla_raw.png", start=(260, 300), size=(190, 190), path=["pan"], place=tort),
                     dict(name="Chicken", img="props/kam/chicken_cooked.png", start=(260, 580), size=(140, 200), path=["pan"],
                          place=("props/kam/chicken_cooked.png", cx - 80, cy - 10, 220, 330)),
                     dict(name="Veg", img="props/kam/veg_cooked.png", start=(260, 860), size=(170, 190), path=["pan"],
                          place=("props/kam/veg_cooked.png", cx + 90, cy + 10, 260, 300)),
                 ]),
            dict(kind="sprinkle", prompt="Add the cheese", hint="Hold and shake back and forth over the pan",
                 scene=[_SKILLET], center=_PAN_C, radius=225, overlay=PREP + "cheese_layer.png", tool=PREP + "cheese_bag.png",
                 over=1.3, work=5200.0,
                 quip="Say when... nope, too late, I like it extra."),
            dict(kind="drag", prompt="Top it with the second tortilla", hint="Drag it onto the pan",
                 scene=[_SKILLET], par=3.0,
                 targets=dict(pan=dict(pan, verb="Sealed!", puff="#ffffff")),
                 items=[
                     dict(name="Tortilla", img=PREP + "tortilla_raw.png", start=(260, 580), size=(190, 190), path=["pan"], place=tort),
                 ]),
            dict(kind="flip", prompt="Flip at the golden line", hint="Click, tap or press Space when the needle hits gold",
                 scene=[_SKILLET], center=_PAN_C, golden=PREP + "tortilla_golden.png", flips=2, dur=2.6, gold=0.74, width=0.12),
            dict(kind="slice", prompt="Cut it into wedges", hint="Swipe straight across the middle, four times",
                 scene=[_SKILLET], layers=[(PREP + "tortilla_golden.png", cx, cy, 470, 470)], center=_PAN_C, radius=235, cuts=4,
                 quip="Bon appétit, Rookie. That's art with calories."),
        ]
