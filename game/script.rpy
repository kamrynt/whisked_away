## Whisked Away — Act One
## A romantic visual novel and cooking simulator by Kamryn Tate.
##
## Story files:
##   script.rpy        characters, stats, helpers, start
##   ch0_kitchen.rpy   prologue in your sister's restaurant + tutorial cook
##   ch1_ride.rpy      Chapter One: the ride to the academy, Zion
##   ch2_dorm.rpy      Chapter Two: the music in the hall, JT and Destiny
##   ch3_exam.rpy      Chapter Three: exam day
##   ch4_class.rpy     Chapter Four: first day of class, the seafood boil
##   epilogue.rpy      end of Act One, recap, endings
##   minigames.rpy     knife skills, seasoning sync, heat control

init python:
    renpy.music.register_channel("sizzle", "sfx", loop=True)
    renpy.music.register_channel("ambient", "sfx", loop=True)

    def wa_name_box():
        return Frame("gui/namebox.png", gui.namebox_borders, tile=gui.namebox_tile, xalign=gui.name_xalign)

    def char(name, **kw):
        kw.setdefault("who_color", "#2a1408")
        kw.setdefault("who_outlines", [])
        return Character(name, **kw)

## Characters ---------------------------------------------------------------

define narrator = Character(None, what_color="#fff1de")
define mc = char("[player_name]")
define think = Character(None, what_italic=True, what_color="#ffd9b0", what_prefix="", what_suffix="")
define s = char("Sister", image="sister")
define dr = char("Driver")
define z = char("Zion", image="zion")
define de = char("Destiny", image="destiny")
define jt = char("JT", image="jt")
define chef = char("Head Chef")
define prof = char("Professor", image="professor")
define br = char("Bryson", image="bryson")
define ang = char("Angie", image="angie")
define phone = char("Sister", what_prefix="{i}", what_suffix="{/i}")

## Sprites and backgrounds ----------------------------------------------------

image bg kitchen = "bg/kitchen.jpg"
image bg bathroom = "bg/bathroom.jpg"
image bg photo = "bg/photo_cg.jpg"
image bg car = "bg/car_night.jpg"
image bg campus = "bg/campus.jpg"
image bg campus_night = "bg/campus_night.jpg"
image bg hallway = "bg/hallway.jpg"
image bg hallway_night = "bg/hallway_night.jpg"
image bg classroom = "bg/classroom.jpg"
image bg academy_kitchen = "bg/academy_kitchen.jpg"
image bg strawberry_field = "bg/strawberry_field.jpg"
image bg teaching_kitchen = "bg/teaching_kitchen.jpg"
image bg black = Solid("#140b07")

## Character sprites: chars/<name> <expression>.png, all in one matching style.
## Every sprite breathes while it is on screen, and switching expression plays a
## small reaction: happy hops, surprised jolts, upset expressions sink a little.

transform wa_breathe:
    yzoom 1.0
    block:
        easein 1.9 yzoom 1.008
        easeout 1.9 yzoom 1.0
        repeat

transform wa_hop:
    yoffset 0
    easein 0.12 yoffset -22
    easeout 0.16 yoffset 0
    easein 0.08 yoffset -6
    easeout 0.1 yoffset 0
    wa_breathe

transform wa_jolt:
    xoffset 0 yoffset 0
    linear 0.05 yoffset -16 xoffset 6
    linear 0.05 xoffset -6
    linear 0.05 xoffset 4
    linear 0.08 xoffset 0 yoffset 0
    wa_breathe

transform wa_sink:
    yoffset 0
    easeout 0.35 yoffset 10
    wa_breathe

