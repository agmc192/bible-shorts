"""Psalm 22 Short. Midnight blue lament -> a distant hill at dark noon (Matt 27:46) -> dawn and the nations turning.
Central image: a question mark held up to the sky, answered by light (bring your why; he still hears)."""
import sys, math, random
sys.path.insert(0, "/home/claude")
sys.path.insert(0, "/home/claude/psalm4")
import cairo
from engine import Episode, end_card, end_thumbnail, fit_text
import render as R
import render_v2 as V
import render_p2 as P
import render_p3 as Q
from render import (W, H, col, hexc, lerp, lerpc, clamp, seg, ease, eout, ein, draw_text, rounded,
                    F_SERIF, F_SERIF_I, F_SERIF_R, F_HEB, F_CAP, FONTS)
back_out, rays, dust, grade, kword = V.back_out, V.rays, V.dust, V.grade, V.kword
F_GRK = FONTS + "noto-serif/files/noto-serif-greek-700-normal.woff"

E = Episode(22)
wt, DUR = E.wt, E.dur
T_MILLION = wt("million"); T_AWAY = wt("away"); T_PSALM1 = wt("psalm", 1); T_CRY = wt("cry"); T_GOD2 = wt("god", 2)
T_FORSAKEN = wt("forsaken"); T_DAY = wt("day"); T_NIGHT = wt("night"); T_REST = wt("rest"); T_MOCK = wt("mock")
T_DIVIDE = wt("divide"); T_LOTS = wt("lots"); T_CENTURIES = wt("centuries"); T_JESUS = wt("jesus"); T_CROSS = wt("cross")
T_LINE = wt("line"); T_ELI1 = wt("aylee", 1); T_LEMA = wt("lehmah"); T_SAB = wt("sahbahkhtahnee"); T_JOHNS = wt("johns")
T_SOLDIERS = wt("soldiers"); T_FULFILLED = wt("fulfilled"); T_PSALM3 = wt("psalm", 3); T_DARK = wt("dark"); T_TURNS = wt("turns")
T_HIDDEN = wt("hidden"); T_FACE = wt("face"); T_HEARD = wt("heard"); T_NATIONS = wt("nations"); T_BORN = wt("born")
T_DONE = wt("done"); T_TODAY = wt("today"); T_HONEST = wt("honest"); T_BRING2 = wt("bring", 2); T_HEARS = wt("hears")

B1 = 0.0
B2 = T_PSALM1 - 0.35
B3 = T_CENTURIES - 0.35
B4 = T_PSALM3 - 0.45
B5 = T_TODAY - 0.35

E.zooms = [(0.1, 0.12), (T_AWAY, 0.08), (T_FORSAKEN, 0.1), (T_MOCK, 0.06), (T_LOTS, 0.06), (T_CROSS, 0.06),
           (T_SAB, 0.1), (T_FULFILLED, 0.06), (T_TURNS, 0.1), (T_HEARD, 0.08), (T_DONE, 0.12), (T_BRING2, 0.07), (T_HEARS, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_FORSAKEN, 12, 0.7)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_TURNS, (1, 0.93, 0.75), 0.45, 0.7), (T_DONE, (1, 0.95, 0.8), 0.4, 0.55),
             (T_HEARS, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5)]

NIGHT = hexc("#0E1226")
NIGHT2 = hexc("#2A2E4E")


def night_sky(ctx, t, k=0.0, stars=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(NIGHT, hexc("#F0B070"), k))
    g.add_color_stop_rgba(0.65, *lerpc(NIGHT2, hexc("#F7D9A0"), k))
    g.add_color_stop_rgba(1, *lerpc(hexc("#3A3A58"), hexc("#FBEBC8"), k))
    ctx.set_source(g); ctx.paint()
    r = random.Random(22)
    for i in range(140):
        x, y = r.uniform(0, W), r.uniform(0, 1400)
        a = (0.3 + 0.6 * abs(math.sin(t * 1.1 + i))) * (1 - k) * stars
        ctx.set_source_rgba(1, 0.97, 0.9, a); ctx.arc(x, y, r.uniform(1.2, 3.6), 0, 2 * math.pi); ctx.fill()


def qmark(ctx, cx, cy, s, c, alpha=1.0):
    draw_text(ctx, "?", F_SERIF, int(300 * s), c, cx, cy, alpha)


