## Seafood boil, ramen and chicken alfredo chains from Kam's Figma board.
## Each chain is a handful of StepGame minigames (see minigames_prep.rpy)
## plus the shared heat game. Art comes from tools/make_dish_props.py.

init -3 python:

    DISH = "props/dish/"

    # stock pot, seen from above, with liquid layers that sit inside its rim
    _POT_C = (900, 590)
    _POT = (DISH + "stockpot.png", 900, 590, 640, 551)
    _POT_IN = (468, 433)

    def _in_pot(img):
        return (DISH + img, _POT_C[0], _POT_C[1], _POT_IN[0], _POT_IN[1])

    def _pot_t(verb, puff="#ffffff"):
        return dict(pos=_POT_C, size=(470, 430), verb=verb, puff=puff)

    _SAUCE_C = (860, 590)
    _SAUCEPAN = (DISH + "saucepan.png", 960, 590, 720, 560)
    _SAUCE_IN = (DISH + "garlic_butter.png", 860, 590, 440, 440)

    _L = 300     # left column of ingredients
    _R = 1560    # right column

    def _side(x, n):
        ys = {1: [590], 2: [430, 760], 3: [330, 590, 850], 4: [300, 500, 700, 900]}[n]
        return [(x, y) for y in ys]

    def _item(name, img, pos, size, place=None, vanish=False, path=("pot",)):
        d = dict(name=name, img=img, start=pos, size=size, path=list(path))
        if place:
            d["place"] = place
        elif vanish:
            d["vanish"] = True
        return d

    # ------------------------------------------------------------ seafood boil

    def wa_boil_base_steps():
        water = _in_pot("pot_water.png")
        broth = _in_pot("pot_broth.png")
        arom = _in_pot("pot_aromatics.png")
        L = _side(_L, 3)
        R = _side(_R, 3)
        return [
            dict(kind="drag", prompt="Fill the pot", hint="Drag the water into the pot",
                 scene=[_POT], layers=[], par=4.0,
                 targets=dict(pot=_pot_t("Splash!", "#bfe3ff")),
                 items=[_item("Water", PREP + "jug.png", L[1], (190, 230), place=water)]),
            dict(kind="tap", prompt="Creole Cajun seasoning", hint="Tap the shaker three times",
                 scene=[_POT, water], img=DISH + "cajun.png", pos=(_R, 560), size=(170, 250), need=3,
                 tap_text="Shake!", over_quip="Three shakes, Rookie. Not a whole personality.", par=3.0),
            dict(kind="sprinkle", prompt="Bay seasoning", hint="Hold and shake back and forth over the pot",
                 scene=[_POT, water], center=_POT_C, radius=230, overlay=DISH + "pot_broth.png", tool=DISH + "bay.png",
                 over=1.3, work=4800.0,
                 quip="Mmm, smells like home. You know the water's good if you're coughing a little."),
            dict(kind="tap", prompt="Liquid seafood boil", hint="Two light pours. Tap the bottle twice.",
                 scene=[_POT, broth], img=DISH + "boil_liquid.png", pos=(_L, 560), size=(170, 300), need=2,
                 tap_text="Pour!", over_quip="Light pours! You trying to clear the whole block's sinuses?", par=3.0),
            dict(kind="drag", prompt="Bag, onions and lemons", hint="Drag all three into the pot",
                 scene=[_POT, broth], layers=[], par=7.0,
                 targets=dict(pot=_pot_t("Plop!", "#ffd36b")),
                 items=[
                     _item("Seasoning Bag", DISH + "seasoning_bag.png", L[0], (190, 210), vanish=True),
                     _item("Onion Slices", DISH + "onion_rings.png", R[0], (210, 180), place=arom),
                     _item("Lemon Wedges", DISH + "lemon.png", R[2], (210, 150), place=arom),
                 ]),
            dict(kind="circle", prompt="Stir it up", hint="Hold and stir in clockwise circles",
                 scene=[_POT, broth], center=_POT_C, img_a=arom[0], img_b=arom[0], size=_POT_IN,
                 ring=250, turns=3, par=7.0,
                 quip="Rolling boil! That's the one. Now we're cooking."),
        ]

    def wa_boil_sausage_steps():
        broth = _in_pot("pot_broth.png")
        sp = _in_pot("pot_sausage.png")
        return [
            dict(kind="drag", prompt="Add the andouille and potatoes", hint="Drag both into the pot",
                 scene=[_POT, broth], layers=[], par=5.0,
                 targets=dict(pot=_pot_t("Plop!", "#ffb070")),
                 items=[
                     _item("Andouille", DISH + "sausage.png", (_L, 590), (230, 170), place=sp),
                     _item("Baby Potatoes", DISH + "potatoes.png", (_R, 590), (230, 170), place=sp),
                 ],
                 quip="Nice toss. You're finally aiming for the pot instead of chaos."),
            dict(kind="timing", prompt="Lock in the flavor", hint="Click, tap or press Space when the line hits the green",
                 scene=[_POT, broth], center=_POT_C, img_a=sp[0], img_b=sp[0], size=_POT_IN,
                 rounds=2, dur=2.6, zone=0.68, zones=[0.68, 0.58], width=0.14, bar_y=180,
                 labels=("Raw", "Perfect", "Mushy"), early_text="Still raw!", late_text="Mushy!",
                 quip="Potatoes are the foundation, baby. Don't you dare disrespect the starch."),
        ]

    def wa_boil_seafood_steps():
        broth = _in_pot("pot_broth.png")
        sp = _in_pot("pot_sausage.png")
        raw = _in_pot("pot_raw.png")
        dull = lambda img: Transform(img, matrixcolor=SaturationMatrix(0.25) * BrightnessMatrix(-0.05))
        return [
            dict(kind="drag", prompt="Seafood and corn", hint="Drag the crab, shrimp and corn into the pot",
                 scene=[_POT, broth, sp], layers=[], par=6.0,
                 targets=dict(pot=_pot_t("Splash!", "#bfe3ff")),
                 items=[
                     _item("Crab Clusters", DISH + "crab.png", (_L, 380), (230, 172), place=raw),
                     _item("Jumbo Shrimp", DISH + "shrimp_raw.png", (_L, 780), (230, 184), place=raw),
                     _item("Mini Corn", DISH + "corn.png", (_R, 590), (110, 236), place=raw),
                 ]),
            dict(kind="juggle", prompt="Keep it all in the Perfect Cook Zone",
                 hint="Click each one when its bar is in the green to pull it",
                 scene=[], items=[
                     dict(name="Crab", img_a=dull(DISH + "crab.png"), img_b=DISH + "crab.png", pos=(480, 560), size=(300, 225),
                          cook=5.2, zone=(0.62, 0.82), delay=0.4, quip="Overcooked crab is a sin where I'm from. Not today though."),
                     dict(name="Shrimp", img_a=DISH + "shrimp_raw.png", img_b=DISH + "shrimp.png", pos=(960, 560), size=(300, 240),
                          cook=3.6, zone=(0.6, 0.8), delay=1.4, quip="Those shrimp turn pink faster than your last crush."),
                     dict(name="Corn", img_a=DISH + "corn.png", img_b=DISH + "corn_cooked.png", pos=(1440, 560), size=(140, 300),
                          cook=4.6, zone=(0.64, 0.84), delay=0.9),
                 ],
                 burn_quip="Smoky! Keep your eyes on ALL the timers, Rookie."),
        ]

    def wa_boil_sauce_steps():
        butter = _SAUCE_IN
        sauce = (DISH + "butter_sauce.png", 860, 590, 440, 440)
        return [
            dict(kind="drag", prompt="Melt the butter", hint="Drag both sticks into the pan",
                 scene=[_SAUCEPAN], layers=[], par=4.0,
                 targets=dict(pan=dict(pos=_SAUCE_C, size=(440, 440), verb="Sizzle!", puff="#fff2b0")),
                 items=[
                     _item("Butter", DISH + "butter.png", (_L, 430), (220, 135), vanish=True, path=("pan",)),
                     _item("Butter", DISH + "butter.png", (_L, 760), (220, 135), place=butter, path=("pan",)),
                 ]),
            dict(kind="tap", prompt="Mince the garlic", hint="Tap fast! Six chops.",
                 scene=[_SAUCEPAN, butter], img="props/kam/garlic.png", pos=(_R, 560), size=(170, 230), need=6,
                 tap_text="Chop!", sfx="chop", par=3.0,
                 quip="Slow and steady. Garlic's like love. Too fast and you burn it."),
            dict(kind="sprinkle", prompt="Old Bay, cajun and paprika", hint="Hold and shake over the pan",
                 scene=[_SAUCEPAN, butter], center=_SAUCE_C, radius=210, overlay=DISH + "butter_sauce.png", tool=DISH + "cajun.png",
                 over=1.3, work=4600.0),
            dict(kind="tap", prompt="Hot sauce", hint="Two splashes for the spice meter",
                 scene=[_SAUCEPAN, sauce], img=DISH + "hot_sauce.png", pos=(_R, 560), size=(130, 280), need=2,
                 tap_text="Splash!", over_quip="I said a splash, not a baptism.", par=3.0),
            dict(kind="circle", prompt="Stir for a smooth sauce", hint="Hold and stir in circles. Stop too early and it splits.",
                 scene=[_SAUCEPAN], center=_SAUCE_C, img_a=sauce[0], img_b=sauce[0], size=(440, 440), ring=250, turns=3, par=7.0,
                 quip="That's the shimmer we want. Thick, rich, and slightly sinful."),
        ]

    def wa_boil_smother_steps():
        pot = (DISH + "stockpot.png", 560, 560, 520, 448)
        cooked = (DISH + "pot_cooked.png", 560, 560, 380, 352)
        tray = (DISH + "tray.png", 1340, 580, 640, 420)
        spread = (DISH + "boil_spread.png", 1340, 580, 566, 347)
        return [
            dict(kind="drag", prompt="Scoop it onto the tray", hint="Drag the strainer through the pot, then onto the tray",
                 scene=[pot, cooked, tray], layers=[], par=5.0,
                 targets=dict(
                     pot=dict(pos=(560, 560), size=(380, 352), verb="Scooped!", puff="#ffffff"),
                     tray=dict(pos=(1340, 580), size=(566, 347), verb="Dumped!", puff="#ffd36b")),
                 items=[_item("Strainer", DISH + "strainer.png", (960, 900), (280, 177), place=spread, path=("pot", "tray"))]),
            dict(kind="sprinkle", prompt="Smother it", hint="Hold and pour the butter sauce over everything. Full coverage!",
                 scene=[pot, tray, spread], center=(1340, 580), radius=283, overlay=DISH + "tray_sauce.png", tool=DISH + "saucepan.png",
                 over=1.2, work=5200.0,
                 quip="You better drown it, Rookie. If it ain't glistening, it ain't worth tasting."),
        ]

    # ------------------------------------------------------------ ramen

    def wa_ramen_broth_steps():
        water = _in_pot("pot_water.png")
        stock = _in_pot("pot_stock.png")
        L = _side(_L, 3)
        R = _side(_R, 3)
        return [
            dict(kind="drag", prompt="Build the broth", hint="Drag the stock in first, then the aromatics",
                 scene=[_POT], layers=[], ordered=True, par=10.0,
                 targets=dict(pot=_pot_t("Plop!", "#ffd9a0")),
                 items=[
                     _item("Stock", DISH + "stock.png", L[0], (150, 236), place=stock),
                     _item("Onion", DISH + "onion_half.png", L[1], (190, 172), vanish=True),
                     _item("Carrot", DISH + "carrot.png", L[2], (250, 100), vanish=True),
                     _item("Celery", DISH + "celery.png", R[0], (260, 90), vanish=True),
                     _item("Garlic & Ginger", DISH + "ginger.png", R[1], (200, 134), vanish=True),
                     _item("Red Chili", "props/kam/chili.png", R[2], (130, 210), vanish=True),
                 ]),
            dict(kind="tap", prompt="Soy sauce", hint="Tap the bottle three times",
                 scene=[_POT, stock], img=DISH + "soy.png", pos=(_R, 560), size=(170, 300), need=3,
                 tap_text="Glug!", over_quip="That's a salt lick now. Ease up.", par=3.0),
            dict(kind="drag", prompt="Mirin and gochujang", hint="Drag both into the pot",
                 scene=[_POT, stock], layers=[], par=5.0,
                 targets=dict(pot=_pot_t("Mmm!", "#ff9b6a")),
                 items=[
                     _item("Mirin", DISH + "mirin.png", (_L, 590), (170, 300), vanish=True),
                     _item("Gochujang", DISH + "gochujang.png", (_R, 590), (200, 182), vanish=True),
                 ],
                 quip="This is where legends are made and sinuses are cleared."),
            dict(kind="circle", prompt="Stir in the glowing circle", hint="Hold and stir clockwise",
                 scene=[_POT], center=_POT_C, img_a=stock[0], img_b=DISH + "ramen_broth.png", size=_POT_IN, ring=250, turns=3, par=7.0,
                 quip="If your eyes water, it's working."),
        ]

    _SKILLET_C = (900, 580)
    _SKILLET = (PREP + "skillet_top.png", 964, 580, 700, 571)

    def wa_sear_steps(raw, golden, name, size=(380, 285)):
        cx, cy = _SKILLET_C
        meat = (raw, cx, cy, size[0], size[1])
        return [
            dict(kind="drag", prompt="Oil, then the %s" % name.lower(), hint="Drag them into the pan in order",
                 scene=[_SKILLET], layers=[], ordered=True, par=5.0,
                 targets=dict(pan=dict(pos=_SKILLET_C, size=(470, 470), verb="Sizzle!", puff="#ffffff")),
                 items=[
                     _item("Olive Oil", "props/kam/oil.png", (_L, 430), (150, 204), vanish=True, path=("pan",)),
                     _item(name, raw, (_L, 780), (230, 172), place=meat, path=("pan",)),
                 ],
                 quip="That's it. Let it talk to you. That sizzle means it likes you."),
            dict(kind="tap", prompt="Salt it", hint="Tap twice",
                 scene=[_SKILLET, meat], img=PREP + "salt_shaker.png", pos=(_R, 560), size=(150, 240), need=2,
                 tap_text="Shake!", over_quip="Not a salt lick, Rookie.", par=3.0),
            dict(kind="tap", prompt="Pepper it", hint="Tap twice",
                 scene=[_SKILLET, meat], img="props/kam/pepper_shaker.png", pos=(_R, 560), size=(150, 240), need=2,
                 tap_text="Shake!", over_quip="Okay, Pepper Potts. That's plenty.", par=3.0),
            dict(kind="flip", prompt="Turn it when it's golden", hint="Click, tap or press Space when the needle hits gold",
                 scene=[_SKILLET], layers=[meat], center=_SKILLET_C, golden=golden, golden_size=size, flips=2, dur=2.6, gold=0.72, width=0.13,
                 quip="Don't rush it. Flavor takes patience and a little ego."),
        ]

    _SPOT_C = (900, 600)
    _SPOT = (DISH + "small_pot.png", 900, 600, 560, 507)

    def wa_ramen_eggs_noodles_steps():
        ice = (DISH + "ice_bowl.png", _R, 600, 300, 240)
        return [
            dict(kind="knead", prompt="Shred the pork", hint="Click, tap or press Space when the ring lands on the pork",
                 center=(900, 560), img_a=DISH + "pork_seared.png", img_b=DISH + "pork_shredded.png",
                 beats=8, period=0.7,
                 quip="See? Violence can be beautiful."),
            dict(kind="drag", prompt="Eggs in", hint="Drag the eggs into the boiling water",
                 scene=[_SPOT], layers=[], par=4.0,
                 targets=dict(pot=dict(pos=_SPOT_C, size=(400, 360), verb="Bloop!", puff="#bfe3ff")),
                 items=[
                     _item("Egg", DISH + "egg.png", (_L, 430), (120, 150), vanish=True),
                     _item("Egg", DISH + "egg.png", (_L, 760), (120, 150), vanish=True),
                 ]),
            dict(kind="timing", prompt="Six minutes. Not a second more.", hint="Stop the clock in the green for a jammy yolk",
                 scene=[_SPOT], center=_SPOT_C, img_a=DISH + "egg.png", img_b=DISH + "egg_soft.png", size=(170, 210),
                 rounds=1, dur=3.0, zone=0.6, width=0.12, bar_y=180,
                 labels=("Runny", "Jammy", "Chalky"), early_text="Too runny!", late_text="Chalky!", hit_text="Jammy!",
                 quip="Timing is love and runny yolks."),
            dict(kind="drag", prompt="Ice bath", hint="Drag the eggs into the cold bowl",
                 scene=[ice], layers=[], par=3.0,
                 targets=dict(ice=dict(pos=(_R, 600), size=(300, 240), verb="Brr!", puff="#bfe3ff")),
                 items=[_item("Soft Eggs", DISH + "egg_soft.png", (700, 600), (140, 175), place=(DISH + "egg_soft.png", _R, 590, 110, 138), path=("ice",))]),
            dict(kind="drag", prompt="Noodles in", hint="Drag the noodles into the water",
                 scene=[_SPOT], layers=[], par=3.0,
                 targets=dict(pot=dict(pos=_SPOT_C, size=(400, 360), verb="Splash!", puff="#bfe3ff")),
                 items=[_item("Dried Noodles", DISH + "noodles_dry.png", (_L, 600), (240, 171), vanish=True)]),
            dict(kind="timing", prompt="Pull them at perfect firmness", hint="Click, tap or press Space in the green",
                 scene=[_SPOT], center=_SPOT_C, img_a=DISH + "noodles_dry.png", img_b=DISH + "noodles_cooked.png", size=(320, 256),
                 rounds=1, dur=2.4, zone=0.66, width=0.13, bar_y=180,
                 labels=("Crunchy", "Bouncy", "Soggy"), early_text="Crunchy!", late_text="Soggy!", hit_text="Bouncy!",
                 quip="Noodle nirvana! You're basically ramen royalty."),
        ]

    def wa_ramen_veg_steps():
        cx, cy = _SKILLET_C
        leeks = (DISH + "leek_sliced.png", cx - 70, cy, 260, 200)
        spin = (DISH + "spinach.png", cx + 90, cy + 10, 250, 212)
        return [
            dict(kind="drag", prompt="Oil, then leeks", hint="Drag them into the pan in order",
                 scene=[_SKILLET], layers=[], ordered=True, par=5.0,
                 targets=dict(pan=dict(pos=_SKILLET_C, size=(470, 470), verb="Sizzle!", puff="#ffffff")),
                 items=[
                     _item("Olive Oil", "props/kam/oil.png", (_L, 430), (150, 204), vanish=True, path=("pan",)),
                     _item("Sliced Leeks", DISH + "leek_sliced.png", (_L, 780), (230, 177), place=leeks, path=("pan",)),
                 ]),
            dict(kind="circle", prompt="Stir-fry", hint="Hold and stir in circles",
                 scene=[_SKILLET], center=_SKILLET_C, img_a=leeks[0], img_b=leeks[0], size=(260, 200), ring=220, turns=2, par=6.0),
            dict(kind="drag", prompt="Spinach in", hint="Push it in and let it wilt",
                 scene=[_SKILLET, leeks], layers=[], par=3.0,
                 targets=dict(pan=dict(pos=_SKILLET_C, size=(470, 470), verb="Wilt!", puff="#c9f0a0")),
                 items=[_item("Spinach", DISH + "spinach.png", (_R, 590), (240, 203), place=spin, path=("pan",))],
                 quip="Green and glossy. That's how I like my money and my veg."),
        ]

    def wa_ramen_bowl_steps():
        c = (900, 580)
        bowl = (DISH + "ramen_bowl.png", c[0], c[1], 560, 560)
        L = _side(_L, 3)
        R = _side(_R, 3)
        bt = dict(pos=c, size=(460, 460), verb="Nice!", puff="#ffd9a0")
        broth = (DISH + "ramen_broth.png", c[0], c[1], 470, 470)
        nood = (DISH + "noodles_cooked.png", c[0], c[1] + 10, 360, 288)
        pork = (DISH + "pork_shredded.png", c[0] - 110, c[1] - 90, 200, 150)
        leek = (DISH + "leek_sliced.png", c[0] - 100, c[1] + 110, 160, 123)
        spin = (DISH + "spinach.png", c[0] + 110, c[1] + 110, 170, 144)
        carrot = (DISH + "carrot_sticks.png", c[0] + 130, c[1] - 20, 130, 98)
        built = [bowl, broth, nood, pork, leek, spin, carrot]
        egg = (DISH + "egg_soft.png", c[0] + 70, c[1] - 130, 120, 150)
        halves = [(DISH + "egg_half.png", c[0] + 40, c[1] - 140, 130, 104), (DISH + "egg_half.png", c[0] + 150, c[1] - 90, 130, 104)]
        return [
            dict(kind="drag", prompt="Assemble the bowl", hint="Broth, noodles, then the toppings",
                 scene=[bowl], layers=[], ordered=True, par=12.0,
                 targets=dict(bowl=bt),
                 items=[
                     _item("Broth", DISH + "small_pot.png", L[0], (200, 181), place=broth, path=("bowl",)),
                     _item("Noodles", DISH + "noodles_cooked.png", L[1], (220, 176), place=nood, path=("bowl",)),
                     _item("Pork", DISH + "pork_shredded.png", L[2], (220, 165), place=pork, path=("bowl",)),
                     _item("Leeks", DISH + "leek_sliced.png", R[0], (200, 154), place=leek, path=("bowl",)),
                     _item("Spinach", DISH + "spinach.png", R[1], (200, 169), place=spin, path=("bowl",)),
                     _item("Carrot", DISH + "carrot_sticks.png", R[2], (180, 135), place=carrot, path=("bowl",)),
                 ],
                 quip="That's not a bowl, that's a body."),
            dict(kind="slice", prompt="Halve the egg", hint="Swipe straight across the egg",
                 scene=built, layers=[egg], center=egg[1:3], radius=95, cuts=1),
            dict(kind="sprinkle", prompt="Garnish", hint="Hold and shake sesame, chili and scallions over the bowl",
                 scene=built + halves, center=c, radius=220, overlay=DISH + "garnish.png", tool=DISH + "paprika.png",
                 over=1.2, work=4200.0,
                 quip="Every color hits. I'd post this before eating it."),
        ]

    # ------------------------------------------------------------ alfredo

    def wa_pasta_dough_steps():
        steps = wa_make_dough_steps()
        # eggs instead of water: crack four, then a drizzle of oil
        well = (PREP + "dough_well.png", 960, 490, 420, 238)
        shaggy = (PREP + "dough_shaggy.png", 960, 490, 420, 238)
        steps[0]["prompt"] = "Add the flour"
        steps[0]["items"] = [steps[0]["items"][0]]
        steps[1]["need"] = 1
        steps[1]["prompt"] = "A pinch of salt"
        steps[1]["hint"] = "Tap the salt once"
        steps[3] = dict(kind="tap", prompt="Crack four eggs into the well", hint="Tap the egg four times",
                        scene=[_BOWL, well], front=_BOWL_FRONT, img=DISH + "egg.png", pos=(1420, 420), size=(140, 175), need=4,
                        tap_text="Crack!", sfx="chop", over_quip="Four eggs! We're making pasta, not an omelet.", par=4.0)
        steps.insert(4, dict(kind="drag", prompt="Slow drizzle of olive oil", hint="Drag the bottle into the bowl",
                             scene=[_BOWL], front=_BOWL_FRONT, layers=[well], par=3.0,
                             targets=dict(bowl=dict(pos=(960, 600), size=(560, 340), verb="Drizzle!", puff="#fff2b0")),
                             items=[dict(name="Olive Oil", img="props/kam/oil.png", start=(1420, 520), size=(150, 204), path=["bowl"], place=shaggy)]))
        steps[5]["quip"] = "Knead it like it owes you rent, but keep it classy."
        steps[6]["items"][0]["img"] = PREP + "wrap.png"
        steps[6]["items"][0]["name"] = "Plastic Wrap"
        steps[6]["items"][0]["place"] = (PREP + "wrap.png", 960, 520, 560, 260)
        steps[6]["quip"] = "Every diva needs a beauty rest. Even flour."
        return steps

    def wa_roll_cut_steps():
        return [
            dict(kind="swipe", prompt="Roll out the pasta sheet", hint="Swipe in the arrow's direction, on the rhythm. Arrow keys work too.",
                 img=PREP + "tortilla_raw.png", center=(960, 580), tempo=0.8,
                 seq=["up", "down"] * 3 + ["left", "right"] * 3,
                 quip="You're giving Italian grandmother energy."),
            dict(kind="slice", prompt="Cut it into ribbons", hint="Swipe straight across the middle, three times",
                 layers=[(PREP + "tortilla_raw.png", 960, 580, 470, 470)], center=(960, 580), radius=235, cuts=3,
                 quip="Keep them even. Uneven noodles are heartbreak waiting to happen."),
        ]

    def wa_boil_pasta_steps():
        return [
            dict(kind="drag", prompt="Salt the water, then the pasta", hint="Drag them into the pot in order",
                 scene=[_SPOT], layers=[], ordered=True, par=5.0,
                 targets=dict(pot=dict(pos=_SPOT_C, size=(400, 360), verb="Splash!", puff="#bfe3ff")),
                 items=[
                     _item("Salt", PREP + "salt_shaker.png", (_L, 430), (120, 192), vanish=True),
                     _item("Fettuccine", DISH + "fettuccine.png", (_L, 780), (240, 176), vanish=True),
                 ],
                 quip="Seasoned like your ex. Salty."),
            dict(kind="timing", prompt="Al dente", hint="Click, tap or press Space in the green",
                 scene=[_SPOT], center=_SPOT_C, img_a=DISH + "fettuccine.png", img_b=DISH + "fettuccine_cooked.png", size=(320, 260),
                 rounds=1, dur=2.4, zone=0.62, width=0.12, bar_y=180,
                 labels=("Chalky", "Al Dente", "Mush"), early_text="Chalky!", late_text="Mush!", hit_text="Al dente!",
                 quip="Three minutes, no more. Overboil this and I'll disown you."),
        ]

    def wa_alfredo_sauce_steps():
        butter = _SAUCE_IN
        cream = (DISH + "alfredo_sauce.png", 860, 590, 440, 440)
        return [
            dict(kind="drag", prompt="Melt the butter", hint="Drag it into the pan",
                 scene=[_SAUCEPAN], layers=[], par=3.0,
                 targets=dict(pan=dict(pos=_SAUCE_C, size=(440, 440), verb="Sizzle!", puff="#fff2b0")),
                 items=[_item("Butter", DISH + "butter.png", (_L, 590), (220, 135), place=butter, path=("pan",))]),
            dict(kind="tap", prompt="Mince the garlic", hint="Tap fast! Five chops.",
                 scene=[_SAUCEPAN, butter], img="props/kam/garlic.png", pos=(_R, 560), size=(170, 230), need=5,
                 tap_text="Chop!", sfx="chop", par=3.0),
            dict(kind="drag", prompt="Broth, then cream", hint="Drag them into the pan in order",
                 scene=[_SAUCEPAN, butter], layers=[], ordered=True, par=5.0,
                 targets=dict(pan=dict(pos=_SAUCE_C, size=(440, 440), verb="Pour!", puff="#ffffff")),
                 items=[
                     _item("Chicken Broth", DISH + "stock.png", (_L, 430), (150, 236), vanish=True, path=("pan",)),
                     _item("Heavy Cream", DISH + "cream.png", (_L, 780), (150, 236), place=cream, path=("pan",)),
                 ]),
            dict(kind="sprinkle", prompt="Parmesan and Romano", hint="Hold and shake handfuls over the pan",
                 scene=[_SAUCEPAN, cream], center=_SAUCE_C, radius=210, overlay=DISH + "alfredo_sauce.png", tool=DISH + "parmesan.png",
                 over=1.2, work=4400.0),
            dict(kind="tap", prompt="Cajun seasoning", hint="Two shakes for heat",
                 scene=[_SAUCEPAN, cream], img=DISH + "cajun.png", pos=(_R, 560), size=(170, 250), need=2,
                 tap_text="Shake!", over_quip="Two! We want warmth, not a fire drill.", par=3.0),
            dict(kind="circle", prompt="Whisk it smooth", hint="Hold and whisk in steady circles",
                 scene=[_SAUCEPAN], center=_SAUCE_C, img_a=cream[0], img_b=cream[0], size=(440, 440), ring=250, turns=3, par=7.0,
                 quip="This sauce should coat a spoon and ruin diets."),
        ]

    def wa_alfredo_toss_steps():
        cream = (DISH + "alfredo_sauce.png", 860, 590, 440, 440)
        pasta = (DISH + "fettuccine_cooked.png", 860, 590, 400, 325)
        chick = (DISH + "chicken_sliced.png", 880, 560, 260, 173)
        return [
            dict(kind="drag", prompt="Noodles into the sauce", hint="Drag the pasta into the pan",
                 scene=[_SAUCEPAN, cream], layers=[], par=3.0,
                 targets=dict(pan=dict(pos=_SAUCE_C, size=(440, 440), verb="Swirl!", puff="#ffffff")),
                 items=[_item("Fettuccine", DISH + "fettuccine_cooked.png", (_L, 590), (240, 195), place=pasta, path=("pan",))]),
            dict(kind="slice", prompt="Slice the chicken", hint="Swipe straight across the middle, three times",
                 layers=[(DISH + "chicken_golden.png", 960, 580, 420, 289)], center=(960, 580), radius=200, cuts=3),
            dict(kind="drag", prompt="Chicken in", hint="Drag it into the pan",
                 scene=[_SAUCEPAN, cream, pasta], layers=[], par=3.0,
                 targets=dict(pan=dict(pos=_SAUCE_C, size=(440, 440), verb="Yes!", puff="#ffd36b")),
                 items=[_item("Chicken", DISH + "chicken_sliced.png", (_R, 590), (240, 160), place=chick, path=("pan",))]),
            dict(kind="knead", prompt="Toss it", hint="Click, tap or press Space on the beat to toss",
                 scene=[_SAUCEPAN], center=_SAUCE_C, img_a=DISH + "dish_alfredo.png", img_b=DISH + "dish_alfredo.png",
                 beats=6, period=0.75,
                 quip="That's the toss. Fluid, confident, dangerous."),
        ]