init 1 python:
    WA_CAST = {
        "sister": ["neutral", "happy", "concerned", "teasing"],
        "destiny": ["neutral", "happy", "sad", "surprised"],
        "zion": ["neutral", "happy", "annoyed", "surprised"],
        "jt": ["neutral", "happy", "sad", "surprised"],
        "professor": ["neutral", "happy", "stern"],
        "stranger": ["neutral", "flirty", "serious"],
        "bryson": ["neutral", "smug", "angry"],
        "angie": ["neutral", "happy", "stern"],
    }
    WA_REACT = {"happy": wa_hop, "flirty": wa_hop, "teasing": wa_hop, "smug": wa_hop,
                "surprised": wa_jolt,
                "sad": wa_sink, "concerned": wa_sink, "annoyed": wa_sink, "stern": wa_sink,
                "angry": wa_jolt, "serious": wa_sink}
    for _who, _exprs in WA_CAST.items():
        for _e in _exprs:
            renpy.image((_who, _e), At("chars/%s %s.png" % (_who, _e), WA_REACT.get(_e, wa_breathe)))

# Destiny's silver marks glow before her power kicks in.
image destiny glow:
    "chars/destiny happy.png"
    matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0)
    linear 0.6 matrixcolor TintMatrix("#dff4ff") * BrightnessMatrix(0.12)
    linear 0.6 matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0)
    repeat
image destiny faded = Transform("chars/destiny neutral.png", alpha=0.35)
# Zion's eyes flash gold under pressure.
image zion flash:
    "chars/zion surprised.png"
    matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0)
    linear 0.08 matrixcolor TintMatrix("#ffd36b") * BrightnessMatrix(0.35)
    linear 0.4 matrixcolor TintMatrix("#ffffff") * BrightnessMatrix(0.0)

## Expression changes in dialogue fade instead of popping.
define config.say_attribute_transition = Dissolve(0.15)

transform char_pos(x=0.5):
    xalign x
    yalign 1.0
    ypos 1.06
    yanchor 1.0

transform left:
    xalign 0.15 yanchor 1.0 ypos 1.06
transform center:
    xalign 0.5 yanchor 1.0 ypos 1.06
transform right:
    xalign 0.85 yanchor 1.0 ypos 1.06
transform farright:
    xalign 0.98 yanchor 1.0 ypos 1.06

transform bob:
    yoffset 0
    easein 0.12 yoffset -18
    easeout 0.18 yoffset 0

transform slow_pan:
    xalign 0.0
    linear 30.0 xalign 1.0

define flash = Fade(0.08, 0.0, 0.5, color="#fff1de")
define goldflash = Fade(0.06, 0.0, 0.6, color="#ffd36b")
define longdissolve = Dissolve(1.2)

## Stats ------------------------------------------------------------------------

default player_name = "Rookie"
default love_destiny = 0
default love_zion = 0
default bond_jt = 0
default bond_sister = 0
default popularity = 0
default respect = 0
default badges = 0
default strikes = 0
default met_jt = False
default met_destiny = False
default went_out = None
default late = False
default exam_dish = None
default tutorial_score = 0
default exam_score = 0
default first_cook_score = 0
default sabotaged = False
default zion_kissed = False
default destiny_rejected = False
default driver_route = None
default heard_music = 0

init python:
    WA_STAT_LABELS = {
        "love_destiny": ("Destiny", "#9fd6e8"),
        "love_zion": ("Zion", "#ffcf5a"),
        "bond_jt": ("JT", "#f2c14e"),
        "bond_sister": ("Sister", "#ff9a62"),
        "popularity": ("Popularity", "#ffb347"),
        "respect": ("Respect", "#fff1de"),
    }

    def bump(stat, amount=1):
        setattr(store, stat, getattr(store, stat) + amount)
        label, color = WA_STAT_LABELS.get(stat, (stat, "#fff1de"))
        if stat.startswith("love_"):
            icon = "♥"
        elif stat == "bond_jt" or stat == "bond_sister":
            icon = "★"
        else:
            icon = "▲" if amount > 0 else "▼"
        sign = "+" if amount > 0 else "−"
        store._wa_pops.append(("{color=%s}%s %s{/color} %s%d" % (color, icon, label, sign, abs(amount)), renpy.get_game_runtime()))
        renpy.show_screen("stat_pops")
        renpy.restart_interaction()

default _wa_pops = []

