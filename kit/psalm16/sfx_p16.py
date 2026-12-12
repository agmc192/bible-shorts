import sys
sys.path.insert(0, "/home/claude"); sys.path.insert(0, "/home/claude/psalm16")
from sfxlib import load
S = load(16)
import render_p16 as P
pl, w = S.place, S
# hook: boxes stack, the bar nearly fills and slips
pl(w.hit(55, 28, 1.2), 0.1, 0.35)
pl(w.wind(P.B2, 300, 0.3), 0.0, 0.08)
for k in range(5):
    pl(w.thump(0.3), 0.2 + 0.45 * (k + 1), 0.15, (-0.2, 0.2)[k % 2])
pl(w.riser(max(0.5, P.T_ENOUGH1 - 0.4)), 0.3, 0.15)
pl(w.hit(60, 30, 1.0), P.T_ENOUGH1 - 0.02, 0.3)
# title, sunrise, "you are my Lord"
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B2 - 0.35, 0.35)
pl(w.chime(392, 1.8), P.T_PSALM, 0.14)
pl(w.swell(1.8, 60), P.T_LORD1 - 0.4, 0.22)
pl(w.chime(523, 2.0), P.T_LORD1, 0.14)
# cup fills, lines fall, inheritance
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B3 - 0.35, 0.35)
pl(w.pad(P.B4 - P.B3, (261.6, 329.6, 392, 523.3)), P.B3, 0.1)
pl(w.sparkle(1.0), P.T_CUP - 0.2, 0.15)
pl(w.chime(440, 2.0), P.T_CUP, 0.14)
for k in range(4):
    pl(w.page_ticks(0.25), P.T_FALLEN - 0.35 + k * 0.22, 0.12, (-0.4, 0.4, 0.3, -0.3)[k])
pl(w.sparkle(1.0), P.T_PLEASANT - 0.2, 0.12)
pl(w.chime(587, 2.4), P.T_INHERIT, 0.16)
# grave -> fullness of joy
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B4 - 0.35, 0.35)
pl(w.drone(P.T_PRESENCE - P.B4), P.B4, 0.16)
pl(w.thump(0.5), P.T_GRAVE - 0.03, 0.3)
pl(w.riser(1.2), P.T_JOY - 1.2, 0.3)
pl(w.hit(70, 34, 1.4), P.T_JOY - 0.02, 0.6)
pl(w.chime(659, 2.6), P.T_JOY, 0.22)
# Pentecost, empty tomb
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B5 - 0.35, 0.35)
pl(w.pad(P.B6 - P.B5, (220, 277.2, 329.6, 440)), P.B5, 0.1)
pl(w.ping(), P.T_ACTS - 0.2, 0.12)
pl(w.riser(1.0), P.T_JESUS - 1.0, 0.25)
pl(w.hit(65, 30, 1.6), P.T_JESUS - 0.02, 0.6)
pl(w.chime(523, 2.6), P.T_JESUS, 0.22)
pl(w.thunder(1.2), P.T_RAISED - 0.4, 0.15)
# close
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B6 - 0.35, 0.35)
pl(w.pad(P.DUR - P.B6, (261.6, 329.6, 392, 523.3)), P.B6, 0.13)
pl(w.quill(0.6), P.T_THANK, 0.25)
pl(w.hit(55, 32, 1.4), P.T_ENOUGH2 - 0.02, 0.4)
pl(w.chime(523, 3.0), P.T_ENOUGH2, 0.2)
pl(w.hit(50, 30, 1.6), P.T_PERSON - 0.02, 0.45)
pl(w.chime(392, 3.0), P.T_PERSON, 0.3)
pl(w.chime(587, 2.8), P.T_PERSON + 0.03, 0.18)
S.write("/home/claude/psalm16/sfx.wav")
