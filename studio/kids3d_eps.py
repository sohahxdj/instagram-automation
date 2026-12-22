"""Week 1 of Hoppo & Pip (lava world): timing, voice lines and on-screen words for each Short. No Blender import here.
hops = (start, from rock, to rock); gaps = music pauses; fan = victory chime; tr = music key shift."""
Y, W, B = "FFD02E", "FFFFFF", "8FE9FF"
EPS = {
 "freeze": dict(dur=13.5, tr=2, fan=11.5, hops=[], gaps=[(3.9, 6.0), (8.2, 10.3)], sky=("FFC9A3", "8B6FE8"),
    lines=[(.1, "Dance! Then watch who moves!", "+12%"), (3.85, "Freeze!", "+5%"), (6.0, "It was Pip!", "+10%"), (8.15, "Freeze!", "+5%"), (10.3, "The mushroom!", "+10%"), (12.2, "Again!", "+10%")],
    words=[(-.5, 2.3, "WATCH WHO\nMOVES!", Y), (2.4, 3.8, "DANCE!", W), (3.9, 5.9, "FREEZE!", B), (6.0, 7.1, "PIP!", Y), (7.2, 8.1, "DANCE!", W), (8.2, 10.2, "FREEZE!", B), (10.3, 12.0, "THE\nMUSHROOM!", Y), (12.1, 14, "AGAIN!", W)]),
 "leftright": dict(dur=13.5, tr=-2, fan=10.1, hops=[(-9, 0, 2), (5.0, 2, 3), (9.0, 3, 2)], gaps=[], sky=("BFE9FF", "2E9BF2"),
    lines=[(.1, "Uh oh! One rock is wobbly!", "+12%"), (2.85, "Left, or right?", "+0%"), (4.6, "Right!", "+10%"), (6.7, "Left, or right?", "+0%"), (8.6, "Left!", "+10%"), (10.2, "You saved Hoppo!", "+10%"), (12.2, "Again!", "+10%")],
    words=[(-.5, 2.5, "WHICH ROCK\nIS SAFE?", Y), (2.7, 4.5, "LEFT OR\nRIGHT?", W), (4.6, 5.8, "RIGHT!", Y), (6.7, 8.5, "LEFT OR\nRIGHT?", W), (8.6, 9.8, "LEFT!", Y), (10.1, 12.0, "YOU SAVED\nHOPPO!", B), (12.1, 14, "AGAIN!", W)]),
 "count": dict(dur=13.0, tr=5, fan=10.0, hops=[(-9, 0, 1), (2.6, 1, 2), (3.9, 2, 3), (5.2, 3, 4), (6.5, 4, 5), (7.8, 5, 6)], gaps=[], sky=("FFE3A0", "3FB6E8"),
    lines=[(.1, "Count my jumps with me!", "+12%"), (2.55, "One!", "+10%"), (3.85, "Two!", "+10%"), (5.15, "Three!", "+10%"), (6.45, "Four!", "+10%"), (7.75, "Five!", "+10%"), (9.4, "We got the star! Hooray!", "+10%"), (11.9, "Again!", "+10%")],
    words=[(-.5, 2.3, "COUNT\nTO 5!", Y), *[(2.55 + 1.3*i, 3.7 + 1.3*i, str(i + 1), Y) for i in range(5)], (9.4, 11.7, "WE GOT\nTHE STAR!", Y), (11.8, 14, "AGAIN!", W)]),
 "oops": dict(dur=14.5, tr=0, fan=11.3, hops=[(-9, 0, 6)], sfx=[2.6, 4.7, 6.9], gaps=[(8.3, 9.4)], sky=("D8F5E8", "35B8C8"),
    lines=[(.1, "Ooh! I want that star!", "+8%"), (2.4, "Jump!", "+20%"), (3.4, "Oops!", "+0%"), (4.5, "Bigger jump!", "+10%"), (5.7, "Oops!", "+0%"), (6.25, "Super jump!", "+15%"), (8.2, "Oh no.", "-10%"), (10.9, "Thank you, Pip!", "+5%"), (12.9, "Again!", "+10%")],
    words=[(-.5, 2.2, "I WANT\nTHAT STAR!", Y), (2.4, 3.3, "JUMP!", W), (3.4, 4.4, "OOPS!", B), (4.5, 5.6, "BIGGER!", W), (5.7, 6.2, "OOPS!", B), (6.25, 6.95, "SUPER\nJUMP!", W), (8.2, 9.4, "OH NO...", B), (10.8, 12.7, "THANK YOU,\nPIP!", Y), (12.8, 15, "AGAIN!", W)]),
}