screen stat_pops():
    zorder 90
    timer 0.25 repeat True action Function(_wa_trim_pops)
    vbox:
        xalign 0.98 ypos 30
        spacing 10
        for text, t0 in _wa_pops[-4:]:
            frame at stat_pop_in:
                background Frame(Solid("#2a1810e6"), 0, 0)
                padding (26, 12)
                text text font "fonts/Fredoka.ttf" size 32 bold True color "#fff1de"

init python:
    def _wa_trim_pops():
        now = renpy.get_game_runtime()
        keep = [p for p in store._wa_pops if now - p[1] < 2.8]
        if len(keep) != len(store._wa_pops):
            store._wa_pops = keep
            if not keep:
                renpy.hide_screen("stat_pops")
            renpy.restart_interaction()

transform stat_pop_in:
    on show:
        xoffset 300 alpha 0.0
        easein_back 0.35 xoffset 0 alpha 1.0
    on hide:
        linear 0.3 alpha 0.0

## Chapter card ------------------------------------------------------------------

screen chapter_card(number, title):
    zorder 80
    add Solid("#1a0e08")
    add "props/glow.png" xalign 0.5 yalign 0.5 zoom 4.0 alpha 0.35
    vbox at chapter_in:
        xalign 0.5 yalign 0.5
        spacing 10
        text number font "fonts/Fredoka.ttf" size 44 color "#ffb347" xalign 0.5 bold True
        text title font "fonts/Fredoka.ttf" size 110 color "#fff1de" bold True xalign 0.5 outlines [(6, "#3b2417", 0, 0)]

transform chapter_in:
    alpha 0.0 yoffset 30
    easein 0.8 alpha 1.0 yoffset 0

label chapter(number, title):
    window hide
    $ quick_menu = False
    show screen chapter_card(number, title) with Dissolve(0.6)
    $ renpy.pause(2.4, hard=True)
    hide screen chapter_card with Dissolve(0.8)
    $ quick_menu = True
    return

## Relationship journal ------------------------------------------------------------

screen journal():
    tag menu
    use game_menu(_("Journal")):
        vbox:
            spacing 26
            xsize 1100
            text "[player_name]'s Journal" style "wa_card_title" xalign 0.0 size 60
            hbox:
                spacing 40
                text "Badges: [badges]" style "wa_card_body" xalign 0.0
                text "Strikes: [strikes] / 3" style "wa_card_body" xalign 0.0
            null height 10
            for key, (label, color) in WA_STAT_LABELS.items():
                if key != "bond_sister" or bond_sister:
                    if (key != "love_destiny" or met_destiny) and (key != "bond_jt" or met_jt):
                        $ v = getattr(store, key)
                        hbox:
                            spacing 30
                            text label font "fonts/Fredoka.ttf" size 40 color color min_width 300
                            bar value StaticValue(max(0, min(10, v + 5)), 10) xsize 560 ysize 26 left_bar Solid(color) right_bar Solid("#3b2417")
                            text "[v]" font "fonts/Fredoka.ttf" size 36 color "#fff1de"
            null height 20
            text "Love and friendship shift with every choice. Respect comes from the kitchen." style "wa_card_controls" xalign 0.0

## Start ---------------------------------------------------------------------------------

label start:
    $ quick_menu = False
    scene bg black
    jump prologue

screen badge_toast(subtitle):
    zorder 85
    add Solid("#1a0e08b0")
    add "props/glow.png" xalign 0.5 yalign 0.5 zoom 3.0 alpha 0.6
    vbox at chapter_in:
        xalign 0.5 yalign 0.5
        spacing 10
        add "props/star_full.png" xalign 0.5
        text "Badge earned!" font "fonts/Fredoka.ttf" size 96 bold True color "#ffb347" xalign 0.5 outlines [(6, "#3b2417", 0, 0)]
        text subtitle font "fonts/Fredoka.ttf" size 44 color "#fff1de" xalign 0.5 outlines [(3, "#3b2417", 0, 0)]
