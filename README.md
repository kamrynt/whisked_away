# Whisked Away

A romantic visual novel and cooking simulator by **Kamryn Tate**, built with Ren'Py.

You've reached the age where you can apply to Wicker Academy, the most cutthroat culinary school in the nation. Your sister is one of its prized results, but you need to be better. Are you willing to do anything to pass?

## Act One (web edition)

- **Prologue:** your sister's restaurant kitchen and a practice quesadilla.
- **Chapter One, The Ride In:** the taxi driver who knows too much, and Zion in the parking lot.
- **Chapter Two, The Music in the Hall:** JT or Destiny, the party or the practice kitchen.
- **Chapter Three, Exam Day:** pick your dish and cook for the Head Chef. Fail twice and you're out.
- **Chapter Four, First Day:** the professor reveal, Zion as TA, and a seafood boil you could sabotage.
- **Epilogue:** an Act One recap, plus the Fail Out of School bad ending.

Choices shift love, friendship, popularity and respect. Check them anytime in the **Journal**.

### Cooking minigames (`game/minigames.rpy`)

| Minigame | How to play |
|---|---|
| Knife Skills | Swipe along the glowing guides, rub to peel, tap to pull seeds. Fast, clean cuts fill the Swagger meter. |
| Seasoning Sync | Ingredients ride a conveyor to the bowl. Press Space or Enter, or tap, on the beat. |
| Heat Control | Hold Space or hold the screen to raise the flame. Keep it in the Perfect Zone. |

All three work with a mouse, a keyboard, or touch.

## Building

1. Install the Ren'Py 8.6 SDK and its web support (`renpy-8.6.2-web.zip`).
2. Run `renpy.sh launcher web_build /path/to/whisked_away --destination out/`.
3. Serve `out/` over HTTP. Opening `index.html` as a file won't work.

The `tools/` folder regenerates the minigame props (`make_props.py`), the original music and sound effects (`make_audio.py`), and the dialogue box and buttons (`make_ui.py`). `tools/devwarp.rpy` is a test-only helper. Copy it into `game/` to start at any label with `#warp=<label>` or to autoplay random branches with `#warp=autoplay`. Remove it again before you ship.
