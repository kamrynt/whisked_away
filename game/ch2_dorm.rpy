## Chapter Two: the music in the hall. JT, Destiny, and the night before the exam.

label chapter_two:
    call chapter("Chapter Two", "The Music in the Hall")
    scene bg hallway with longdissolve
    play music "audio/hallway_muffled.ogg" fadein 3.0
    $ heard_music += 1
    "Afrobeats. Somewhere down the hallway."
    think "Finally. This is what I was waiting for. The city, the rhythm, the promise of something new."
    mc "This is what I was waiting for!"
    mc "I can't tell where the music is coming from, though..."

    menu:
        think "Left door or right door?"
        "Knock on the left door.":
            jump hall_left
        "Knock on the right door.":
            jump hall_right

label hall_left:
    play sound "audio/sfx/knock.ogg"
    pause 0.9
    $ met_jt = True
    show jt surprised at right with easeinright
    jt "OMG."
    jt happy "A baddie is at my door. Hi!"
    "Gold and black from head to toe. Lace like a church lady's Sunday best, if the church was in the future. Gold bangles stacked to the elbow."
    mc "You're making me blush. Hi, I'm [player_name]."
    jt neutral "What's up, girl. I'm JT. Is this your first year too?"
    mc "Hopefully, as long as tomorrow goes well."
    jt "Exam day is so crazy! I was in the first cohort to take it, and I'm glad it's over."
    mc "Congrats! I'm tryna get like you."
    jt sad "I was a mess when I took it. There's so many big names this year."
    jt "I guess that happens every year."
    mc "Right. This place is only for the best."
    jt happy "We're neighbors, right? We gotta take care of each other."
    mc "I agree!"
    mc "I stopped by because I thought the music was coming from your room, but I'm glad we met."
    jt surprised "Music?"
    jt happy "Haha, I guess the door's pretty soundproof, because I didn't hear anything. Good to know."
    think "...They didn't hear it?"
    $ bump("bond_jt", 1)
    jt neutral "Do you have any plans tonight?"
    mc "Nope. I wanted to meet some people and get ready for the exam. What's going on?"
    jt "Okay, look at you being responsible! My cohort is having a kickback tonight in the courtyard. You should def pull up."

    menu:
        think "Should I go out, or stay in and get ready for the exam tomorrow?"
        "Go out with JT.":
            jump go_out_jt
        "Stay in.":
            jump stay_in_jt

label go_out_jt:
    mc "Period! I'm not missing out on my first invite out."
    jt happy "Yes! I wouldn't recommend drinking since you have the exam tomorrow, but let's meet up here and head there together."
    $ bump("bond_jt", 1)
    $ went_out = "jt"
    stop music fadeout 1.5
    scene bg campus_night with longdissolve
    play music "audio/seasoning_groove.ogg" fadein 2.0 volume 0.6
    "The courtyard is all string lights and speakers and people who already know each other."
    show jt happy at left with easeinleft
    "JT knows {i}everyone.{/i} Every few steps somebody yells their name."
    jt "This is my neighbor, [player_name]. Exam's tomorrow, so be nice!"
    $ bump("popularity", 1)
    "It's getting late. The music is getting louder."

    menu:
        think "The exam is in the morning..."
        "Leave the party early.":
            jump leave_party_early
        "Stay out.":
            jump stay_out

label leave_party_early:
    mc "JT, I'm gonna head back. I need to sleep."
    jt happy "Responsible AND fine? Go. Pass that exam."
    stop music fadeout 1.5
    scene bg hallway_night with longdissolve
    "I go to bed early, the courtyard bass still humming through the walls."
    $ late = False
    jump chapter_three

label stay_out:
    hide jt with dissolve
    "One more song turns into five."
    "And somewhere in the middle of the fifth, I meet someone."
    show destiny neutral at right with dissolve
    "She's laughing at something across the courtyard. Light blue layers, see-through like she's wearing water."
    "We flirt. We walk home together."
    "And then she stops at the door right next to mine."
    stop music fadeout 2.0
    scene bg hallway_night with dissolve
    show destiny neutral at right
    $ late = True
    call meet_destiny
    jump chapter_three

label stay_in_jt:
    mc "I need to pass this exam, and I can't let the fun stop me before I even get started. Raincheck?"
    jt happy "Bet. I respect that. Once you pass, tomorrow we're blacking out!"
    mc "Period! Don't be a stranger."
    jt "You neither. I hear people like to practice new recipes in the kitchen, so you could prob meet some of your cohort, or even upperclassmen, there."
    jump stay_in