label tutorial_boil:
    s happy "Seafood boil. Messy, loud, and the best thing you'll ever eat with your hands."
    call minigame_steps("Prepare the Boil Base", "Water in, then build the broth: Cajun seasoning, bay seasoning, two light pours of liquid boil, the bag, onions and lemons. Stir clockwise for a rolling boil.", "Drag, tap, shake and stir. Each step tells you what to do.", wa_boil_base_steps())
    $ _b1 = _return
    show sister happy at right
    if _b1 >= 70:
        s happy "Mmm, smells like home."
    else:
        s @ teasing "Bland water and side-eye. We'll fix it in post."

    s "Andouille and potatoes go in first. They take the longest."
    call minigame_steps("Add the Andouille & Potatoes", "Drop in the sausage and potatoes, then lock in the flavor. Too early is raw. Too late is mush.", "Drag them in, then click, tap or press Space when the line is in the green.", wa_boil_sausage_steps())
    $ _b2 = _return

    show sister happy at right
    s "Now the good stuff. And you're watching three timers at once, so focus."
    call minigame_steps("Add Seafood & Corn", "Crab, shrimp and corn all cook at different speeds. Pull each one out when its bar is in the Perfect Cook Zone.", "Drag them in, then click each one when its bar is green.", wa_boil_seafood_steps())
    $ _b3 = _return
    show sister happy at right
    if _b3 >= 70:
        s happy "Look at that color. Not one rubber shrimp."
    else:
        s @ concerned "Some of that's chewing back. It's fine. Sauce fixes everything."

    s "Sauce time. This is the part people line up for."
    call minigame_steps("Make Garlic Butter Sauce", "Melt the butter, mince the garlic, season it, splash in hot sauce, and stir until it's smooth. Stop too early and it splits.", "Drag, tap, shake and stir.", wa_boil_sauce_steps())
    $ _b4 = _return

    show sister happy at right
    s "Last step. Out of the pot, onto the tray, and drown it."
    call minigame_steps("Combine & Smother", "Scoop everything out with the strainer, spread it on the tray, and pour the sauce over all of it.", "Drag the strainer, then hold and shake to pour.", wa_boil_smother_steps())
    $ _b5 = _return

    $ tutorial_score = int((_prep + _b1 + _b2 + _b3 + _b4 + _b5) / 6)
    if tutorial_score >= 85:
        $ _comment = "This is heaven on Earth. I might need a bib."
        $ bump("bond_sister", 1)
    elif tutorial_score >= 60:
        $ _comment = "That's a real boil. A little more sauce next time and it's church."
    elif tutorial_score >= 35:
        $ _comment = "It's edible. Messy. We'll get there."
    else:
        $ _comment = "...I'm ordering crab legs. This one's a learning experience."
    window hide
    call screen minigame_result(DISH + "dish_boil.png", tutorial_score, _comment, judge="Sister")
    jump tutorial_send_off

