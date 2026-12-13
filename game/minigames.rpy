## Whisked Away cooking minigames.
##
## Three creator-defined displayables:
##   KnifeGame      quick-time slicing (swipe, rub, tap)
##   SeasoningSync  rhythm game, ingredients ride a conveyor to the bowl
##   HeatControl    hold to raise the flame, keep it in the perfect zone
##
## Each one returns a score from 0 to 100 when it finishes. Run them with
##   call minigame_knife(...)  /  call minigame_season(...)  /  call minigame_heat(...)
## which are defined at the bottom of this file and show the intro card,
## play the game, and leave the score in _return.

default _wa_autotest = False

init -5 python:
    import math
    import random
    import pygame

    WA_INK = "#3b2417"
    WA_CREAM = "#fff1de"
    WA_AMBER = "#ffb347"
    WA_EMBER = "#ff6a2b"
    WA_GOOD = "#ffd36b"
    WA_BAD = "#ff8a7a"

    _wa_text_cache = {}

    def wa_text(s, size=44, color=WA_CREAM, outline=4, font="fonts/Fredoka.ttf", bold=True):
        key = (s, size, color, outline, font, bold)
        t = _wa_text_cache.get(key)
        if t is None:
            t = Text(s, size=size, color=color, font=font, bold=bold,
                     outlines=[(outline, WA_INK, 0, 0)] if outline else [], text_align=0.5)
            if len(_wa_text_cache) > 400:
                _wa_text_cache.clear()
            _wa_text_cache[key] = t
        return t

    def wa_blit(r, d, x, y, st, at, ax=0.5, ay=0.5):
        if isinstance(d, str):
            d = renpy.displayable(d)
        rr = renpy.render(d, 1920, 1080, st, at)
        w, h = rr.get_size()
        r.blit(rr, (int(x - w * ax), int(y - h * ay)))
        return w, h

    def wa_rect(r, color, x, y, w, h, st, at, alpha=1.0):
        if w <= 0 or h <= 0:
            return
        d = Solid(color, xsize=int(w), ysize=int(h))
        if alpha < 1.0:
            d = Transform(d, alpha=alpha)
        rr = renpy.render(d, int(w), int(h), st, at)
        r.blit(rr, (int(x), int(y)))

    def wa_sfx(name, volume=1.0):
        try:
            renpy.sound.play("audio/sfx/%s.ogg" % name, channel="audio", relative_volume=volume)
        except Exception:
            pass

    class WAFloater(object):
        def __init__(self, text, x, y, color, t0, size=46):
            self.text, self.x, self.y, self.color, self.t0, self.size = text, x, y, color, t0, size

    class WAMiniGame(renpy.Displayable):
        """Shared clock, countdown, floaters and finish handling."""

        COUNTDOWN = 2.4
        FINISH_HOLD = 1.6

        def __init__(self, **kw):
            super(WAMiniGame, self).__init__(**kw)
            self.clock = 0.0
            self.last_st = None
            self.floaters = []
            self.finished_at = None
            self.score = 0
            self.result_text = ""
            self.ended = False

        # Our own clock that cannot jump: pauses and context switches are safe.
        def tick(self, st):
            if self.last_st is None or st < self.last_st:
                dt = 0.0
            else:
                dt = min(st - self.last_st, 0.1)
            self.last_st = st
            self.clock += dt
            return dt

        @property
        def t(self):
            return self.clock - self.COUNTDOWN

        def float_text(self, text, x, y, color=WA_GOOD, size=46):
            self.floaters.append(WAFloater(text, x, y, color, self.clock, size))

        def draw_floaters(self, r, st, at):
            keep = []
            for f in self.floaters:
                age = self.clock - f.t0
                if age > 1.0:
                    continue
                keep.append(f)
                a = 1.0 - max(0.0, age - 0.5) * 2
                z = 1.0 + 0.25 * max(0.0, 0.15 - age) / 0.15
                d = Transform(wa_text(f.text, f.size, f.color), alpha=a, zoom=z)
                wa_blit(r, d, f.x, f.y - age * 80, st, at)
            self.floaters = keep

        def draw_countdown(self, r, st, at, title):
            if self.clock < self.COUNTDOWN:
                wa_rect(r, "#1a0e08", 0, 0, 1920, 1080, st, at, 0.35)
                n = int(math.ceil(self.COUNTDOWN - self.clock - 0.4))
                label = "Ready..." if n >= 2 else ("Set..." if n == 1 else "Cook!")
                frac = (self.COUNTDOWN - self.clock) % 1.0
                wa_blit(r, Transform(wa_text(label, 120, WA_AMBER, 6), zoom=1.0 + 0.15 * frac), 960, 520, st, at)
                wa_blit(r, wa_text(title, 48, WA_CREAM), 960, 380, st, at)

        def draw_finish(self, r, st, at):
            if self.finished_at is not None:
                age = self.clock - self.finished_at
                a = min(1.0, age * 3)
                wa_rect(r, "#1a0e08", 0, 0, 1920, 1080, st, at, 0.45 * a)
                wa_blit(r, Transform(wa_text(self.result_text, 110, WA_AMBER, 6), alpha=a), 960, 500, st, at)
                wa_blit(r, Transform(wa_text("%d / 100" % self.score, 56, WA_CREAM), alpha=a), 960, 620, st, at)
                if age >= self.FINISH_HOLD:
                    renpy.timeout(0)

        def finish(self, score):
            if self.finished_at is None:
                self.score = int(max(0, min(100, round(score))))
                self.finished_at = self.clock
                if self.score >= 85:
                    self.result_text = "Chef's kiss!"
                    wa_sfx("fanfare")
                elif self.score >= 60:
                    self.result_text = "Nice!"
                    wa_sfx("ding")
                elif self.score >= 35:
                    self.result_text = "Not bad..."
                    wa_sfx("ding", 0.6)
                else:
                    self.result_text = "Yikes."
                    wa_sfx("miss")

        def check_done(self):
            if self.finished_at is not None and self.clock - self.finished_at >= self.FINISH_HOLD:
                self.ended = True
                return self.score
            return None

        def visit(self):
            return []

    # ------------------------------------------------------------------ knife

    class KnifeGame(WAMiniGame):
        """Swipe along the glowing guide to cut. Rub to peel. Tap to pull seeds.

        ingredients: list of dicts with keys
            name, images (list, one per stage), steps (list of step tuples),
            quip (sister line shown when the ingredient is finished)
        step tuples: ("v", frac)  vertical cut at frac of width
                     ("h", frac)  horizontal cut at frac of height
                     ("rub", n)   rub back and forth n times
                     ("tap", fx, fy) tap a point
        A step may carry an optional last element "stage+" that advances the
        ingredient picture when it succeeds.
        """

        BOARD_X, BOARD_Y = 960, 610
        ING_W, ING_H = 520, 420

        def __init__(self, ingredients, seconds=9.0, title="Knife Skills", **kw):
            super(KnifeGame, self).__init__(**kw)
            self.ings = ingredients
            self.seconds = seconds
            self.title = title
            self.idx = 0
            self.step = 0
            self.stage = 0
            self.ing_start = 0.0
            self.step_start = 0.0
            self.clean = 0
            self.misses = 0
            self.total = sum(len(i["steps"]) for i in ingredients)
            self.swagger = 0.0
            self.cuts = []  # (kind, pos) marks drawn on current ingredient
            self.down = None
            self.rub_dir = 0
            self.rub_last_x = None
            self.rub_count = 0
            self.mouse = (960, 540)
            self.quip = None
            self.quip_t = -10
            self.between = None  # time the next ingredient slides in

        # geometry of the current ingredient
        def ing_rect(self):
            return (self.BOARD_X - self.ING_W / 2, self.BOARD_Y - self.ING_H / 2, self.ING_W, self.ING_H)

        def cur_step(self):
            if self.idx >= len(self.ings):
                return None
            steps = self.ings[self.idx]["steps"]
            if self.step >= len(steps):
                return None
            return steps[self.step]

        def step_target(self, s):
            x, y, w, h = self.ing_rect()
            if s[0] == "v":
                return x + w * s[1]
            if s[0] == "h":
                return y + h * s[1]
            if s[0] == "tap":
                return (x + w * s[1], y + h * s[2])
            return None

        def succeed(self, s):
            fast = (self.t - self.step_start) < 1.6
            self.clean += 1
            self.swagger = min(1.0, self.swagger + (0.14 if fast else 0.06))
            x, y, w, h = self.ing_rect()
            if s[0] in ("v", "h"):
                self.cuts.append((s[0], self.step_target(s)))
                wa_sfx("chop")
            else:
                wa_sfx("pop")
            if s[-1] == "stage+":
                self.stage += 1
            msg = random.choice(["Clean!", "Swagger!", "Crisp!"]) if fast else random.choice(["Clean.", "Nice.", "Got it."])
            self.float_text(msg, self.mouse[0], self.mouse[1] - 40, WA_GOOD)
            self.advance()

        def fail(self, reason="Awkward chunk..."):
            self.misses += 1
            self.swagger = max(0.0, self.swagger - 0.12)
            self.ing_start -= 0.8  # time loss
            self.float_text(reason, self.mouse[0], self.mouse[1] - 40, WA_BAD, 40)
            wa_sfx("miss", 0.7)

        def advance(self):
            self.step += 1
            self.step_start = self.t
            self.rub_count = 0
            self.rub_dir = 0
            self.rub_last_x = None
            if self.step >= len(self.ings[self.idx]["steps"]):
                self.quip = self.ings[self.idx].get("quip")
                self.quip_t = self.t
                self.between = self.t + 1.1

        def next_ingredient(self):
            self.idx += 1
            self.step = 0
            self.stage = 0
            self.cuts = []
            self.between = None
            self.ing_start = self.t
            self.step_start = self.t
            if self.idx >= len(self.ings):
                acc = self.clean / float(max(1, self.total))
                pen = min(0.3, self.misses * 0.04)
                self.finish(100 * (0.72 * acc + 0.28 * self.swagger) - 100 * pen * 0.5)

        def update(self):
            if self.t < 0 or self.finished_at is not None:
                return
            if self.between is not None:
                if self.t >= self.between:
                    self.next_ingredient()
                return
            # out of time on this ingredient: remaining steps are misses
            if self.t - self.ing_start > self.seconds:
                left = len(self.ings[self.idx]["steps"]) - self.step
                self.misses += left
                self.float_text("Too slow!", 960, 330, WA_BAD, 56)
                wa_sfx("miss")
                self.step = len(self.ings[self.idx]["steps"])
                self.quip = None
                self.between = self.t + 0.9

        def render(self, width, height, st, at):
            self.tick(st)
            self.update()
            r = renpy.Render(1920, 1080)
            wa_blit(r, Transform("props/kam/board.png", zoom=1.12), self.BOARD_X + 40, self.BOARD_Y + 10, st, at)

            if self.idx < len(self.ings):
                ing = self.ings[self.idx]
                img = ing["images"][min(self.stage, len(ing["images"]) - 1)]
                slide = 0.0
                if self.between is not None:
                    slide = max(0.0, (self.t - (self.between - 0.5)) / 0.5)
                x, y, w, h = self.ing_rect()
                d = Transform(img, fit="contain", xysize=(self.ING_W, self.ING_H), alpha=1.0 - slide)
                wa_blit(r, d, self.BOARD_X - slide * 400, self.BOARD_Y, st, at)
                # cut marks
                for kind, pos in self.cuts:
                    if kind == "v":
                        wa_rect(r, "#6b3a1f", pos - 3 - slide * 400, y + 30, 6, h - 60, st, at, 0.8 * (1 - slide))
                    else:
                        wa_rect(r, "#6b3a1f", x + 30 - slide * 400, pos - 3, w - 60, 6, st, at, 0.8 * (1 - slide))
                self.draw_guide(r, st, at)
                # ingredient label + timer
                wa_blit(r, wa_text(ing["name"], 52, WA_CREAM), 960, 170, st, at)
                if self.between is None and self.t >= 0:
                    left = max(0.0, self.seconds - (self.t - self.ing_start))
                    frac = left / self.seconds
                    wa_rect(r, "#2a1810", 660, 220, 600, 18, st, at, 0.8)
                    wa_rect(r, WA_AMBER if frac > 0.3 else WA_EMBER, 660, 220, 600 * frac, 18, st, at)

            # swagger meter
            wa_blit(r, wa_text("SWAGGER", 30, WA_AMBER), 160, 300, st, at)
            wa_rect(r, "#2a1810", 130, 330, 60, 500, st, at, 0.85)
            fill = 500 * self.swagger
            wa_rect(r, WA_EMBER, 136, 830 - fill + 6, 48, max(0, fill - 12), st, at)
            wa_blit(r, wa_text("%d/%d" % (self.clean, self.total), 36), 160, 880, st, at)

            # knife follows the pointer while dragging
            if self.down is not None:
                wa_blit(r, Transform("props/kam/knife.png", zoom=0.45, xzoom=-1), self.mouse[0] - 60, self.mouse[1] - 110, st, at)

            # sister quip
            if self.quip and self.t - self.quip_t < 2.2:
                a = min(1.0, (self.t - self.quip_t) * 4)
                wa_rect(r, "#2a1810", 360, 950, 1200, 90, st, at, 0.85 * a)
                wa_blit(r, Transform(wa_text("Sister: " + self.quip, 34, WA_CREAM, 0), alpha=a), 960, 995, st, at)

            self.draw_floaters(r, st, at)
            self.draw_countdown(r, st, at, self.title)
            self.draw_finish(r, st, at)
            renpy.redraw(self, 0)
            return r

        def draw_guide(self, r, st, at):
            s = self.cur_step()
            if s is None or self.between is not None or self.t < 0:
                return
            x, y, w, h = self.ing_rect()
            pulse = 0.55 + 0.45 * math.sin(self.clock * 7)
            if s[0] == "v":
                gx = self.step_target(s)
                for k in range(8):
                    wa_rect(r, WA_GOOD, gx - 4, y + 10 + k * (h - 20) / 8.0, 8, (h - 20) / 8.0 - 14, st, at, pulse)
                wa_blit(r, wa_text("swipe down", 30, WA_GOOD), gx, y - 26, st, at)
            elif s[0] == "h":
                gy = self.step_target(s)
                for k in range(8):
                    wa_rect(r, WA_GOOD, x + 10 + k * (w - 20) / 8.0, gy - 4, (w - 20) / 8.0 - 14, 8, st, at, pulse)
                wa_blit(r, wa_text("swipe across", 30, WA_GOOD), x + w + 110, gy, st, at)
            elif s[0] == "rub":
                wa_blit(r, Transform(wa_text("<<  rub to peel  >>", 44, WA_GOOD), alpha=pulse), 960, y + h / 2, st, at)
                wa_blit(r, wa_text("%d / %d" % (self.rub_count, s[1]), 36), 960, y + h / 2 + 60, st, at)
            elif s[0] == "tap":
                px, py = self.step_target(s)
                wa_blit(r, Transform("props/ring.png", zoom=0.6 + 0.1 * pulse), px, py, st, at)
                wa_blit(r, wa_text(s[3] if len(s) > 3 and s[3] != "stage+" else "tap", 30, WA_GOOD), px, py - 90, st, at)

        def event(self, ev, x, y, st):
            done = self.check_done()
            if done is not None:
                return done
            if ev.type in (pygame.MOUSEMOTION, pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
                self.mouse = (x, y)
            if self.t < 0 or self.finished_at is not None or self.between is not None:
                if ev.type == pygame.MOUSEBUTTONUP:
                    self.down = None
                return None
            s = self.cur_step()
            if s is None:
                return None
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.down = (x, y)
                self.rub_last_x = x
                if s[0] == "tap":
                    px, py = self.step_target(s)
                    if math.hypot(x - px, y - py) < 80:
                        self.succeed(s)
                    else:
                        self.fail("Missed!")
                    self.down = None
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEMOTION and self.down is not None and s[0] == "rub":
                dx = x - self.rub_last_x
                if abs(dx) > 50:
                    d = 1 if dx > 0 else -1
                    if d != self.rub_dir:
                        self.rub_dir = d
                        self.rub_count += 1
                        wa_sfx("rustle", 0.6)
                    self.rub_last_x = x
                if self.rub_count >= s[1]:
                    self.succeed(s)
                    self.down = None
            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1 and self.down is not None:
                x0, y0 = self.down
                self.down = None
                if s[0] == "v":
                    gx = self.step_target(s)
                    dy = abs(y - y0)
                    if dy < 90:
                        return None
                    midx = (x + x0) / 2.0
                    if dy >= self.ING_H * 0.45 and abs(midx - gx) < 55 and abs(x - x0) < 140:
                        self.succeed(s)
                    else:
                        self.fail()
                elif s[0] == "h":
                    gy = self.step_target(s)
                    dx = abs(x - x0)
                    if dx < 90:
                        return None
                    midy = (y + y0) / 2.0
                    if dx >= self.ING_W * 0.45 and abs(midy - gy) < 55 and abs(y - y0) < 140:
                        self.succeed(s)
                    else:
                        self.fail()
                raise renpy.IgnoreEvent()
            return None

    # ---------------------------------------------------------- seasoning sync

    class SeasoningSync(WAMiniGame):
        """Ingredient chips ride a conveyor to the ring over the bowl.
        Hit Space, Enter, or tap/click as each one crosses the ring."""

        HIT_X, LANE_Y = 960, 330
        SPEED = 520.0  # px per second

        def __init__(self, rounds, bpm=100, music="audio/seasoning_groove.ogg", title="Seasoning Sync",
                     perfect=0.09, good=0.18, bowl_fill=None, **kw):
            super(SeasoningSync, self).__init__(**kw)
            self.bowl_fill = bowl_fill
            self.title = title
            self.bpm = bpm
            self.beat = 60.0 / bpm
            self.music = music
            self.perfect_w = perfect
            self.good_w = good
            self.notes = []  # dicts: t, label, state, round
            self.round_titles = []
            lead = 4 * self.beat
            t = lead
            for ri, (rtitle, items, step) in enumerate(rounds):
                self.round_titles.append((t - 2 * self.beat, rtitle))
                for lab in items:
                    self.notes.append(dict(t=t, label=lab, state=None, hit_t=None))
                    t += step * self.beat
                t += 4 * self.beat
            self.end_t = t
            self.music_started = False
            self.perfects = 0
            self.goods = 0
            self.misses = 0
            self.streak = 0
            self.aura = 0.0
            self.sprinkles = []
            self.bowl_bump = -10

        def song_time(self):
            # Prefer the audio clock so the chart stays on the beat.
            pos = renpy.music.get_pos("music")
            if pos is not None and self.music_started:
                # get_pos wraps when the loop restarts
                loops = int(max(0.0, self.t - pos) / self.loop_len + 0.5) if self.loop_len else 0
                return pos + loops * self.loop_len
            return self.t

        def start_music(self):
            if not self.music_started:
                self.music_started = True
                self.loop_len = 32 * self.beat
                renpy.music.play(self.music, channel="music", loop=True, fadein=0.0)

        def judge(self, now):
            best = None
            for n in self.notes:
                if n["state"] is None:
                    d = now - n["t"]
                    if abs(d) <= self.good_w * 1.3:
                        if best is None or abs(d) < abs(now - best["t"]):
                            best = n
            if best is None:
                return
            d = abs(now - best["t"])
            if d <= self.perfect_w:
                best["state"] = "perfect"
                self.perfects += 1
                self.streak += 1
                self.float_text("Perfect!", self.HIT_X, self.LANE_Y - 110, WA_GOOD, 54)
                wa_sfx("shaker_hit")
            elif d <= self.good_w:
                best["state"] = "good"
                self.goods += 1
                self.streak += 1
                self.float_text("Good", self.HIT_X, self.LANE_Y - 110, WA_CREAM, 46)
                wa_sfx("shaker_hit", 0.7)
            else:
                best["state"] = "miss"
                self.misses += 1
                self.streak = 0
                self.float_text("Off beat", self.HIT_X, self.LANE_Y - 110, WA_BAD, 42)
                wa_sfx("miss", 0.5)
                return
            best["hit_t"] = self.clock
            self.bowl_bump = self.clock
            self.aura = min(1.0, self.aura + (0.12 if best["state"] == "perfect" else 0.05))
            for i in range(10):
                self.sprinkles.append([self.HIT_X + random.uniform(-30, 30), self.LANE_Y + 20,
                                       random.uniform(-160, 160), random.uniform(150, 420), self.clock,
                                       random.choice(["#ffd36b", "#ff6a2b", "#fff1de", "#c94f2a"])])

        def update(self, now):
            if self.t >= -0.0:
                self.start_music()
            for n in self.notes:
                if n["state"] is None and now - n["t"] > self.good_w * 1.3:
                    n["state"] = "miss"
                    self.misses += 1
                    self.streak = 0
                    self.aura = max(0.0, self.aura - 0.1)
                    self.float_text("Miss", self.HIT_X - 140, self.LANE_Y - 60, WA_BAD, 40)
            self.aura = max(0.0, self.aura - 0.0015)
            if now > self.end_t and self.finished_at is None:
                n = float(len(self.notes))
                renpy.music.stop("music", fadeout=1.0)
                self.finish(100.0 * (self.perfects + 0.65 * self.goods) / n)

        def render(self, width, height, st, at):
            self.tick(st)
            now = self.song_time() if self.t >= 0 else self.t
            if self.finished_at is None:
                self.update(now)
            r = renpy.Render(1920, 1080)

            # aura and bowl
            bump = max(0.0, 0.12 - (self.clock - self.bowl_bump)) / 0.12
            wa_blit(r, Transform("props/glow.png", zoom=2.2 + 0.6 * self.aura, alpha=0.25 + 0.7 * self.aura), 960, 820, st, at)
            if self.bowl_fill:
                fill_alpha = min(1.0, 0.35 + (self.perfects + self.goods) / float(max(1, len(self.notes))))
                wa_blit(r, Transform(self.bowl_fill, zoom=0.55 + 0.05 * bump, alpha=fill_alpha), 960, 730, st, at)
            wa_blit(r, Transform("props/bowl.png", zoom=1.0 + 0.05 * bump), 960, 850, st, at)

            # sprinkles fall into bowl
            keep = []
            for sp in self.sprinkles:
                age = self.clock - sp[4]
                if age < 1.0:
                    keep.append(sp)
                    px = sp[0] + sp[2] * age
                    py = sp[1] + sp[3] * age + 500 * age * age
                    if py < 760:
                        wa_rect(r, sp[5], px, py, 12, 12, st, at)
            self.sprinkles = keep

            # conveyor belt
            wa_rect(r, "#2a1810", 0, self.LANE_Y - 60, 1920, 120, st, at, 0.75)
            off = (self.clock * self.SPEED) % 120
            for k in range(18):
                wa_rect(r, "#4a2c1c", 1920 - (k * 120 + off), self.LANE_Y + 52, 60, 8, st, at)
            # beat pulse on ring
            if self.t >= 0:
                ph = (now % self.beat) / self.beat
                rz = 0.62 + 0.08 * max(0.0, 1 - ph * 4)
            else:
                rz = 0.62
            wa_blit(r, Transform("props/ring.png", zoom=rz), self.HIT_X, self.LANE_Y, st, at)

            # notes
            for n in self.notes:
                dt = n["t"] - now
                x = self.HIT_X + dt * self.SPEED
                if n["state"] in ("perfect", "good"):
                    age = self.clock - n["hit_t"]
                    if age < 0.35:
                        y = self.LANE_Y + age * 1300
                        wa_blit(r, Transform(self.chip(n["label"]), alpha=1 - age / 0.35, zoom=1 - age), self.HIT_X, y, st, at)
                    continue
                if x < -200 or x > 2100:
                    continue
                a = 0.4 if n["state"] == "miss" else 1.0
                wa_blit(r, Transform(self.chip(n["label"]), alpha=a), x, self.LANE_Y, st, at)

            # round title
            for t0, title in self.round_titles:
                if t0 - 1 <= now <= t0 + 2.5:
                    a = min(1.0, (now - t0 + 1)) * min(1.0, (t0 + 2.5 - now))
                    wa_blit(r, Transform(wa_text(title, 54, WA_AMBER), alpha=max(0, a)), 960, 150, st, at)

            hits = self.perfects + self.goods
            wa_blit(r, wa_text("%d / %d" % (hits, len(self.notes)), 40), 1760, 120, st, at)
            if self.streak >= 3:
                wa_blit(r, wa_text("x%d groove" % self.streak, 40, WA_GOOD), 1760, 180, st, at)
            wa_blit(r, wa_text("Space / Enter / tap on the beat", 30, WA_CREAM, 3), 960, 1040, st, at)

            self.draw_floaters(r, st, at)
            self.draw_countdown(r, st, at, self.title)
            self.draw_finish(r, st, at)
            renpy.redraw(self, 0)
            return r

        _chips = {}

        def chip(self, label):
            c = self._chips.get(label)
            if c is None:
                w = max(150, 24 * len(label) + 60)
                icon = WA_ICONS.get(label)
                parts = [Frame("props/chip.png", 34, 34, xysize=(w, 72)),
                         Text(label, size=32, color=WA_INK, font="fonts/Fredoka.ttf", bold=True, xalign=0.5, yalign=0.5)]
                if icon:
                    parts.append(Transform(icon, fit="contain", xysize=(110, 110), xalign=0.5, ypos=-118))
                c = Fixed(*parts, xysize=(w, 72))
                self._chips[label] = c
            return c

        def event(self, ev, x, y, st):
            done = self.check_done()
            if done is not None:
                return done
            if self.t < 0 or self.finished_at is not None:
                return None
            hit = False
            if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER) and not getattr(ev, "repeat", False):
                hit = True
            elif ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                hit = True
            if hit:
                self.judge(self.song_time())
                raise renpy.IgnoreEvent()
            if ev.type == pygame.KEYUP and ev.key in (pygame.K_SPACE, pygame.K_RETURN, pygame.K_KP_ENTER):
                raise renpy.IgnoreEvent()
            return None

    # ------------------------------------------------------------ heat control

    class HeatControl(WAMiniGame):
        """Hold Space or hold the mouse/touch to turn up the flame.
        Keep the heat marker inside the moving Perfect Zone until the dish is done."""

        MX, MY, MH = 1500, 200, 680  # meter left, top, height

        def __init__(self, rounds, zone=0.24, wander=0.55, need=8.0, limit=22.0, title="Heat Control", **kw):
            super(HeatControl, self).__init__(**kw)
            self.rounds = rounds  # list of (label, raw_img, golden_img)
            self.title = title
            self.zone_h = zone
            self.wander = wander
            self.need = need
            self.limit = limit
            self.ri = 0
            self.reset_round()
            self.round_scores = []
            self.held_mouse = False
            self.held_key = False
            self.pause_until = 0.0

        def reset_round(self):
            self.heat = 0.15
            self.vel = 0.0
            self.zone = 0.45
            self.zone_target = 0.5
            self.zone_next = 0.0
            self.progress = 0.0
            self.round_t0 = None
            self.burn = 0.0
            self.outside = 0.0
            self.sizzle_level = -1

        def held(self):
            return self.held_mouse or self.held_key

        def update(self, dt):
            if self.t < 0 or self.finished_at is not None or self.t < self.pause_until:
                return
            if self.round_t0 is None:
                self.round_t0 = self.t
                renpy.music.play("audio/sfx/sizzle_loop.ogg", channel="sizzle", loop=True, fadein=0.3)
            rt = self.t - self.round_t0
            # flame physics
            acc = 2.2 if self.held() else -1.7
            self.vel = max(-1.2, min(1.2, self.vel + acc * dt))
            self.heat += self.vel * dt
            if self.heat < 0:
                self.heat, self.vel = 0.0, 0.0
            if self.heat > 1:
                self.heat, self.vel = 1.0, 0.0
            # zone wanders
            if self.t >= self.zone_next:
                lo = self.zone_h / 2 + 0.04
                self.zone_target = random.uniform(lo, 1 - lo)
                self.zone_next = self.t + random.uniform(0.9, 1.8) / max(0.3, self.wander)
            self.zone += (self.zone_target - self.zone) * min(1.0, dt * 1.6 * self.wander)
            inside = abs(self.heat - self.zone) <= self.zone_h / 2
            if inside:
                self.progress += dt / self.need
            else:
                self.progress = max(0.0, self.progress - dt / self.need * 0.35)
                self.outside += dt
                if self.heat > self.zone:
                    self.burn += dt
            # sizzle volume follows heat
            lvl = int(self.heat * 10)
            if lvl != self.sizzle_level:
                self.sizzle_level = lvl
                renpy.music.set_volume(0.25 + 0.75 * self.heat, delay=0.1, channel="sizzle")
            if self.progress >= 1.0 or rt >= self.limit:
                time_frac = min(1.0, rt / self.limit)
                if self.progress >= 1.0:
                    sc = 100 - 45 * max(0.0, (time_frac - self.need / self.limit)) - min(25, self.burn * 4)
                    golden = self.outside < 1.0
                    if golden:
                        sc = 100
                        self.float_text("Golden Sear Bonus!", 960, 260, WA_GOOD, 60)
                        wa_sfx("fanfare", 0.7)
                    else:
                        self.float_text("Done!", 960, 260, WA_GOOD, 60)
                        wa_sfx("ding")
                else:
                    sc = 70 * self.progress - min(20, self.burn * 3)
                    self.float_text("Overcooked..." if self.burn > 3 else "Undercooked...", 960, 260, WA_BAD, 56)
                    wa_sfx("miss")
                self.round_scores.append(max(0, sc))
                self.ri += 1
                if self.ri >= len(self.rounds):
                    renpy.music.stop("sizzle", fadeout=0.6)
                    self.finish(sum(self.round_scores) / float(len(self.round_scores)))
                else:
                    renpy.music.stop("sizzle", fadeout=0.4)
                    self.reset_round()
                    self.pause_until = self.t + 1.4

        def render(self, width, height, st, at):
            dt = self.tick(st)
            self.update(dt)
            r = renpy.Render(1920, 1080)
            ri = min(self.ri, len(self.rounds) - 1)
            label, raw, golden = self.rounds[ri]

            # burner grate, flames, then the pan sitting on top
            wa_rect(r, "#1a120e", 560, 905, 600, 22, st, at)
            flick = 0.08 * math.sin(self.clock * 23) + 0.05 * math.sin(self.clock * 37)
            fz = 0.2 + 0.75 * self.heat
            for k, fx in enumerate((620, 700, 780, 860, 940, 1020, 1100)):
                z = fz * (1 + flick * (1 if k % 2 else -1)) * (0.85 if k in (0, 6) else 1.0)
                wa_blit(r, Transform("props/flame.png", zoom=z, alpha=0.95), fx, 912, st, at, 0.5, 1.0)
            wa_blit(r, "props/pan.png", 960, 720, st, at)
            prog = min(1.0, self.progress) if self.round_t0 is not None else 0.0
            wa_blit(r, Transform(raw, fit="contain", xysize=(440, 220)), 820, 705, st, at)
            wa_blit(r, Transform(golden, fit="contain", xysize=(440, 220), alpha=prog), 820, 705, st, at)
            if self.burn > 2.5:
                wa_blit(r, Transform(Solid("#000"), xysize=(440, 170), alpha=min(0.5, (self.burn - 2.5) * 0.1)), 820, 705, st, at)
            # steam when it's hot
            if self.heat > 0.55:
                for k in range(3):
                    ph = (self.clock * 0.7 + k / 3.0) % 1.0
                    wa_blit(r, Transform("props/glow.png", zoom=0.35 + 0.3 * ph, alpha=(1 - ph) * 0.35 * self.heat, matrixcolor=TintMatrix("#ffffff") * SaturationMatrix(0.0)), 760 + k * 90, 600 - ph * 220, st, at)

            # meter
            mx, my, mh = self.MX, self.MY, self.MH
            wa_rect(r, "#ffb347", mx - 14, my - 14, 148, mh + 28, st, at, 0.9)
            wa_rect(r, "#2a1810", mx - 10, my - 10, 140, mh + 20, st, at, 1.0)
            zy = my + mh * (1 - self.zone) - mh * self.zone_h / 2
            inside = abs(self.heat - self.zone) <= self.zone_h / 2
            wa_rect(r, "#ffd36b" if inside else "#c98a3a", mx, zy, 120, mh * self.zone_h, st, at, 0.65 if inside else 0.45)
            wa_blit(r, wa_text("PERFECT", 22, WA_INK, 0), mx + 60, zy + 18, st, at)
            hy = my + mh * (1 - self.heat)
            wa_rect(r, WA_EMBER, mx - 20, hy - 7, 160, 14, st, at)
            wa_blit(r, wa_text("HOT", 28, WA_EMBER), mx + 60, my - 40, st, at)
            wa_blit(r, wa_text("LOW", 28, WA_AMBER), mx + 60, my + mh + 40, st, at)
            # progress
            wa_rect(r, "#ffb347", mx + 146, my - 4, 44, mh + 8, st, at, 0.9)
            wa_rect(r, "#2a1810", mx + 150, my, 36, mh, st, at, 1.0)
            wa_blit(r, wa_text("DONE", 24, "#7ccf6a"), mx + 168, my - 40, st, at)
            pf = mh * min(1.0, self.progress)
            wa_rect(r, "#7ccf6a", mx + 154, my + mh - pf, 28, pf, st, at)

            wa_blit(r, wa_text(label, 52, WA_CREAM), 900, 150, st, at)
            if self.round_t0 is not None and self.finished_at is None:
                left = max(0.0, self.limit - (self.t - self.round_t0))
                wa_blit(r, wa_text("%0.0fs" % left, 40, WA_AMBER), 900, 215, st, at)
            wa_blit(r, wa_text("Hold Space or hold the screen to turn up the heat", 30, WA_CREAM, 3), 900, 1040, st, at)

            self.draw_floaters(r, st, at)
            self.draw_countdown(r, st, at, self.title)
            self.draw_finish(r, st, at)
            renpy.redraw(self, 0)
            return r

        def event(self, ev, x, y, st):
            done = self.check_done()
            if done is not None:
                return done
            if ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1:
                self.held_mouse = True
                raise renpy.IgnoreEvent()
            if ev.type == pygame.MOUSEBUTTONUP and ev.button == 1:
                self.held_mouse = False
                raise renpy.IgnoreEvent()
            if ev.type == pygame.KEYDOWN and ev.key == pygame.K_SPACE:
                self.held_key = True
                raise renpy.IgnoreEvent()
            if ev.type == pygame.KEYUP and ev.key == pygame.K_SPACE:
                self.held_key = False
                raise renpy.IgnoreEvent()
            return None

    # ------------------------------------------------------------ ingredient sets

    def wa_onion():
        return dict(name="Onion", images=["props/onion.png", "props/onion_peeled.png"],
                    steps=[("h", 0.12), ("h", 0.9), ("rub", 4, "stage+"), ("v", 0.3), ("v", 0.5), ("v", 0.7)],
                    quip="Don't cry. The onion's the one suffering here.")

    def wa_pepper():
        return dict(name="Bell Pepper", images=["props/pepper.png", "props/pepper_open.png", "props/pepper_clean.png"],
                    steps=[("h", 0.2, "stage+"), ("tap", 0.5, 0.25, "pull the seeds", "stage+"), ("v", 0.5), ("v", 0.3), ("v", 0.7)],
                    quip="Sharp and steady, like your ex's texts. Unread.")

    def wa_chicken():
        return dict(name="Chicken", images=["props/kam/chicken.png"],
                    steps=[("v", 0.2), ("v", 0.35), ("v", 0.5), ("v", 0.65), ("v", 0.8)],
                    quip="Perfect cuts. Colonel who?")

    WA_ICONS = {
        "Olive Oil": "props/kam/oil.png", "Salt": "props/kam/salt.png", "Pepper": "props/kam/pepper_shaker.png",
        "Garlic": "props/kam/garlic.png", "Onion Powder": "props/kam/onion_powder.png", "Chili": "props/kam/chili.png",
        "Chili Flakes": "props/kam/chili.png", "Cayenne": "props/kam/chili.png", "Paprika": "props/kam/paprika_dust.png",
        "Old Bay": "props/kam/spice_grains.png", "Cajun": "props/kam/chili.png", "Butter": None,
    }

    def wa_beef():
        return dict(name="Beef Tenderloin", images=["props/dish/beef_raw.png"],
                    steps=[("h", 0.5), ("v", 0.15), ("v", 0.85)],
                    quip=None)

    def wa_shrimp():
        return dict(name="Shrimp", images=["props/dish/shrimp_raw.png"],
                    steps=[("v", 0.3), ("v", 0.5), ("v", 0.7), ("tap", 0.5, 0.5, "devein")],
                    quip=None)

    def wa_corn():
        return dict(name="Corn", images=["props/dish/corn.png"],
                    steps=[("h", 0.25), ("h", 0.5), ("h", 0.75)],
                    quip=None)

    def wa_mushroom():
        return dict(name="Mushrooms", images=["props/dish/mushrooms.png"],
                    steps=[("v", 0.3), ("v", 0.5), ("v", 0.7)],
                    quip=None)

