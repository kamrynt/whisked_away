## TEST-ONLY helper, removed before release: #warp=<label>&k=v in the URL starts the game at a label.
init python:
    def _wa_devwarp():
        try:
            import emscripten
            h = emscripten.run_script_string("window.location.hash")
        except Exception:
            return None
        if not h or not h.startswith("#warp="):
            return None
        parts = h[6:].split("&")
        _preferences.text_cps = 0
        for kv in parts[1:]:
            k, v = kv.split("=")
            try:
                v = eval(v)
            except Exception:
                pass
            setattr(store, k, v)
        return parts[0]

init python:
    def _wa_label_cb(name, abnormal):
        if getattr(store, "_wa_autotest", False) and not name.startswith("_"):
            print("LABEL", name)
    config.label_callbacks.append(_wa_label_cb)

    def _wa_keep_skipping():
        if getattr(store, "_wa_autotest", False) and not renpy.config.skipping:
            renpy.config.skipping = "fast"
    config.periodic_callbacks.append(_wa_keep_skipping)

label splashscreen:
    $ _w = _wa_devwarp()
    if _w == "autoplay":
        $ config.auto_choice_delay = 0.05
        $ _wa_autotest = True
        $ renpy.config.skipping = "fast"
        $ _preferences.skip_unseen = True
        $ _preferences.skip_after_choices = True
        $ config.allow_skipping = True
        $ renpy.jump("start")
    if _w:
        $ renpy.jump(_w)
    return

label test_knife:
    scene bg kitchen
    call minigame_knife([wa_onion(), wa_pepper(), wa_chicken()], seconds=11.0)
    $ print("SCORE knife", _return)
    "Knife score [_return]"
    return
label test_season:
    scene bg kitchen
    call minigame_season([("Season the Vegetables", ["Olive Oil", "Salt", "Pepper", "Garlic", "Onion Powder", "Chili Flakes", "MSG"], 2)], bowl_fill="props/kam/chicken_cubes.png")
    $ print("SCORE season", _return)
    "Season score [_return]"
    return
label test_heat:
    scene bg kitchen
    call minigame_heat([("Cook the Chicken", "props/kam/chicken_cubes.png", "props/kam/chicken_cooked.png")], need=5.0, limit=12.0)
    "Heat score [_return]"
    return
label test_result:
    call screen minigame_result("props/kam/quesadilla_plate.png", 72, "Maybe you do have some potential.", judge="Head Chef")
    return
label test_journal:
    $ met_destiny = True
    $ met_jt = True
    $ love_destiny = 3
    $ love_zion = 2
    $ bond_jt = 1
    $ bond_sister = 2
    $ popularity = 1
    $ respect = -1
    $ badges = 1
    $ strikes = 1
    $ quick_menu = True
    scene bg hallway
    show destiny neutral at right
    $ bump("love_destiny", 1)
    de "Testing the journal."
    call chapter("Chapter Two", "The Music in the Hall")
    "After the card."
    return

label test_prep:
    scene bg kitchen
    call minigame_steps("Kitchen Prep", "d", "c", wa_kitchen_prep_steps())
    $ print("SCORE prep", _return)
    "Prep score [_return]"
    return
label test_dough:
    scene bg kitchen
    call minigame_steps("Make Dough", "d", "c", wa_make_dough_steps())
    $ print("SCORE dough", _return)
    "Dough score [_return]"
    return
label test_roll:
    scene bg kitchen
    call minigame_steps("Roll Out Dough", "d", "c", wa_roll_out_steps())
    $ print("SCORE roll", _return)
    "Roll score [_return]"
    return
label test_crust:
    scene bg kitchen
    call minigame_steps("Cheese Crust Perfection", "d", "c", wa_cheese_crust_steps())
    $ print("SCORE crust", _return)
    "Crust score [_return]"
    return
label test_closet:
    $ _r = renpy.call_screen("closet")
    $ print("CLOSET", _r)
    $ _r2 = renpy.call_screen("dish_picker")
    $ print("PICK", _r2)
    return