label tutorial_ramen:
    s "Ramen from scratch. Broth, pork, eggs, noodles, all of it. Timing is everything."
    call minigame_steps("Build the Broth", "Stock first, then the aromatics. Soy sauce, mirin and gochujang. Stir clockwise inside the glowing circle.", "Drag, tap and stir.", wa_ramen_broth_steps())
    $ _r1 = _return
    show sister happy at right
    s "Now the pork. Sear it hard, then low and slow."
    call minigame_steps("Sear the Pork", "Oil, pork, salt and pepper. Turn it when the needle hits gold.", "Drag, tap, then click or press Space on the gold.", wa_sear_steps(DISH + "pork_raw.png", DISH + "pork_seared.png", "Pork Shoulder"))
    $ _r2 = _return
    call minigame_heat([
        ("Slow Roast the Pork", DISH + "pork_raw.png", DISH + "pork_seared.png"),
    ], zone=0.28, wander=0.45, need=6.0, limit=16.0, title="Slow Roast Challenge")
    $ _r3 = _return
    show sister happy at right
    if _r3 >= 70:
        s happy "Perfect tempo. You're practically flirting with the broth."
    else:
        s @ teasing "Careful. Too hot and we're making regret stew."

    s "Shred it, then eggs and noodles. Six minutes on those eggs. Overcook and I cry."
    call minigame_steps("Pork, Eggs & Noodles", "Pull the pork apart on the beat. Boil the eggs and stop the clock in the green, then ice them. Cook the noodles until they're bouncy.", "Tap on the beat, drag, then click or press Space in the green.", wa_ramen_eggs_noodles_steps())
    $ _r4 = _return
    show sister happy at right
    s "Quick stir-fry for color."
    call minigame_steps("Sauté the Veggies", "Oil, leeks, a quick stir-fry, then wilt the spinach.", "Drag and stir.", wa_ramen_veg_steps())
    $ _r5 = _return
    show sister happy at right
    s "Now make it pretty. People eat with their eyes first."
    call minigame_steps("Assemble the Bowl", "Broth, noodles, then the toppings. Halve the egg and finish with garnish.", "Drag, swipe and shake.", wa_ramen_bowl_steps())
    $ _r6 = _return

    $ tutorial_score = int((_prep + _r1 + _r2 + _r3 + _r4 + _r5 + _r6) / 7)
    if tutorial_score >= 85:
        $ _comment = "It's so warming, and the depth is insane. Definitely worth the wait."
        $ bump("bond_sister", 1)
    elif tutorial_score >= 60:
        $ _comment = "That's a real bowl of ramen. I'd pay for it. Not full price, but I'd pay."
    elif tutorial_score >= 35:
        $ _comment = "The broth's got heart. The rest's got... potential."
    else:
        $ _comment = "...Instant noodles have entered the chat."
    window hide
    call screen minigame_result(DISH + "dish_ramen.png", tutorial_score, _comment, judge="Sister")
    jump tutorial_send_off

