## Step-based cooking minigames from the Figma board.
##
## StepGame plays a list of short steps, each using one of the core
## mechanics: drag (drag an item to one or more stations), tap, circle
## (stir or shape in circles), knead (tap on the beat), swipe (roll out),
## sprinkle (shake over a region), flip (radial melt meter), slice,
## timing (lock in on a bar) and juggle (several cook timers at once).
##
## Kitchen Prep, Make Dough, Roll Out Dough and Cheese Crust Perfection are
## all built from these steps. Run one with
##   call minigame_steps(title, desc, controls, steps)
## and the score (0-100) is left in _return.

init -4 python:

    PREP = "props/prep/"

    def wa_fit(img, w, h, **kw):
        return Transform(img, fit="contain", xysize=(int(w), int(h)), **kw)

    _wa_dot_cache = {}

    def wa_dot(color, size):
        key = (color, int(size))
        d = _wa_dot_cache.get(key)
        if d is None:
            d = Transform(PREP + "dot.png", xysize=(int(size), int(size)), matrixcolor=TintMatrix(color))
            if len(_wa_dot_cache) > 200:
                _wa_dot_cache.clear()
            _wa_dot_cache[key] = d
        return d

    def _ang_diff(a, b):
        d = a - b
        while d > math.pi:
            d -= 2 * math.pi
        while d < -math.pi:
            d += 2 * math.pi
        return d

    class StepGame(WAMiniGame):

        GAP = 1.1  # pause between steps

        def __init__(self, steps, title="Kitchen", judge="Sister", **kw):
            super(StepGame, self).__init__(**kw)
            self.steps = steps
            self.title = title
            self.judge = judge
            self.si = 0
            self.step_scores = []
            self.layers = []
            self.quip = None
            self.quip_t = -10.0
            self.next_at = 0.0
            self.mouse = (960, 540)
            self.down = False
            self.puffs = []
            self.begin_step()

        # ---------------------------------------------------------- helpers

        @property
        def step(self):
            return self.steps[min(self.si, len(self.steps) - 1)]

        def say(self, line):
            if line:
                self.quip = line
                self.quip_t = self.clock

        def puff(self, x, y, color="#ffffff"):
            self.puffs.append((x, y, self.clock, color))

        def begin_step(self):
            s = self.step
            self.st0 = None
            self.mistakes = 0
            self.done_at = None
            if "layers" in s:
                self.layers = list(s["layers"])
            k = s["kind"]
            if k == "drag":
                self.items = []
                for it in s["items"]:
                    self.items.append(dict(it, x=it["start"][0], y=it["start"][1], leg=0, done=False))
                self.grab = None
                self.order_i = 0
            elif k == "tap":
                self.taps = 0
                self.full_at = None
                self.wobble_t = -10
            elif k == "circle":
                self.turned = 0.0
                self.last_ang = None
            elif k == "knead":
                self.beat_i = 0
                self.beat_hits = []
                self.judged = set()
                self.squash_t = -10
            elif k == "swipe":
                self.sw_i = 0
                self.sw_scores = []
                self.sw_last = None
                self.sw_start = None
                self.sw_stroke = None
                self.sx, self.sy = 0.38, 0.38
                self.tilt = 0.0
                self.pin_t = -10
                self.pin_dir = "up"
            elif k == "sprinkle":
                self.cover = 0.0
                self.motes = []
                self.said_extra = False
            elif k == "flip":
                self.flip_i = 0
                self.flip_scores = []
                self.needle = 0.0
                self.flip_anim = -10
                self.melt = 0.0
            elif k == "slice":
                self.cuts = []
                self.sl_start = None
            elif k == "timing":
                self.tm_i = 0
                self.tm_scores = []
                self.needle = 0.0
                self.tm_pause = -10
                self.tm_zone = s.get("zone", 0.7)
            elif k == "juggle":
                self.jg = []
                for i, it in enumerate(s["items"]):
                    self.jg.append(dict(it, fill=0.0, out=None, delay=it.get("delay", i * 1.1)))

        def step_t(self):
            return 0.0 if self.st0 is None else self.t - self.st0

        def complete_step(self, score):
            if self.done_at is not None:
                return
            self.done_at = self.t
            self.step_scores.append(max(0, min(100, score)))
            s = self.step
            if s["kind"] == "sprinkle":
                cx, cy = s["center"]
                R = s.get("radius", 230)
                self.layers.append((s["overlay"], cx, cy, R * 2, R * 2))
            self.say(self.step.get("quip"))
            if self.si + 1 >= len(self.steps):
                self.next_at = self.t + self.GAP + 0.6
            else:
                self.next_at = self.t + self.GAP
                wa_sfx("ding", 0.7)

        def time_score(self, par):
            over = max(0.0, self.step_t() - par)
            return 100 - over * 5 - self.mistakes * 12

        def mistake(self, text, x, y):
            self.mistakes += 1
            self.float_text(text, x, y - 80, WA_BAD, 44)
            self.puff(x, y)
            wa_sfx("miss", 0.6)

        # ---------------------------------------------------------- update

        def update(self, dt):
            if self.t < 0 or self.finished_at is not None:
                return
            if self.done_at is not None:
                if self.t >= self.next_at:
                    if self.si + 1 >= len(self.steps):
                        self.finish(sum(self.step_scores) / float(len(self.step_scores)))
                    else:
                        self.si += 1
                        self.begin_step()
                return
            if self.st0 is None:
                self.st0 = self.t
            s = self.step
            k = s["kind"]
            st = self.step_t()
            if k == "tap" and self.full_at is not None and self.t - self.full_at > 0.9:
                self.complete_step(self.time_score(s.get("par", 3.0)))
            elif k == "knead":
                period = s.get("period", 0.7)
                lead = 1.4
                n = s.get("beats", 8)
                # metronome cue and missed beats
                while self.beat_i < n and st >= lead + self.beat_i * period:
                    wa_sfx("shaker_hit", 0.5)
                    self.beat_i += 1
                for b in range(n):
                    bt = lead + b * period
                    if b not in self.judged and st > bt + 0.3:
                        self.judged.add(b)
                        self.beat_hits.append(0)
                        self.float_text("Miss", 960, 380, WA_BAD, 44)
                if len(self.judged) >= n:
                    self.complete_step(sum(self.beat_hits) / float(n))
            elif k == "flip":
                if self.t - self.flip_anim > 0.7:
                    self.needle += dt / s.get("dur", 2.8)
                    self.melt = min(1.0, self.melt + dt / (s.get("dur", 2.8) * s.get("flips", 2)) * 0.9)
                    if self.needle >= 1.0:
                        self.register_flip()
            elif k == "sprinkle":
                if self.cover >= s.get("over", 1.3):
                    self.complete_step(90)
            elif k == "timing":
                if self.t - self.tm_pause > 0.8:
                    self.needle += dt / s.get("dur", 2.6)
                    if self.needle >= 1.0:
                        self.register_timing(late=True)
            elif k == "juggle":
                for it in self.jg:
                    if it["out"] is not None:
                        continue
                    if st < it["delay"]:
                        continue
                    it["fill"] += dt / it.get("cook", 4.0)
                    if it["fill"] >= 1.0:
                        it["fill"] = 1.0
                        it["out"] = 0
                        self.float_text(it.get("burnt", "Overcooked!"), it["pos"][0], it["pos"][1] - 120, WA_BAD, 40)
                        self.puff(it["pos"][0], it["pos"][1], "#6b6b6b")
                        wa_sfx("miss", 0.6)
                        if s.get("burn_quip"):
                            self.say(s["burn_quip"])
                if all(it["out"] is not None for it in self.jg):
                    self.complete_step(sum(it["out"] for it in self.jg) / float(len(self.jg)))

        # ---------------------------------------------------------- render

        def render(self, width, height, st, at):
            dt = self.tick(st)
            self.update(dt)
            r = renpy.Render(1920, 1080)
            s = self.step
            k = s["kind"]

            for img, x, y, w, h in s.get("scene", []):
                wa_blit(r, wa_fit(img, w, h), x, y, st, at)

            getattr(self, "draw_" + k)(r, st, at, s)
            if k != "drag":
                self.draw_front(r, st, at, s)

            # puffs (flour/steam bursts)
            keep = []
            for (px, py, t0, col) in self.puffs:
                age = self.clock - t0
                if age < 0.6:
                    keep.append((px, py, t0, col))
                    wa_blit(r, Transform("props/glow.png", zoom=0.3 + age * 1.2, alpha=(1 - age / 0.6) * 0.8, matrixcolor=TintMatrix(col) * SaturationMatrix(0.0)), px, py, st, at)
            self.puffs = keep

            # header
            if self.finished_at is None and self.t >= 0:
                wa_blit(r, wa_text(s["prompt"], 46, WA_CREAM), 960, 110, st, at)
                wa_blit(r, wa_text("Step %d of %d" % (min(self.si + 1, len(self.steps)), len(self.steps)), 28, WA_AMBER, 3), 960, 50, st, at)
                if s.get("hint"):
                    wa_blit(r, wa_text(s["hint"], 30, WA_GOOD, 3), 960, 1040, st, at)

            # sister's line
            qa = self.clock - self.quip_t
            if self.quip and qa < 3.2:
                a = min(1.0, qa * 5, (3.2 - qa) * 3)
                box = renpy.Render(1920, 1080)
                wa_rect(box, "#2a1810", 360, 858, 1200, 130, st, at, 0.94)
                wa_rect(box, WA_AMBER, 360, 858, 10, 130, st, at)
                wa_blit(box, wa_text(self.judge, 34, WA_AMBER, 3), 400, 892, st, at, 0.0, 0.5)
                wa_blit(box, Text(self.quip, size=34, color=WA_CREAM, font="fonts/Telegraf.otf", xmaximum=1100), 400, 950, st, at, 0.0, 0.5)
                r.blit(renpy.render(Transform(box_disp(box), alpha=a), 1920, 1080, st, at), (0, 0))

            self.draw_floaters(r, st, at)
            self.draw_countdown(r, st, at, self.title)
            self.draw_finish(r, st, at)
            renpy.redraw(self, 0)
            return r

        def draw_front(self, r, st, at, s):
            for img, x, y, w, h in s.get("front", []):
                wa_blit(r, wa_fit(img, w, h), x, y, st, at)

        # drag ---------------------------------------------------------
        def item_target(self, it):
            path = it["path"]
            if it["leg"] >= len(path):
                return None
            return self.step["targets"][path[it["leg"]]]

        def draw_drag(self, r, st, at, s):
            for tid, tg in s["targets"].items():
                x, y = tg["pos"]
                w, h = tg["size"]
                if tg.get("img"):
                    wa_blit(r, wa_fit(tg["img"], w, h), x, y, st, at)
                if tg.get("label"):
                    wa_blit(r, wa_text(tg["label"], 28, WA_AMBER, 3), x, y + h / 2 + 24, st, at)
            # highlight where the held item should go
            if self.grab is not None:
                tg = self.item_target(self.items[self.grab])
                if tg is not None:
                    x, y = tg["pos"]
                    w, h = tg["size"]
                    pulse = 0.25 + 0.15 * math.sin(self.clock * 8)
                    wa_blit(r, Transform("props/glow.png", xysize=(int(w * 1.3), int(h * 1.3)), alpha=pulse), x, y, st, at)
            for img, x, y, w, h in self.layers:
                wa_blit(r, wa_fit(img, w, h), x, y, st, at)
            self.draw_front(r, st, at, s)
            order = [i for i in range(len(self.items)) if i != self.grab]
            if self.grab is not None:
                order.append(self.grab)
            for i in order:
                it = self.items[i]
                w, h = it.get("size", (220, 200))
                if it["done"]:
                    if not (it.get("vanish") or it.get("place")):
                        wa_blit(r, wa_fit(it["img"], w * 0.85, h * 0.85), it["x"], it["y"], st, at)
                    continue
                z = 1.12 if i == self.grab else 1.0
                if self.grab is None and self.done_at is None and self.is_next(i):
                    wa_blit(r, Transform("props/glow.png", xysize=(int(w * 1.2), int(h * 1.2)), alpha=0.18 + 0.1 * math.sin(self.clock * 5)), it["x"], it["y"], st, at)
                wa_blit(r, wa_fit(it["img"], w * z, h * z), it["x"], it["y"], st, at)
                if it.get("name") and i != self.grab and it["leg"] == 0:
                    wa_blit(r, wa_text(it["name"], 26, WA_CREAM, 3), it["x"], it["y"] + h / 2 + 18, st, at)

        def is_next(self, i):
            if not self.step.get("ordered"):
                return not self.items[i]["done"]
            undone = [j for j, it in enumerate(self.items) if not it["done"]]
            return bool(undone) and undone[0] == i

        def drag_down(self, x, y):
            best, bd = None, 1e9
            for i, it in enumerate(self.items):
                if it["done"]:
                    continue
                w, h = it.get("size", (220, 200))
                if abs(x - it["x"]) < w / 2 + 20 and abs(y - it["y"]) < h / 2 + 20:
                    d = math.hypot(x - it["x"], y - it["y"])
                    if d < bd:
                        best, bd = i, d
            if best is None:
                return
            if self.step.get("ordered") and not self.is_next(best):
                self.mistake("Not yet!", x, y)
                return
            self.grab = best
            it = self.items[best]
            self.grab_off = (it["x"] - x, it["y"] - y)
            self.grab_home = (it["x"], it["y"])
            wa_sfx("rustle", 0.6)

        def drag_up(self, x, y):
            if self.grab is None:
                return
            it = self.items[self.grab]
            self.grab = None
            tg = self.item_target(it)
            hit = None
            for tid, t in self.step["targets"].items():
                tx, ty = t["pos"]
                tw, th = t["size"]
                if abs(it["x"] - tx) < tw / 2 + 50 and abs(it["y"] - ty) < th / 2 + 50:
                    hit = t
                    break
            if hit is None:
                it["x"], it["y"] = self.grab_home
                return
            if hit is not tg:
                it["x"], it["y"] = self.grab_home
                self.mistake(it.get("wrong", "Wrong spot!"), hit["pos"][0], hit["pos"][1])
                return
            # correct leg
            tx, ty = tg["pos"]
            it["x"], it["y"] = tx + it.get("dx", 0), ty + it.get("dy", -10)
            it["leg"] += 1
            wa_sfx("pop")
            verb = tg.get("verb")
            if verb:
                self.float_text(verb, tx, ty - tg["size"][1] / 2 - 20, WA_GOOD, 40)
            if tg.get("puff"):
                self.puff(tx, ty, tg["puff"])
            if it["leg"] >= len(it["path"]):
                it["done"] = True
                place = it.get("place")
                if place:
                    self.layers.append(place)
                if it.get("say"):
                    self.say(it["say"])
                if all(i2["done"] for i2 in self.items):
                    self.complete_step(self.time_score(self.step.get("par", 3.5 * len(self.items))))

        # tap ----------------------------------------------------------
        def draw_tap(self, r, st, at, s):
            for img, x, y, w, h in self.layers:
                wa_blit(r, wa_fit(img, w, h), x, y, st, at)
            x, y = s["pos"]
            w, h = s.get("size", (260, 260))
            age = self.clock - self.wobble_t
            rot = 18 * math.sin(age * 30) * max(0.0, 1 - age * 4) if age < 0.3 else 0
            wa_blit(r, wa_fit(s["img"], w, h, rotate=rot), x, y, st, at)
            wa_blit(r, wa_text("%d / %d" % (self.taps, s["need"]), 40, WA_AMBER), x, y + h / 2 + 34, st, at)

        def tap(self, x, y):
            s = self.step
            px, py = s["pos"]
            w, h = s.get("size", (260, 260))
            if x is not None and (abs(x - px) > w / 2 + 40 or abs(y - py) > h / 2 + 40):
                return
            self.wobble_t = self.clock
            self.taps += 1
            wa_sfx(s.get("sfx", "shaker_hit"))
            if self.taps <= s["need"]:
                self.float_text(s.get("tap_text", "Shake!"), px + 120, py - 60, WA_GOOD, 40)
                self.puff(px, py + h / 2 + 40, "#ffffff")
                if self.taps == s["need"]:
                    self.full_at = self.t
            else:
                self.mistakes += 1
                self.full_at = self.t
                self.float_text("Too much!", px, py - h / 2 - 30, WA_BAD, 44)
                if s.get("over_quip"):
                    self.say(s["over_quip"])

        # circle -------------------------------------------------------
        def draw_circle(self, r, st, at, s):
            cx, cy = s["center"]
            need = s.get("turns", 2) * 2 * math.pi
            frac = min(1.0, abs(self.turned) / need)
            w, h = s.get("size", (460, 260))
            wa_blit(r, wa_fit(s["img_a"], w, h), cx, cy, st, at)
            wa_blit(r, wa_fit(s["img_b"], w, h, alpha=frac), cx, cy, st, at)
            rad = s.get("ring", 230)
            n = 48
            for i in range(n):
                a = -math.pi / 2 + 2 * math.pi * i / n
                lit = i < frac * n
                wa_blit(r, wa_dot(WA_GOOD if lit else "#6b4a36", 20 if lit else 14), cx + rad * math.cos(a), cy + rad * 0.62 * math.sin(a), st, at)
            if self.done_at is None:
                ga = self.clock * 3.0
                wa_blit(r, wa_dot(WA_EMBER, 34), cx + rad * math.cos(ga), cy + rad * 0.62 * math.sin(ga), st, at)

        def circle_move(self, x, y):
            s = self.step
            cx, cy = s["center"]
            dx, dy = x - cx, (y - cy) / 0.62
            dist = math.hypot(dx, dy)
            if dist < 40 or dist > 420:
                self.last_ang = None
                return
            a = math.atan2(dy, dx)
            if self.last_ang is not None:
                self.turned += _ang_diff(a, self.last_ang)
            self.last_ang = a
            if abs(self.turned) >= s.get("turns", 2) * 2 * math.pi:
                self.puff(cx, cy, "#ffffff")
                self.complete_step(self.time_score(s.get("par", 6.0)))

        # knead --------------------------------------------------------
        def beat_time(self, b):
            return 1.4 + b * self.step.get("period", 0.7)

        def draw_knead(self, r, st, at, s):
            cx, cy = s.get("center", (960, 600))
            n = s.get("beats", 8)
            hits = sum(self.beat_hits)
            frac = hits / (100.0 * n)
            age = self.clock - self.squash_t
            sq = 0.12 * max(0.0, 1 - age * 5) if age >= 0 else 0
            base = wa_fit(s["img_a"], 460, 260)
            wa_blit(r, Transform(base, xzoom=1 + sq, yzoom=1 - sq), cx, cy, st, at)
            wa_blit(r, Transform(wa_fit(s["img_b"], 460, 260, alpha=frac), xzoom=1 + sq, yzoom=1 - sq), cx, cy, st, at)
            stt = self.step_t()
            for b in range(n):
                if b in self.judged:
                    continue
                dtb = self.beat_time(b) - stt
                if -0.3 < dtb < 1.2:
                    z = 1.0 + max(0.0, dtb) * 1.4
                    wa_blit(r, Transform("props/ring.png", zoom=z * 1.4, alpha=min(1.0, (1.2 - dtb) * 2)), cx, cy, st, at)
                    break
            wa_blit(r, Transform("props/ring.png", zoom=1.4, alpha=0.35), cx, cy, st, at)
            # beat pips
            for b in range(n):
                col = "#6b4a36"
                if b < len(self.beat_hits):
                    v = self.beat_hits[b]
                    col = WA_GOOD if v >= 100 else ("#ffb347" if v > 0 else WA_BAD)
                wa_blit(r, wa_dot(col, 26), 960 - (n - 1) * 22 + b * 44, 860, st, at)

        def knead_hit(self):
            stt = self.step_t()
            n = self.step.get("beats", 8)
            best, bd = None, 9
            for b in range(n):
                if b in self.judged:
                    continue
                d = abs(stt - self.beat_time(b))
                if d < bd:
                    best, bd = b, d
            if best is None or bd > 0.35:
                return
            self.judged.add(best)
            self.squash_t = self.clock
            cx, cy = self.step.get("center", (960, 600))
            if bd <= 0.1:
                self.beat_hits.append(100)
                self.float_text("Perfect!", cx, cy - 200, WA_GOOD, 50)
                wa_sfx("chop", 0.8)
            elif bd <= 0.22:
                self.beat_hits.append(70)
                self.float_text("Good", cx, cy - 200, WA_AMBER, 44)
                wa_sfx("chop", 0.6)
            else:
                self.beat_hits.append(30)
                self.float_text("Off beat", cx, cy - 200, WA_BAD, 40)
                self.puff(cx, cy, "#ffffff")

        # swipe --------------------------------------------------------
        def draw_swipe(self, r, st, at, s):
            cx, cy = s.get("center", (960, 580))
            wa_blit(r, wa_fit(PREP + "board_top.png", 720, 720), cx, cy, st, at)
            wa_blit(r, Transform(wa_fit(s["img"], 560, 560), xzoom=self.sx, yzoom=self.sy, rotate=self.tilt), cx, cy, st, at)
            seq = s["seq"]
            age = self.clock - self.pin_t
            if age < 0.35:
                p = age / 0.35
                off = (p - 0.5) * 300
                if self.pin_dir in ("up", "down"):
                    sign = -1 if self.pin_dir == "up" else 1
                    wa_blit(r, wa_fit(PREP + "rolling_pin.png", 520, 92), cx, cy + sign * off, st, at)
                else:
                    sign = -1 if self.pin_dir == "left" else 1
                    wa_blit(r, wa_fit(PREP + "rolling_pin.png", 520, 92, rotate=90), cx + sign * off, cy, st, at)
            if self.sw_i < len(seq) and self.done_at is None:
                d = seq[self.sw_i]
                rot = {"up": 0, "right": 90, "down": 180, "left": 270}[d]
                bob = 14 * math.sin(self.clock * 6)
                ox, oy = {"up": (0, -bob), "down": (0, bob), "left": (-bob, 0), "right": (bob, 0)}[d]
                wa_blit(r, wa_fit(PREP + "arrow.png", 110, 140, rotate=rot), 1560 + ox, 560 + oy, st, at)
                wa_blit(r, wa_text("Swipe %s" % d, 40, WA_CREAM), 1560, 720, st, at)
                wa_blit(r, wa_text("%d / %d" % (self.sw_i, len(seq)), 34, WA_AMBER), 1560, 780, st, at)
            # tempo pulse
            tempo = s.get("tempo", 0.8)
            ph = (self.step_t() % tempo) / tempo
            wa_blit(r, wa_dot(WA_EMBER, 30 + 20 * (1 - ph)), 360, 560, st, at)
            wa_blit(r, wa_text("rhythm", 28, WA_AMBER, 3), 360, 620, st, at)

        def swipe(self, d):
            s = self.step
            seq = s["seq"]
            if self.sw_i >= len(seq) or self.done_at is not None:
                return
            cx, cy = s.get("center", (960, 580))
            want = seq[self.sw_i]
            self.pin_t = self.clock
            self.pin_dir = d
            if d != want:
                self.mistakes += 1
                self.tilt += random.choice((-6, 6))
                if d in ("up", "down"):
                    self.sy += 0.04
                else:
                    self.sx += 0.04
                self.float_text("Lopsided!", cx, cy - 300, WA_BAD, 44)
                wa_sfx("miss", 0.5)
                return
            now = self.t
            tempo = s.get("tempo", 0.8)
            if self.sw_last is None:
                sc = 100
            else:
                gap = abs((now - self.sw_last) - tempo)
                sc = 100 if gap < 0.22 else (75 if gap < 0.5 else 50)
            self.sw_last = now
            self.sw_scores.append(sc)
            grow = 0.62 / (len(seq) / 2.0)
            if d in ("up", "down"):
                self.sy = min(1.05, self.sy + grow)
            else:
                self.sx = min(1.05, self.sx + grow)
            self.float_text("Smooth!" if sc == 100 else ("Okay" if sc == 75 else "Off rhythm"), cx, cy - 300, WA_GOOD if sc == 100 else WA_AMBER, 42)
            wa_sfx("rustle", 0.8)
            self.sw_i += 1
            if self.sw_i >= len(seq):
                self.tilt *= 0.5
                avg = sum(self.sw_scores) / float(len(self.sw_scores))
                self.complete_step(avg - self.mistakes * 8)

        # sprinkle -----------------------------------------------------
        def draw_sprinkle(self, r, st, at, s):
            cx, cy = s["center"]
            for img, x, y, w, h in self.layers:
                wa_blit(r, wa_fit(img, w, h), x, y, st, at)
            R = s.get("radius", 230)
            wa_blit(r, wa_fit(s["overlay"], R * 2, R * 2, alpha=min(1.0, self.cover)), cx, cy, st, at)
            keep = []
            for (mx, my, t0) in self.motes:
                age = self.clock - t0
                if age < 0.45:
                    keep.append((mx, my, t0))
                    wa_blit(r, wa_dot("#ffce50", 12), mx, my + age * 260, st, at)
            self.motes = keep
            if self.done_at is None:
                mx, my = self.mouse
                wa_blit(r, wa_fit(s["tool"], 170, 200, rotate=-35 if self.down else -15), mx + 40, my - 90, st, at)
            # coverage meter
            wa_rect(r, "#2a1810", 1500, 300, 60, 480, st, at)
            f = min(1.0, self.cover / s.get("over", 1.3))
            wa_rect(r, "#ffce50", 1504, 304 + 472 * (1 - f), 52, 472 * f, st, at)
            ly = 304 + 472 * (1 - 1.0 / s.get("over", 1.3))
            wa_rect(r, WA_EMBER, 1490, ly - 3, 80, 6, st, at)
            wa_blit(r, wa_text("just right", 24, WA_AMBER, 3), 1530, ly - 24, st, at)

        def sprinkle_move(self, x, y, dist):
            s = self.step
            cx, cy = s["center"]
            R = s.get("radius", 230)
            if math.hypot(x - cx, y - cy) > R + 40:
                return
            self.cover += dist / s.get("work", 5200.0)
            if random.random() < 0.6:
                self.motes.append((x + random.uniform(-30, 30), y + random.uniform(-20, 10), self.clock))
            if self.cover >= 1.0 and not self.said_extra and self.cover >= 1.12:
                self.said_extra = True
                if s.get("extra_quip"):
                    self.say(s["extra_quip"])

        def sprinkle_up(self):
            if self.cover >= 1.0:
                self.complete_step(100 if self.cover < 1.2 else 92)

        # flip ---------------------------------------------------------
        def draw_flip(self, r, st, at, s):
            cx, cy = s.get("center", (820, 580))
            age = self.clock - self.flip_anim
            yz = 1.0
            if 0 <= age < 0.7:
                yz = abs(math.cos(age / 0.7 * math.pi))
            stack = renpy.Render(1920, 1080)
            for img, x, y, w, h in self.layers:
                wa_blit(stack, wa_fit(img, w, h), x - cx + 960, y - cy + 540, st, at)
            gw, gh = s.get("golden_size", (470, 470))
            wa_blit(stack, wa_fit(s["golden"], gw, gh, alpha=self.melt), 960, 540, st, at)
            yz = max(0.04, yz)
            r.blit(renpy.render(Transform(stack_disp(stack), yzoom=yz), 1920, 1080, st, at), (int(cx - 960), int(cy - 540 * yz)))
            if 0 <= age < 0.9:
                for k in range(5):
                    wa_blit(r, wa_dot("#ffce50", 14), cx - 120 + k * 60, cy - 60 - 160 * math.sin(age / 0.9 * math.pi) * (0.6 + 0.1 * k), st, at)
            # dial
            dx, dy, R = 1500, 560, 190
            c, w = s.get("gold", 0.74), s.get("width", 0.12)
            n = 60
            for i in range(n):
                f = i / float(n)
                a = -math.pi / 2 + 2 * math.pi * f
                gold = abs(f - c) <= w / 2
                col = "#ffd36b" if gold else ("#7a5a44" if f < c else "#a3402a")
                wa_blit(r, wa_dot(col, 26 if gold else 18), dx + R * math.cos(a), dy + R * math.sin(a), st, at)
            a = -math.pi / 2 + 2 * math.pi * min(1.0, self.needle)
            for k in range(1, 9):
                wa_blit(r, wa_dot(WA_EMBER, 22), dx + R * 0.11 * k * math.cos(a), dy + R * 0.11 * k * math.sin(a), st, at)
            wa_blit(r, wa_text("MELT", 34, WA_CREAM), dx, dy, st, at)
            wa_blit(r, wa_text("Flip %d / %d" % (min(self.flip_i + 1, s.get("flips", 2)), s.get("flips", 2)), 34, WA_AMBER), dx, dy + R + 60, st, at)

        def register_flip(self):
            s = self.step
            c, w = s.get("gold", 0.74), s.get("width", 0.12)
            v = self.needle
            cx, cy = s.get("center", (820, 580))
            if abs(v - c) <= w * 0.25:
                sc, txt, col = 100, "Perfect Stretch!", WA_GOOD
                wa_sfx("fanfare", 0.5)
            elif abs(v - c) <= w / 2:
                sc, txt, col = 85, "Golden!", WA_GOOD
                wa_sfx("ding", 0.7)
            elif v < c:
                sc, txt, col = 45, "Soggy...", WA_BAD
                wa_sfx("miss", 0.5)
            elif v < 1.0:
                sc, txt, col = 35, "Burnt ego...", WA_BAD
                wa_sfx("miss", 0.5)
            else:
                sc, txt, col = 10, "Burnt!", WA_BAD
                wa_sfx("miss", 0.6)
            self.float_text(txt, cx, cy - 300, col, 52)
            self.flip_scores.append(sc)
            self.flip_anim = self.clock
            self.needle = 0.0
            self.flip_i += 1
            # each flip the golden line moves, so you have to watch it
            s["gold"] = random.choice((0.62, 0.7, 0.78, 0.84))
            if self.flip_i >= s.get("flips", 2):
                self.complete_step(sum(self.flip_scores) / float(len(self.flip_scores)))

        # slice --------------------------------------------------------
        def draw_slice(self, r, st, at, s):
            cx, cy = s.get("center", (960, 580))
            for img, x, y, w, h in self.layers:
                wa_blit(r, wa_fit(img, w, h), x, y, st, at)
            R = s.get("radius", 230)
            for a in self.cuts:
                for k in range(-12, 13):
                    wa_blit(r, wa_dot(WA_INK, 12), cx + R * k / 12.0 * math.cos(a), cy + R * k / 12.0 * math.sin(a), st, at)
            if self.sl_start is not None and self.down:
                x0, y0 = self.sl_start
                x1, y1 = self.mouse
                L = max(1.0, math.hypot(x1 - x0, y1 - y0))
                for k in range(0, int(L), 24):
                    wa_blit(r, wa_dot(WA_GOOD, 10), x0 + (x1 - x0) * k / L, y0 + (y1 - y0) * k / L, st, at)
            if self.done_at is None:
                wa_blit(r, wa_fit(PREP + "cutter.png", 150, 150), self.mouse[0] + 50, self.mouse[1] - 50, st, at)
            wa_blit(r, wa_text("%d / %d cuts" % (len(self.cuts), s.get("cuts", 4)), 36, WA_AMBER), 1560, 560, st, at)

        def slice_up(self, x, y):
            s = self.step
            if self.sl_start is None:
                return
            x0, y0 = self.sl_start
            self.sl_start = None
            cx, cy = s.get("center", (960, 580))
            R = s.get("radius", 230)
            L = math.hypot(x - x0, y - y0)
            if L < R:
                return
            # distance from the center to the swipe line
            dist = abs((x - x0) * (y0 - cy) - (x0 - cx) * (y - y0)) / L
            if dist > 80:
                self.mistake("Off center!", cx, cy)
                return
            a = math.atan2(y - y0, x - x0) % math.pi
            for b in self.cuts:
                if abs(_ang_diff(a * 2, b * 2)) < math.radians(24):
                    self.mistake("Same cut!", cx, cy)
                    return
            self.cuts.append(a)
            wa_sfx("chop")
            self.float_text("Slice!", x, y - 60, WA_GOOD, 40)
            if len(self.cuts) >= s.get("cuts", 4):
                ang = sorted(self.cuts)
                n = len(ang)
                ideal = math.pi / n
                gaps = [(ang[(i + 1) % n] - ang[i]) % math.pi or math.pi for i in range(n)]
                err = sum(abs(g - ideal) for g in gaps) / n
                even = max(0.0, 100 - math.degrees(err) * 3)
                self.complete_step(even - self.mistakes * 10)

        # timing (lock it in on the bar) -------------------------------
        def draw_timing(self, r, st, at, s):
            cx, cy = s.get("center", (960, 520))
            w, h = s.get("size", (520, 380))
            n = s.get("rounds", 1)
            frac = min(1.0, (self.tm_i + (self.needle if self.done_at is None else 0)) / float(n))
            wa_blit(r, wa_fit(s["img_a"], w, h), cx, cy, st, at)
            if s.get("img_b"):
                wa_blit(r, wa_fit(s["img_b"], w, h, alpha=frac), cx, cy, st, at)
            bx, by, bw, bh = 560, s.get("bar_y", 180), 800, 46
            wa_rect(r, "#2a1810", bx - 8, by - 8, bw + 16, bh + 16, st, at, 0.92)
            wa_rect(r, "#7a4a2a", bx, by, bw, bh, st, at)
            zc, zw = self.tm_zone, s.get("width", 0.14)
            wa_rect(r, WA_GOOD, bx + int(bw * (zc - zw / 2)), by, int(bw * zw), bh, st, at)
            lo, mid, hi = s.get("labels", ("Raw", "Perfect", "Mushy"))
            wa_blit(r, wa_text(lo, 26, WA_CREAM, 3), bx, by + bh + 30, st, at, 0.0, 0.5)
            wa_blit(r, wa_text(mid, 26, WA_GOOD, 3), bx + int(bw * zc), by + bh + 30, st, at)
            wa_blit(r, wa_text(hi, 26, WA_CREAM, 3), bx + bw, by + bh + 30, st, at, 1.0, 0.5)
            nx = bx + int(bw * min(1.0, self.needle))
            wa_rect(r, WA_CREAM, nx - 5, by - 16, 10, bh + 32, st, at)
            if n > 1:
                wa_blit(r, wa_text("%d / %d" % (min(self.tm_i + 1, n), n), 34, WA_AMBER), bx + bw + 90, by + bh / 2, st, at)

        def register_timing(self, late=False):
            s = self.step
            zc, zw = self.tm_zone, s.get("width", 0.14)
            cx, cy = s.get("center", (960, 520))
            if late:
                sc = 0
                self.float_text(s.get("late_text", "Too late!"), cx, cy - 220, WA_BAD, 48)
                wa_sfx("miss", 0.6)
            else:
                off = abs(self.needle - zc)
                if off <= zw / 2:
                    sc = 100 - off / (zw / 2) * 15
                    self.float_text(s.get("hit_text", "Locked in!"), cx, cy - 220, WA_GOOD, 52)
                    wa_sfx("ding", 0.6)
                    self.puff(cx, cy - 40, s.get("puff", "#ffffff"))
                else:
                    sc = max(0, 70 - (off - zw / 2) * 260)
                    early = self.needle < zc
                    self.float_text(s.get("early_text", "Too early!") if early else s.get("late_text", "Too late!"), cx, cy - 220, WA_BAD, 48)
                    wa_sfx("miss", 0.6)
            self.tm_scores.append(sc)
            self.tm_i += 1
            self.needle = 0.0
            self.tm_pause = self.t
            zones = s.get("zones")
            if zones:
                self.tm_zone = zones[self.tm_i % len(zones)]
            if self.tm_i >= s.get("rounds", 1):
                self.complete_step(sum(self.tm_scores) / float(len(self.tm_scores)))

        # juggle (several timers at once) -------------------------------
        def draw_juggle(self, r, st, at, s):
            for it in self.jg:
                x, y = it["pos"]
                w, h = it.get("size", (240, 200))
                f = it["fill"]
                lo, hi = it.get("zone", (0.6, 0.8))
                wa_blit(r, wa_fit(it["img_a"], w, h), x, y, st, at)
                wa_blit(r, wa_fit(it["img_b"], w, h, alpha=min(1.0, f / max(0.01, lo))), x, y, st, at)
                if it["out"] is None and lo <= f <= hi:
                    wa_blit(r, Transform("props/glow.png", xysize=(int(w * 1.3), int(h * 1.3)), alpha=0.3 + 0.15 * math.sin(self.clock * 10)), x, y, st, at)
                if it["out"] is not None:
                    o = it["out"]
                    tag, col = ("Perfect", WA_GOOD) if o >= 85 else (("Okay", WA_AMBER) if o >= 40 else ("Ruined", WA_BAD))
                    wa_blit(r, wa_text(tag, 30, col, 3), x, y + h / 2 + 70, st, at)
                bx, by, bw, bh = x - 150, y - h / 2 - 70, 300, 34
                wa_rect(r, "#2a1810", bx - 5, by - 5, bw + 10, bh + 10, st, at, 0.92)
                wa_rect(r, "#7a4a2a", bx, by, bw, bh, st, at)
                wa_rect(r, WA_GOOD, bx + int(bw * lo), by, int(bw * (hi - lo)), bh, st, at)
                wa_rect(r, WA_AMBER if f < hi else WA_BAD, bx, by + 8, int(bw * f), bh - 16, st, at)
                wa_blit(r, wa_text(it["name"], 28, WA_CREAM, 3), x, y + h / 2 + 30, st, at)

        def juggle_tap(self, x, y):
            for it in self.jg:
                if it["out"] is not None:
                    continue
                px, py = it["pos"]
                w, h = it.get("size", (240, 200))
                if abs(x - px) < w / 2 + 30 and abs(y - py) < h / 2 + 70:
                    f = it["fill"]
                    lo, hi = it.get("zone", (0.6, 0.8))
                    if f < lo * 0.6:
                        self.float_text("Still raw!", px, py - 120, WA_BAD, 36)
                        return
                    if lo <= f <= hi:
                        it["out"] = 100
                        self.float_text(it.get("hit", "Perfect!"), px, py - 120, WA_GOOD, 42)
                        wa_sfx("ding", 0.6)
                    else:
                        it["out"] = max(40, 80 - abs(f - (lo + hi) / 2) * 200)
                        self.float_text("Close!", px, py - 120, WA_AMBER, 38)
                        wa_sfx("shaker_hit", 0.6)
                    self.puff(px, py, "#ffffff")
                    if it.get("quip"):
                        self.say(it["quip"])
                    return

        # ---------------------------------------------------------- input

        def event(self, ev, x, y, st):
            done = self.check_done()
            if done is not None:
                return done
            if ev.type == pygame.MOUSEMOTION:
                dist = math.hypot(x - self.mouse[0], y - self.mouse[1])
                self.mouse = (x, y)
            else:
                dist = 0.0
            if self.t < 0 or self.finished_at is not None or self.done_at is not None or self.st0 is None:
                if ev.type in (pygame.MOUSEBUTTONDOWN, pygame.MOUSEBUTTONUP):
                    self.down = ev.type == pygame.MOUSEBUTTONDOWN and self.down
                    raise renpy.IgnoreEvent()
                if ev.type == pygame.KEYDOWN and ev.key in (pygame.K_SPACE, pygame.K_RETURN):
                    raise renpy.IgnoreEvent()
                return None
            k = self.step["kind"]
            is_down = ev.type == pygame.MOUSEBUTTONDOWN and ev.button == 1
            is_up = ev.type == pygame.MOUSEBUTTONUP and ev.button == 1
            key = ev.key if ev.type == pygame.KEYDOWN else None
            if is_down:
                self.down = True
                self.mouse = (x, y)
            if is_up:
                self.down = False

            if k == "drag":
                if is_down:
                    self.drag_down(x, y)
                elif ev.type == pygame.MOUSEMOTION and self.grab is not None:
                    it = self.items[self.grab]
                    it["x"], it["y"] = x + self.grab_off[0], y + self.grab_off[1]
                elif is_up:
                    self.drag_up(x, y)
            elif k == "tap":
                if is_down:
                    self.tap(x, y)
                elif key == pygame.K_SPACE:
                    self.tap(None, None)
            elif k == "circle":
                if ev.type == pygame.MOUSEMOTION and self.down:
                    self.circle_move(x, y)
                elif is_up:
                    self.last_ang = None
            elif k == "knead":
                if is_down or key in (pygame.K_SPACE, pygame.K_RETURN):
                    self.knead_hit()
            elif k == "swipe":
                if is_down:
                    self.sw_start = (x, y)
                elif ev.type == pygame.MOUSEMOTION and self.down and self.sw_start is not None:
                    dx, dy = x - self.sw_start[0], y - self.sw_start[1]
                    if max(abs(dx), abs(dy)) > 150:
                        d = ("right" if dx > 0 else "left") if abs(dx) > abs(dy) else ("down" if dy > 0 else "up")
                        # one swipe per stroke: keep going the same way and it still counts once
                        if d != self.sw_stroke:
                            self.swipe(d)
                            self.sw_stroke = d
                        self.sw_start = (x, y)
                elif is_up:
                    self.sw_start = None
                    self.sw_stroke = None
                elif key in (pygame.K_UP, pygame.K_w):
                    self.swipe("up")
                elif key in (pygame.K_DOWN, pygame.K_s):
                    self.swipe("down")
                elif key in (pygame.K_LEFT, pygame.K_a):
                    self.swipe("left")
                elif key in (pygame.K_RIGHT, pygame.K_d):
                    self.swipe("right")
            elif k == "sprinkle":
                if ev.type == pygame.MOUSEMOTION and self.down:
                    self.sprinkle_move(x, y, dist)
                elif is_up:
                    self.sprinkle_up()
            elif k == "flip":
                if (is_down or key in (pygame.K_SPACE, pygame.K_RETURN)) and self.clock - self.flip_anim > 0.7:
                    self.register_flip()
            elif k == "slice":
                if is_down:
                    self.sl_start = (x, y)
                elif is_up:
                    self.slice_up(x, y)
            elif k == "timing":
                if (is_down or key in (pygame.K_SPACE, pygame.K_RETURN)) and self.t - self.tm_pause > 0.8:
                    self.register_timing()
            elif k == "juggle":
                if is_down:
                    self.juggle_tap(x, y)

            if is_down or is_up or key is not None:
                raise renpy.IgnoreEvent()
            return None

    class _WARenderDisp(renpy.Displayable):
        """Wraps an already-built Render so it can be transformed."""
        def __init__(self, rr, **kw):
            super(_WARenderDisp, self).__init__(**kw)
            self.rr = rr
        def render(self, w, h, st, at):
            return self.rr

    def stack_disp(rr):
        return _WARenderDisp(rr)

    def box_disp(rr):
        return _WARenderDisp(rr)


label minigame_steps(title, desc, controls, steps, judge="Sister"):
    if _wa_autotest:
        return renpy.random.randint(10, 100)
    $ quick_menu = False
    window hide
    call screen minigame_intro(title, desc, controls)
    call screen minigame_screen(StepGame(steps, title=title, judge=judge))
    $ quick_menu = True
    return _return
