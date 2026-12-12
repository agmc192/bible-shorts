import sys
sys.path.insert(0, "/home/claude"); sys.path.insert(0, "/home/claude/psalm18b")
from sfxlib import load
S = load("18b")
import render_p18b as P
pl, w = S.place, S
pl(w.hit(55, 28, 1.2), 0.1, 0.35)
pl(w.wind(P.B2, 300, 0.3), 0.0, 0.1)
pl(w.groan(1.2), 0.2, 0.15)
pl(w.hit(60, 30, 1.0), P.T_WALL1 - 0.02, 0.3)
# leap
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B2 - 0.35, 0.35)
pl(w.chime(392, 1.8), P.T_PSALM, 0.14)
pl(w.riser(1.0), P.T_LEAP - 0.9, 0.25)
pl(w.whoosh(0.8, 300, 4000, 0.7), P.T_LEAP - 0.1, 0.35)
pl(w.thump(0.4), P.T_WALL2 + 0.4, 0.35)
pl(w.chime(523, 2.0), P.T_WALL2 + 0.4, 0.16)
# lamp, heights, wide place
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B3 - 0.35, 0.35)
pl(w.hiss(0.6) if False else w.sparkle(0.8), P.T_LAMP - 0.1, 0.15)
pl(w.swell(1.4, 60), P.T_DARKNESS - 0.3, 0.25)
pl(w.chime(659, 2.0), P.T_LIGHT, 0.18)
pl(w.pad(P.B4 - P.T_FEET1, (261.6, 329.6, 392, 523.3)), P.T_FEET1 - 0.4, 0.1)
for k in range(4):
    pl(w.thump(0.2), P.T_DEER + k * 0.22, 0.12, (-0.3, 0.3)[k % 2])
pl(w.chime(587, 2.0), P.T_HEIGHTS, 0.14)
pl(w.wind(1.6, 600, 0.2), P.T_WIDE - 0.3, 0.12)
# nations
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B4 - 0.35, 0.35)
pl(w.pad(P.B5 - P.B4, (220, 277.2, 329.6, 440)), P.B4, 0.12)
pl(w.lyre_strum() if False else w.chime(523, 2.0), P.T_PRAISE2, 0.16)
pl(w.ping(), P.T_ROMANS - 0.2, 0.12)
pl(w.riser(1.0), P.T_CHRIST - 1.0, 0.25)
pl(w.hit(65, 30, 1.6), P.T_CHRIST - 0.02, 0.5)
pl(w.chime(659, 2.6), P.T_CHRIST, 0.2)
# close
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B5 - 0.35, 0.35)
pl(w.pad(P.DUR - P.B5, (261.6, 329.6, 392, 523.3)), P.B5, 0.13)
pl(w.quill(0.6), P.T_NAME, 0.25)
pl(w.hit(55, 32, 1.4), P.T_YOUR - 0.02, 0.4)
pl(w.chime(523, 3.0), P.T_YOUR, 0.2)
pl(w.hit(50, 30, 1.6), P.T_STRENGTH - 0.02, 0.45)
pl(w.chime(392, 3.0), P.T_STRENGTH, 0.3)
pl(w.chime(587, 2.8), P.T_STRENGTH + 0.03, 0.18)
S.write("/home/claude/psalm18b/sfx.wav")