screen minigame_screen(game):
    modal True
    zorder 50
    add Solid("#1a0e08cc")
    add game
    key "game_menu" action NullAction()
    key "rollback" action NullAction()
    key "rollforward" action NullAction()
    key "hide_windows" action NullAction()
    key "skip" action NullAction()
    key "toggle_skip" action NullAction()

screen minigame_intro(title, desc, controls):
    modal True
    zorder 60
    add Solid("#1a0e08d9")
    frame:
        style "wa_card"
        xalign 0.5 yalign 0.5
        vbox:
            spacing 26
            xsize 1000
            text title style "wa_card_title"
            text desc style "wa_card_body"
            text controls style "wa_card_controls"
            textbutton "Let's cook" style "wa_big_button" action Return(True) xalign 0.5
    key "K_SPACE" action Return(True)
    key "K_RETURN" action Return(True)

screen minigame_result(dish_img, score, comment, judge="Chef"):
    if _wa_autotest:
        timer 0.3 action Return(True)
    modal True
    zorder 60
    add Solid("#2a1810")
    add "props/glow.png" xalign 0.5 yalign 0.45 zoom 3.5 alpha 0.35
    add "props/plate.png" xalign 0.5 yalign 0.48 zoom 0.85
    add dish_img xalign 0.5 yalign 0.46 zoom 0.95
    hbox:
        xalign 0.5 ypos 40
        spacing 40
        for i, cutoff in enumerate((35, 60, 85)):
            if score >= cutoff:
                add "props/star_full.png" at wa_star_pop(i * 0.35)
            else:
                add "props/star_empty.png"
    frame:
        style "wa_card"
        xalign 0.5 yalign 0.96
        xsize 1100
        vbox:
            spacing 10
            text judge style "wa_card_name"
            text comment style "wa_card_body"
            text "Score: [score]/100" style "wa_card_controls"
    timer 0.3 action NullAction()
    key "dismiss" action Return(True)