def cross(ctx, x, base, h, c, alpha=1.0):
    ctx.set_source_rgba(*c[:3], alpha)
    ctx.rectangle(x - h * 0.05, base - h, h * 0.1, h); ctx.fill()
    ctx.rectangle(x - h * 0.3, base - h * 0.78, h * 0.6, h * 0.09); ctx.fill()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a tiny figure under an enormous empty sky."""
    t = lt
    night_sky(ctx, t)
    ctx.set_source_rgba(*hexc("#141628")); ctx.move_to(0, 1600); ctx.curve_to(300, 1540, 780, 1540, W, 1600); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    Q.person(ctx, 540, 1585, 0.7, hexc("#06070E"), 0, 0, 0, 0.6)
    kword(ctx, "A MILLION MILES", t, T_MILLION - 0.1, 540, 420, 92, "#FBF6EC", T_AWAY - T_MILLION + 0.2)
    kword(ctx, "AWAY?", t, T_AWAY - 0.05, 540, 420, 140, "#E3B04B", B2 - T_AWAY + 0.2)
    grade(ctx, cool=0.1)


def scene2(ctx, lt):
    """Title; 'My God, my God, why have you forsaken me?'; day and night with no rest; mockers; garments divided by lot."""
    t = lt + B2
    dn = (math.sin((t - T_DAY) * 2.4) * 0.5 + 0.5) * ease(seg(t, T_DAY - 0.2, T_DAY + 0.2)) * (1 - ease(seg(t, T_REST, T_REST + 0.4)))
    night_sky(ctx, t, 0.35 * dn)
    ctx.set_source_rgba(*hexc("#1A1C30")); ctx.rectangle(0, 1460, W, H); ctx.fill()
    mk = ease(seg(t, T_MOCK - 0.3, T_MOCK))
    for k, x in enumerate((140, 260, 820, 940)):
        Q.person(ctx, x, 1470, 1.1, hexc("#0A0B16"), 0, 0, 0, 0.05, 0, mk)
        if mk > 0:
            ctx.set_source_rgba(0.04, 0.04, 0.08, mk); ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            d = 1 if x < 540 else -1
            ctx.move_to(x + d * 20, 1470 - 250); ctx.line_to(x + d * 120, 1470 - 300 + 10 * math.sin(t * 6 + k)); ctx.stroke()
    Q.person(ctx, 540, 1480, 1.7, hexc("#06070E"), 0.5, 0, 0, 0.9 * ease(seg(t, T_CRY - 0.3, T_GOD2)), 0.5)
    lt_ = ease(seg(t, T_DIVIDE - 0.2, T_LOTS + 0.2))
    if lt_ > 0:
        ctx.save(); ctx.translate(540, 1620)
        ctx.set_source_rgba(*hexc("#8A6A5A")[:3], lt_)
        ctx.move_to(-200, 0); ctx.line_to(-20, -40); ctx.line_to(-30, 40); ctx.close_path(); ctx.fill()
        ctx.move_to(200, 0); ctx.line_to(20, -40); ctx.line_to(30, 40); ctx.close_path(); ctx.fill()
        for k, (dx, rot) in enumerate(((-40, 0.3), (40, -0.4))):
            ctx.save(); ctx.translate(dx, -90 + 30 * math.sin(t * 8 + k)); ctx.rotate(rot + t * 3)
            ctx.set_source_rgba(0.95, 0.9, 0.8, lt_); rounded(ctx, -22, -22, 44, 44, 8); ctx.fill(); ctx.restore()
        ctx.restore()
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_GOD2 - 0.4, T_GOD2 - 0.1)))
    draw_text(ctx, "PSALM 22", F_SERIF, 150, "#FBF6EC", 540, 420, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#0E1226")
    draw_text(ctx, "opens with a cry", F_SERIF_I, 66, "#E8DCC8", 540, 545, ti * ease(seg(t, T_CRY - 0.4, T_CRY)))
    a1 = ease(seg(t, T_GOD2 - 0.3, T_GOD2)) * (1 - ease(seg(t, T_DAY - 0.4, T_DAY - 0.1)))
    P.tag(ctx, "Psalm 22:1", 540, 200, seg(t, T_GOD2 - 0.3, T_GOD2 + 0.1) if t < T_DAY - 0.2 else 0, 1.0, 250)
    fit_text(ctx, "My God, my God,", F_SERIF, 100, "#FBF6EC", 540, 360, a1, stroke=3, stroke_color="#0E1226")
    fit_text(ctx, "why have you forsaken me?", F_SERIF_I, 76, "#E3B04B", 540, 480, a1 * ease(seg(t, T_FORSAKEN - 0.5, T_FORSAKEN)), stroke=3, stroke_color="#0E1226")
    beats = [("by day and by night, no rest", T_DAY, T_MOCK - 0.3, "Psalm 22:2"), ("people mock him", T_MOCK, T_DIVIDE - 0.3, "Psalm 22:7"),
             ("they cast lots for his clothes", T_DIVIDE, B3 + 0.2, "Psalm 22:18")]
    for txt, a, b, ref in beats:
        al = ease(seg(t, a - 0.3, a)) * (1 - ease(seg(t, b - 0.1, b + 0.2)))
        if al > 0.01:
            P.tag(ctx, ref, 540, 200, 1.0, al, 250)
            fit_text(ctx, txt, F_SERIF_I, 74, "#FBF6EC", 540, 380, al, stroke=3, stroke_color="#0E1226")


GRK = "ΗΛΙ ΗΛΙ ΛΕΜΑ ΣΑΒΑΧΘΑΝΙ"


def scene3(ctx, lt):
    """Nugget: on the cross Jesus cried the psalm's first line (Matthew 27:46); John 19:24: the soldiers casting lots fulfilled it."""
    t = lt + B3
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#1A1418")); g.add_color_stop_rgba(1, *hexc("#3A2A2A"))
    ctx.set_source(g); ctx.paint()
    dust(ctx, t, 0.3, "gold2", 4, -8)
    ctx.set_source_rgba(*hexc("#100C0E")); ctx.move_to(0, 1500); ctx.curve_to(300, 1300, 780, 1300, W, 1500); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    ca = ease(seg(t, T_CROSS - 0.5, T_CROSS))
    for x, h in ((360, 300), (540, 380), (720, 300)):
        cross(ctx, x, 1360 - (40 if x == 540 else 10), h, hexc("#0A0708"), ca)
    P.tag(ctx, "Matthew 27:46", 540, 200, seg(t, T_JESUS - 0.3, T_JESUS + 0.1) if t < T_JOHNS - 0.2 else 0, 1.0, 300)
    a1 = ease(seg(t, T_CENTURIES - 0.2, T_JESUS)) * (1 - ease(seg(t, T_ELI1 - 0.4, T_ELI1 - 0.1)))
    fit_text(ctx, "Centuries later, on the cross,", F_SERIF_I, 64, "#E8DCC8", 540, 360, a1)
    fit_text(ctx, "Jesus cried its first line", F_SERIF, 76, "#FBF6EC", 540, 460, a1 * ease(seg(t, T_LINE - 0.5, T_LINE)))
    hb = ease(seg(t, T_ELI1 - 0.4, T_ELI1)) * (1 - ease(seg(t, T_JOHNS - 0.4, T_JOHNS - 0.1)))
    reveal = ease(seg(t, T_ELI1 - 0.3, T_SAB + 0.3))
    rays(ctx, 540, 520, 0, 2 * math.pi, 16, 900, hb * 0.35, t * 0.3)
    P.burn_word(ctx, GRK, F_GRK, 58, 540, 420, reveal, hb)
    fit_text(ctx, "ay-LEE, ay-LEE, LEH-mah sah-bahkh-TAH-nee", F_SERIF_I, 52, "#FBF6EC", 540, 540, hb * ease(seg(t, T_ELI1, T_ELI1 + 0.4)))
    fit_text(ctx, "“My God, my God, why have you forsaken me?”", F_SERIF_I, 46, "#E3B04B", 540, 620, hb * ease(seg(t, T_SAB, T_SAB + 0.5)))
    a3 = ease(seg(t, T_JOHNS - 0.3, T_JOHNS))
    P.tag(ctx, "John 19:23-24", 540, 200, seg(t, T_JOHNS - 0.3, T_JOHNS + 0.1), 1.0, 290)
    fit_text(ctx, "the soldiers cast lots for his clothes", F_SERIF_I, 62, "#FBF6EC", 540, 360, a3 * ease(seg(t, T_SOLDIERS - 0.3, T_SOLDIERS)))
    fit_text(ctx, "fulfilling this psalm", F_SERIF, 80, "#E3B04B", 540, 470, a3 * ease(seg(t, T_FULFILLED - 0.3, T_FULFILLED)))