label tutorial_alfredo:
    s "Chicken alfredo, homemade pasta and all. Comfort food. Soft spot for this one."
    call minigame_steps("Make Homemade Pasta", "Flour, a pinch of salt, crack four eggs into the well, drizzle in oil, mix, knead on the beat, then wrap it up to rest.", "Drag, tap, circle, and tap on the beat.", wa_pasta_dough_steps())
    $ _a1 = _return
    show sister happy at right
    if _a1 >= 70:
        s happy "Soft, springy... look at you making carb couture."
    else:
        s @ teasing "Flour explosion. I'm still laughing. Keep going."
    call minigame_steps("Roll & Cut Pasta", "Roll the dough into a thin sheet on the rhythm, then cut it into even ribbons.", "Swipe on the arrows, then swipe across to cut.", wa_roll_cut_steps())
    $ _a2 = _return

    show sister happy at right
    s "Chicken next. Medium-high heat, Rookie. We're cooking chicken, not cremating confidence."
    call minigame_steps("Sear the Chicken", "Oil, chicken, salt and pepper. Flip when the needle hits gold.", "Drag, tap, then click or press Space on the gold.", wa_sear_steps(DISH + "chicken_raw.png", DISH + "chicken_golden.png", "Chicken", size=(400, 275)))
    $ _a3 = _return
    show sister happy at right
    s "Pasta water's boiling."
    call minigame_steps("Boil Fresh Pasta", "Salt the water, drop the fettuccine, and pull it at al dente.", "Drag, then click or press Space in the green.", wa_boil_pasta_steps())
    $ _a4 = _return
    show sister happy at right
    s "Sauce. Liquid gold. Too fast and it breaks. Too slow and it's grainy."
    call minigame_steps("Make the Alfredo Sauce", "Butter, garlic, broth, cream, cheese and a little Cajun. Whisk it smooth.", "Drag, tap, shake and whisk.", wa_alfredo_sauce_steps())
    $ _a5 = _return
    show sister happy at right
    s "Bring it home."
    call minigame_steps("Toss Everything Together", "Noodles into the sauce, slice the chicken, add it in, and toss on the beat.", "Drag, swipe, then tap on the beat.", wa_alfredo_toss_steps())
    $ _a6 = _return

    $ tutorial_score = int((_prep + _a1 + _a2 + _a3 + _a4 + _a5 + _a6) / 7)
    if tutorial_score >= 85:
        $ _comment = "If sauce doesn't cling, neither should they. And this? This clings."
        $ bump("bond_sister", 1)
    elif tutorial_score >= 60:
        $ _comment = "Creamy, cozy, a little rustic. I'd go back for seconds."
    elif tutorial_score >= 35:
        $ _comment = "The sauce broke a little. So did my heart. We'll practice."
    else:
        $ _comment = "...Jarred sauce exists for a reason, I guess."
    window hide
    call screen minigame_result(DISH + "dish_alfredo.png", tutorial_score, _comment, judge="Sister")
    jump tutorial_send_off
