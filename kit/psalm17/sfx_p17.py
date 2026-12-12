import sys
sys.path.insert(0, "/home/claude"); sys.path.insert(0, "/home/claude/psalm17")
from sfxlib import load
S = load(17)
import render_p17 as P
pl, w = S.place, S
# hook: a crowd
pl(w.hit(55, 28, 1.2), 0.1, 0.35)
pl(w.crowd_roar(P.B2, 0.2) if False else w.wind(P.B2, 300, 0.3), 0.0, 0.1)
pl(w.ping(), P.T_FACE1 - 0.05, 0.12)
pl(w.hit(60, 30, 1.0), P.T_CROWD1 - 0.02, 0.3)
# title, lion, prayer
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B2 - 0.35, 0.35)
pl(w.chime(392, 1.8), P.T_PSALM, 0.14)
pl(w.drone(P.B3 - P.B2), P.B2, 0.14)
pl(w.growl(1.4), P.T_LION - 0.2, 0.35)
pl(w.hit(50, 26, 1.0), P.T_TEAR - 0.02, 0.35)
pl(w.swell(1.6, 60), P.T_HEAR - 0.3, 0.22)
pl(w.chime(523, 2.0), P.T_CRY, 0.14)
# eye and wings
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B3 - 0.35, 0.35)
pl(w.pad(P.B4 - P.B3, (261.6, 329.6, 392, 523.3)), P.B3, 0.1)
pl(w.sparkle(1.0), P.T_APPLE1 - 0.2, 0.15)
pl(w.chime(587, 2.2), P.T_APPLE1, 0.16)
pl(w.whoosh(0.9, 200, 2000, 0.6), P.T_HIDE - 0.2, 0.3)
pl(w.chime(440, 2.4), P.T_WINGS, 0.14)
# ishon
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B4 - 0.35, 0.35)
pl(w.drone(P.B5 - P.B4), P.B4, 0.16)
pl(w.riser(1.3), P.T_ISHON - 1.3, 0.3)
pl(w.hit(70, 34, 1.4), P.T_ISHON - 0.02, 0.8)
pl(w.chime(440, 2.2), P.T_ISHON, 0.25)
pl(w.sparkle(1.0), P.T_MAN - 0.2, 0.15)
pl(w.chime(659, 2.0), P.T_KEPT, 0.14)
# close
pl(w.whoosh(0.5, 400, 5000, 0.85), P.B5 - 0.35, 0.35)
pl(w.pad(P.DUR - P.B5, (261.6, 329.6, 392, 523.3)), P.B5, 0.13)
pl(w.hit(55, 32, 1.4), P.T_NOT - 0.02, 0.4)
pl(w.chime(523, 3.0), P.T_NOT, 0.2)
pl(w.hit(50, 30, 1.6), P.T_APPLE3 - 0.02, 0.45)
pl(w.chime(392, 3.0), P.T_APPLE3, 0.3)
pl(w.chime(587, 2.8), P.T_APPLE3 + 0.03, 0.18)
S.write("/home/claude/psalm17/sfx.wav")