transform wa_star_pop(d=0.0):
    zoom 0.0
    pause d
    easein_back 0.35 zoom 1.0

style wa_card is frame:
    background Frame(Solid("#2a1810ee"), 0, 0)
    padding (60, 46)
style wa_card_title is text:
    font "fonts/Fredoka.ttf"
    bold True
    size 72
    color "#ffb347"
    outlines [(4, "#3b2417", 0, 0)]
    xalign 0.5
style wa_card_name is wa_card_title:
    size 44
    xalign 0.0
style wa_card_body is text:
    font "fonts/Telegraf.otf"
    size 36
    color "#fff1de"
    xalign 0.5
    text_align 0.5
style wa_card_controls is wa_card_body:
    size 30
    color "#ffd36b"
style wa_big_button is button:
    background Frame(Solid("#ff6a2b"), 0, 0)
    hover_background Frame(Solid("#ffb347"), 0, 0)
    padding (60, 22)
style wa_big_button_text is text:
    font "fonts/Fredoka.ttf"
    bold True
    size 44
    color "#fff1de"
    hover_color "#3b2417"

## Labels that wrap each minigame. Each returns a score 0-100 in _return.

label minigame_knife(ings, seconds=9.0, title="Knife Skills"):
    if _wa_autotest:
        return renpy.random.randint(10, 100)
    $ quick_menu = False
    window hide
    call screen minigame_intro(title, "Quick-time slicing. Fast, clean cuts fill your Swagger meter. Miss the line and you get awkward chunks and lose time.", "Swipe along the glowing guides. Rub back and forth to peel. Tap the ring to pull seeds.")
    call screen minigame_screen(KnifeGame(ings, seconds=seconds, title=title))
    $ quick_menu = True
    return _return