label hall_right:
    play sound "audio/sfx/knock.ogg"
    pause 0.9
    show destiny neutral at right with dissolve
    think "Oh."
    mc "I'm neighbors with a goddess."
    call meet_destiny
    de "I didn't think any underclassman would be bold enough to knock on my door, but I'm glad you did."
    mc "I was following the music and thought it came from your room."
    de surprised "There's not usually music in the dorms. I guess they turned it off."
    think "Turned it off? It's still playing..."
    mc "Yeah, I guess so. It was great meeting you, though."
    de "Some upperclassmen are going to a kickback in the courtyard later."
    de happy "You may be the baby of the group, but I think you'd fit in."

    menu:
        "Go out with Destiny.":
            jump go_out_destiny
        "Stay in.":
            jump stay_in_destiny

label meet_destiny:
    $ met_destiny = True
    de happy "Thanks for the compliment."
    think "I can't believe I said that out loud."
    de "My neighbor is so cute."
    de neutral "My name's Destiny. I'm a second year. By my guess, I'd say it's your first time on campus."
    mc "Hi, Destiny. I'm [player_name]."
    mc "Yeah, I take the exam tomorrow. How could you tell?"
    de "You rarely see anyone who has taken the exam and isn't showing off their badges."
    mc "Badges?"
    de "Yeah, you get them for passing big exams and graduating. We all start off with one from passing the first exam."
    mc "Noted. Thank you."
    de "You said you take your exam tomorrow, right? Do you know what you're gonna prepare yet?"
    mc "Nope. Any ideas?"
    de "You don't have a lot of time. Make something that's true to yourself, a dish you understand."
    de "Just make sure it tastes good."
    mc "What did you cook?"
    de "Beef Wellington."
    mc "And you passed?"
    de sad "Nope."
    de neutral "On my second try I made homestyle shrimp and grits, like my daddy used to make. It felt right."
    mc "I get what you mean. Just because a dish has a lot of technique doesn't mean it has the right feel."
    de sad "Something like that. I've also never made Beef Wellington successfully. Ever."
    de "Sometimes it's better to take the easy route."
    mc "Thanks for the advice."
    de happy "As your senior, it's only right."
    mc "Don't treat me like I'm some little cub, though, all right? I have big plans for this school."
    show destiny glow at right
    "For a second, faint silver marks shimmer across her cheeks. Then they're gone."
    show destiny neutral at right
    de "I'm excited to see you grow, cub."
    $ bump("love_destiny", 1)
    return

label go_out_destiny:
    mc "How could I pass up this opportunity? I'll be there!"
    de happy "Love to hear it, cub. I'll come knock on your door when we're heading out. See you."
    hide destiny with dissolve
    $ went_out = "destiny"
    stop music fadeout 1.5
    scene bg campus_night with longdissolve
    play music "audio/city_night.ogg" fadein 2.0
    show destiny neutral at right with dissolve
    "Destiny wishes me good luck on the exam about twenty times."
    "Then we sit on the courtyard steps and talk. About her family. About mine. About everything."
    "When I finally check the time, the sky is already turning orange."
    $ bump("love_destiny", 2)
    $ late = renpy.random.random() < 0.5
    jump chapter_three

label stay_in_destiny:
    de sad "Sad to hear, but passing tomorrow is really important, so I get it."
    de happy "Def wouldn't wanna lose a cool neighbor."
    mc "We gotta celebrate when I pass."
    de "Come see me when you do."
    hide destiny with dissolve
    jump stay_in

label stay_in:
    stop music fadeout 1.5
    scene bg academy_kitchen with longdissolve
    play music "audio/campus_day.ogg" fadein 2.0 volume 0.5
    "I visit the dorm kitchen to prep for the exam."
    "Someone is already here. Chef whites, crisp as paper. Long locs tied back."
    "His knife moves so fast it sounds like rain."
    show bryson neutral at right with easeinright
    br "First year?"
    mc "That obvious?"
    br smug "You're holding your knife like it owes you money."
    br "Bryson. I'm testing tomorrow too. Don't take it personal when I win."
    mc "Win? It's pass or fail."
    br "For you."
    "He laughs at his own joke and goes back to his onions. Not one cut is out of place."
    think "Okay. Noted. Rival unlocked."
    "I practice until my wrists ache. At least now I know what I'm up against."
    $ bump("respect", 1)
    $ prepped = True
    $ late = False
    jump chapter_three