def scene4(ctx, lt):
    """The turn: it doesn't end in the dark. He has not hidden his face; he heard. The nations turn; the unborn hear: he has done it."""
    t = lt + B4
    k = ease(seg(t, T_TURNS - 0.4, T_HEARD + 0.3))
    night_sky(ctx, t, k, 1.0)
    if k > 0:
        rays(ctx, 540, 1250, -math.pi, 0, 18, 1500, 0.6 * k, t * 0.2)
        g = cairo.RadialGradient(540, 1300, 30, 540, 1300, 500)
        g.add_color_stop_rgba(0, 1, 0.95, 0.75, k); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(540, 1300, 500, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*lerpc(hexc("#141628"), hexc("#B08A5A"), k)); ctx.move_to(0, 1500); ctx.curve_to(300, 1440, 780, 1440, W, 1500); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    Q.person(ctx, 540, 1490, 1.7, hexc("#2A1C14"), 0.5 * (1 - k), 0, 0, 0.2 + 0.7 * ease(seg(t, T_HEARD - 0.3, T_HEARD + 0.3)), 0.5 * (1 - k))
    n = int(12 * ease(seg(t, T_NATIONS - 0.3, T_BORN)))
    shades = ["#2A1C14", "#4A2E1E", "#6E5039", "#3B2A1E", "#8A6A44"]
    for i in range(n):
        x = 60 + i * 88 + (40 if i >= 6 else 0)
        if 420 < x < 660:
            continue
        Q.person(ctx, x, 1620, 0.75 if i % 3 else 0.5, hexc(shades[i % 5]), 0, 0, 0, 0.6, 0)
    draw_text(ctx, "But it doesn’t end in the dark.", F_SERIF_I, 64, "#FBF6EC", 540, 360, ease(seg(t, T_PSALM3 - 0.2, T_DARK)) * (1 - ease(seg(t, T_HIDDEN - 0.4, T_HIDDEN - 0.1))), stroke=2, stroke_color="#0E1226")
    a2 = ease(seg(t, T_HIDDEN - 0.3, T_HIDDEN)) * (1 - ease(seg(t, T_NATIONS - 0.4, T_NATIONS - 0.1)))
    P.tag(ctx, "Psalm 22:24", 540, 200, seg(t, T_HIDDEN - 0.3, T_HIDDEN + 0.1) if t < T_NATIONS - 0.3 else 0, 1.0, 260)
    fit_text(ctx, "He has not hidden his face.", F_SERIF, 78, "#3B2A1E", 540, 360, a2)
    fit_text(ctx, "He heard when he cried.", F_SERIF_I, 72, "#7A4E14", 540, 470, a2 * ease(seg(t, T_HEARD - 0.3, T_HEARD)))
    a3 = ease(seg(t, T_NATIONS - 0.3, T_NATIONS))
    P.tag(ctx, "Psalm 22:27-31", 540, 200, seg(t, T_NATIONS - 0.3, T_NATIONS + 0.1), 1.0, 300)
    fit_text(ctx, "the nations turn to the Lord", F_SERIF_I, 68, "#3B2A1E", 540, 360, a3)
    fit_text(ctx, "“He has done it.”", F_SERIF, 110, "#A8741A", 540, 490, ease(seg(t, T_DONE - 0.4, T_DONE)), 0.9 + 0.1 * back_out(seg(t, T_DONE - 0.3, T_DONE + 0.3)))


def scene5(ctx, lt):
    """Close: bring God your honest why. End card; loop."""
    t = lt + B5
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_BRING2 - 0.4, T_BRING2))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    ctx.push_group(); ICON(ctx, 540, 1050); ctx.pop_group_to_source(); ctx.paint_with_alpha(ca)
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "bring God your honest why", F_SERIF, 70, "#A8741A", 540, 460, ca * ease(seg(t, T_HONEST - 0.3, T_HONEST)))
    end_card(ctx, t, "PSALM 22", ICON, "Bring your why.", "He still hears.", T_BRING2, T_HEARS)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    c.set_source_rgba(*hexc("#C9962E")); c.set_line_width(9)
    for r in (120, 175, 230):
        c.arc(x, y + 20, r, -math.pi * 0.85, -math.pi * 0.15); c.stroke()
    qmark(c, x, y + 30, 0.6, "#3B2A1E")

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, DUR + 1, scene5)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 22", ICON, "Bring your why.", "He still hears.", f"{E.dir}/psalm22_thumbnail.png")
    else:
        E.main(sys.argv)