label minigame_season(rounds, bpm=100, title="Seasoning Sync", perfect=0.09, good=0.18, bowl_fill=None):
    if _wa_autotest:
        return renpy.random.randint(10, 100)
    $ quick_menu = False
    window hide
    $ _wa_prev_music = renpy.music.get_playing("music")
    $ renpy.music.stop("music", fadeout=0.8)
    call screen minigame_intro(title, "Ingredients float over the bowl like a sushi conveyor belt. Add each one right on the beat. Perfect timing builds a glowing aura of flavor.", "Press Space or Enter, or tap, when an ingredient crosses the ring.")
    call screen minigame_screen(SeasoningSync(rounds, bpm=bpm, title=title, perfect=perfect, good=good, bowl_fill=bowl_fill))
    $ _season_score = _return
    if _wa_prev_music:
        $ renpy.music.play(_wa_prev_music, channel="music", loop=True, fadein=1.5)
    $ quick_menu = True
    return _season_score

label minigame_heat(rounds, zone=0.24, wander=0.55, need=8.0, limit=22.0, title="Heat Control"):
    if _wa_autotest:
        return renpy.random.randint(10, 100)
    $ quick_menu = False
    window hide
    call screen minigame_intro(title, "Keep the flame in the Perfect Zone until the dish is done. Too hot and it burns. Too low and nothing happens. Stay in the zone the whole time for a Golden Sear Bonus.", "Hold Space, or hold the mouse or your finger on the screen, to raise the heat. Let go to lower it.")
    call screen minigame_screen(HeatControl(rounds, zone=zone, wander=wander, need=need, limit=limit, title=title))
    $ quick_menu = True
    return _return
