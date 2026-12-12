# Whisked Away

A romantic visual novel and cooking simulator by **Kamryn Tate**, built with Ren'Py.

You've reached the age where you can apply to Wicker Academy, the most cutthroat culinary school in the nation. Your sister is one of its prized results, but you need to be better. Are you willing to do anything to pass?

## Act One (web edition)

- **Prologue:** pick your look in the closet, prep your sister's kitchen, choose a dish, and cook a quesadilla from scratch.
- **Chapter One, Move In:** the taxi driver who knows too much, and Zion in the parking lot.
- **Chapter Two, The Music in the Hall:** JT or Destiny, the party or the practice kitchen.
- **Chapter Three, Exam Day:** pick your dish and cook for the Head Chef. Fail twice and you're out.
- **Chapter Four, First Day:** the professor reveal, Zion as TA, and a seafood boil you could sabotage.
- **Epilogue:** an Act One recap, plus the Fail Out of School bad ending.

Choices shift love, friendship, popularity and respect. Check them anytime in the **Journal**.

### Cooking minigames (`game/minigames.rpy`, `game/minigames_prep.rpy`)

| Minigame | How to play |
|---|---|
| Knife Skills | Swipe along the glowing guides, rub to peel, tap to pull seeds. Fast, clean cuts fill the Swagger meter. |
| Seasoning Sync | Ingredients ride a conveyor to the bowl. Press Space or Enter, or tap, on the beat. |
| Heat Control | Hold Space or hold the screen to raise the flame. Keep it in the Perfect Zone. |
| Kitchen Prep | Drag veggies to the sink then the colander, the knife to the sharpening block then the board, the chicken to the sink then the plate. |
| Make Dough | Drag in flour and baking powder, tap the salt twice (not three times), circle to make a well, add water and oil, knead on the beat, cover with a towel. |
| Roll Out Dough | Swipe up/down three times, then left/right three times, on the rhythm. Arrow keys work too. |
| Cheese Crust Perfection | Layer tortilla, chicken and veg, shake on the cheese, top it, flip at the golden line twice, then swipe four clean cuts. |

The step games (`StepGame`) are built from the Figma board's core mechanics: drag and drop, draw/circle, shake, and timing. Each dish is a list of steps in `game/tutorial_steps.rpy`, so the seafood boil, ramen and alfredo chains can reuse them. The prologue's dish picker lists all four dishes; only the quesadilla is cookable for now, and the others are "out of stock today".

All minigames work with a mouse or touch, and the timing ones also take the keyboard.

## Building

1. Install the Ren'Py 8.6 SDK and its web support (`renpy-8.6.2-web.zip`).
2. Run `renpy.sh launcher web_build /path/to/whisked_away --destination out/`.
3. Serve `out/` over HTTP. Opening `index.html` as a file won't work.

The `tools/` folder regenerates the minigame props (`make_props.py`, `make_prep_props.py`), the original music and sound effects (`make_audio.py`), and the dialogue box and buttons (`make_ui.py`). `tools/devwarp.rpy` is a test-only helper. Copy it into `game/` to start at any label with `#warp=<label>` or to autoplay random branches with `#warp=autoplay`. Remove it again before you ship.
