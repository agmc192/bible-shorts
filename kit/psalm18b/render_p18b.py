"""Psalm 18 Part 2 Short. Brick-red and slate at the wall -> lamplight -> mountain dawn -> a wide plain -> many nations.
Central image: the figure leaping over a wall (By my God I can leap over a wall)."""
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
                    F_SERIF, F_SERIF_I, F_SERIF_R, F_HEB, F_CAP)
back_out, rays, dust, grade, kword = V.back_out, V.rays, V.dust, V.grade, V.kword

E = Episode("18b")
wt, DUR = E.wt, E.dur
T_WALL1 = wt("wall", 1); T_OVER1 = wt("over", 1); T_SECOND = wt("second"); T_PSALM = wt("psalm"); T_BACK = wt("back")
T_SAYS = wt("says", 1); T_GOD2 = wt("god", 2); T_LEAP = wt("leap"); T_WALL2 = wt("wall", 2); T_LIGHTS = wt("lights")
T_LAMP = wt("lamp"); T_DARKNESS = wt("darkness"); T_LIGHT = wt("light"); T_FEET1 = wt("feet", 1); T_DEER = wt("deers")
T_HEIGHTS = wt("heights"); T_WIDE = wt("wide"); T_WALK = wt("walk"); T_SLIP = wt("slip"); T_THEN = wt("then")
T_PRAISE1 = wt("praise", 1); T_PRAISE2 = wt("praise", 2); T_NATIONS1 = wt("nations", 1); T_PAUL = wt("paul")
T_ROMANS = wt("romans"); T_NATIONS2 = wt("nations", 2); T_MERCY = wt("mercy"); T_CHRIST = wt("christ"); T_TODAY = wt("today")
T_NAME = wt("name"); T_BRING = wt("bring"); T_CLIMB = wt("climb"); T_YOUR = wt("your", 2); T_STRENGTH = wt("strength")

B1 = 0.0
B2 = T_SECOND - 0.35
B3 = T_LIGHTS - 0.4
B4 = T_THEN - 0.35
B5 = T_TODAY - 0.5

E.zooms = [(0.1, 0.12), (T_WALL1, 0.08), (T_LEAP, 0.1), (T_LIGHT, 0.1), (T_HEIGHTS, 0.07), (T_WIDE, 0.06),
           (T_NATIONS1, 0.08), (T_ROMANS, 0.08), (T_CHRIST, 0.1), (T_YOUR, 0.07), (T_STRENGTH, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_LEAP + 0.5, 12, 0.5)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_LIGHT, (1, 0.93, 0.7), 0.45, 0.6), (T_CHRIST, (1, 0.9, 0.6), 0.3, 0.45),
             (T_STRENGTH, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5)]

BRICK = hexc("#9A4A34")
BRICK2 = hexc("#7A3828")
SLATE = hexc("#4A5260")


def wall(ctx, cx, base, w, h, alpha=1.0):
    ctx.save()
    ctx.rectangle(cx - w / 2, base - h, w, h); ctx.clip()
    ctx.set_source_rgba(*BRICK2[:3], alpha); ctx.paint()
    bh, bw = 56, 120
    for r in range(int(h / bh) + 1):
        y = base - (r + 1) * bh
        off = (r % 2) * bw / 2
        for k in range(int(w / bw) + 2):
            x = cx - w / 2 - off + k * bw
            ctx.set_source_rgba(*lerpc(BRICK, hexc("#B05A40"), ((r * 7 + k * 3) % 5) / 5)[:3], alpha)
            rounded(ctx, x + 4, y + 4, bw - 8, bh - 8, 6); ctx.fill()
    ctx.restore()


def leaper(ctx, t, t0, t1, x0, x1, base, top, s, c, alpha=1.0):
    """A figure that runs and leaps in an arc from x0 to x1 between t0 and t1."""
    u = clamp((t - t0) / max(0.01, t1 - t0))
    e = ease(u)
    x = lerp(x0, x1, e)
    y = base - (base - top) * 4 * e * (1 - e) if 0 < u < 1 else base
    Q.person(ctx, x, y, s, c, 0, 0, 0, 0.9 if 0 < u < 1 else 0.3, 0, alpha)


def mountains(ctx, t, k=1.0, alpha=1.0):
    ctx.set_source_rgba(*lerpc(hexc("#6A6A78"), hexc("#C08A5A"), k)[:3], alpha)
    ctx.move_to(-50, 1500); ctx.line_to(260, 980); ctx.line_to(420, 1140); ctx.line_to(640, 760); ctx.line_to(880, 1120); ctx.line_to(1130, 900)
    ctx.line_to(1130, H); ctx.line_to(-50, H); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*lerpc(hexc("#4A4A58"), hexc("#8A5E3A"), k)[:3], alpha)
    ctx.move_to(-50, 1600); ctx.line_to(300, 1300); ctx.line_to(600, 1500); ctx.line_to(900, 1280); ctx.line_to(1130, 1450)
    ctx.line_to(1130, H); ctx.line_to(-50, H); ctx.close_path(); ctx.fill()


def lamp(ctx, cx, cy, s, lit, alpha=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    if lit > 0:
        g = cairo.RadialGradient(0, -60, 5, 0, -60, 700)
        g.add_color_stop_rgba(0, 1, 0.85, 0.45, 0.9 * lit * alpha); g.add_color_stop_rgba(1, 1, 0.75, 0.35, 0)
        ctx.set_source(g); ctx.arc(0, -60, 700, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#B5773A")[:3], alpha)
    ctx.move_to(-130, 0); ctx.curve_to(-120, 60, 120, 60, 160, 0); ctx.line_to(230, -30); ctx.line_to(150, -20); ctx.curve_to(100, -40, -100, -40, -130, 0); ctx.fill()
    ctx.set_source_rgba(*hexc("#7A4E24")[:3], alpha); ctx.rectangle(-30, 40, 60, 40); ctx.fill()
    if lit > 0:
        fl = 1 + 0.08 * math.sin(cy + lit * 40)
        ctx.set_source_rgba(1, 0.8, 0.3, lit * alpha)
        ctx.move_to(200, -30); ctx.curve_to(180, -80 * fl, 220, -120 * fl, 215, -150 * fl); ctx.curve_to(245, -100 * fl, 250, -70, 225, -30); ctx.fill()
        ctx.set_source_rgba(1, 0.97, 0.8, lit * alpha)
        ctx.move_to(208, -35); ctx.curve_to(200, -70, 215, -95, 214, -110); ctx.curve_to(232, -80, 235, -60, 222, -35); ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a small figure faces a towering wall."""
    t = lt
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *SLATE); g.add_color_stop_rgba(1, *hexc("#7A7E88"))
    ctx.set_source(g); ctx.paint()
    rise = ease(seg(t, 0.0, T_WALL1 + 0.3))
    wall(ctx, 700, 1500, 760, lerp(500, 1150, rise))
    ctx.set_source_rgba(*hexc("#3A3E48")); ctx.rectangle(0, 1500, W, H); ctx.fill()
    Q.person(ctx, 230, 1505, 1.4, hexc("#1E2228"), 0, 0, 0, 0.1)
    kword(ctx, "THE WALL", t, T_WALL1 - 0.1, 540, 300, 130, "#FBF6EC", T_OVER1 - T_WALL1 + 0.6)
    grade(ctx, desat=0.25)


def scene2(ctx, lt):
    """Title; David looks back; 'By my God I can leap over a wall' — the figure leaps it."""
    t = lt + B2
    k = ease(seg(t, T_GOD2 - 0.3, T_WALL2 + 0.3))
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(SLATE, hexc("#F0B86E"), k)); g.add_color_stop_rgba(1, *lerpc(hexc("#7A7E88"), hexc("#FBEBC8"), k))
    ctx.set_source(g); ctx.paint()
    rays(ctx, 540, 900, 0, 2 * math.pi, 18, 1200, 0.45 * k, t * 0.2)
    wall(ctx, 560, 1500, 300, 520)
    ctx.set_source_rgba(*lerpc(hexc("#3A3E48"), hexc("#8A6A44"), k)); ctx.rectangle(0, 1500, W, H); ctx.fill()
    leaper(ctx, t, T_LEAP - 0.2, T_WALL2 + 0.4, 200, 880, 1505, 780, 1.4, hexc("#2A1C14"))
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_SAYS - 0.3, T_SAYS)))
    draw_text(ctx, "PSALM 18", F_SERIF, 150, "#FBF6EC", 540, 380, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#2E3238")
    draw_text(ctx, "Part 2", F_SERIF_I, 70, "#F2D58A", 540, 500, ti, stroke=2, stroke_color="#2E3238")
    draw_text(ctx, "David looks back", F_SERIF_I, 64, "#FBF6EC", 540, 600, ti * ease(seg(t, T_BACK - 0.3, T_BACK)), stroke=2, stroke_color="#2E3238")
    P.tag(ctx, "Psalm 18:29", 540, 200, seg(t, T_GOD2 - 0.3, T_GOD2 + 0.1), 1.0, 260)
    fit_text(ctx, "By my God", F_SERIF_I, 80, "#3B2A1E", 540, 360, ease(seg(t, T_GOD2 - 0.3, T_GOD2)))
    fit_text(ctx, "I can leap over a wall", F_SERIF, 92, "#A8741A", 540, 480, ease(seg(t, T_LEAP - 0.3, T_LEAP)),
             0.94 + 0.06 * back_out(seg(t, T_WALL2 - 0.3, T_WALL2 + 0.2)))


def scene3(ctx, lt):
    """Lamp in the dark -> feet like a deer's on the heights -> a wide place to walk."""
    t = lt + B3
    k = ease(seg(t, T_FEET1 - 0.5, T_FEET1))
    k2 = ease(seg(t, T_WIDE - 0.5, T_WIDE))
    if k < 1:
        ctx.save(); ctx.push_group()
        R.bg(ctx, hexc("#120E12"))
        lit = ease(seg(t, T_LAMP - 0.3, T_LIGHT))
        lamp(ctx, 500, 1100, 1.5, lit)
        P.tag(ctx, "Psalm 18:28", 540, 200, seg(t, T_LIGHTS - 0.2, T_LIGHTS + 0.2), 1.0, 260)
        fit_text(ctx, "God lights my lamp", F_SERIF, 84, "#FBF6EC", 540, 360, ease(seg(t, T_LIGHTS - 0.3, T_LAMP)))
        fit_text(ctx, "and turns my darkness to light", F_SERIF_I, 66, "#F2D58A", 540, 470, ease(seg(t, T_DARKNESS - 0.3, T_LIGHT)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - k); ctx.restore()
    if k > 0:
        ctx.save(); ctx.push_group()
        g = cairo.LinearGradient(0, 0, 0, H)
        g.add_color_stop_rgba(0, *hexc("#F0B86E")); g.add_color_stop_rgba(1, *hexc("#FBEBC8"))
        ctx.set_source(g); ctx.paint()
        rays(ctx, 640, 700, 0, 2 * math.pi, 16, 1300, 0.45, t * 0.2)
        if k2 < 1:
            mountains(ctx, t, 1.0, 1 - k2)
            up = ease(seg(t, T_DEER - 0.3, T_HEIGHTS + 0.3))
            Q.person(ctx, lerp(380, 640, up), lerp(1150, 765, up), 0.9, hexc("#2A1C14"), 0, 0, 0, 0.3 + 0.5 * up, 0, 1 - k2)
            P.tag(ctx, "Psalm 18:33", 540, 200, seg(t, T_FEET1 - 0.2, T_FEET1 + 0.2) * (1 - k2), 1.0, 260)
            fit_text(ctx, "feet like a deer’s,", F_SERIF, 84, "#3B2A1E", 540, 360, ease(seg(t, T_FEET1 - 0.3, T_DEER)) * (1 - k2))
            fit_text(ctx, "sure on the heights", F_SERIF_I, 72, "#7A4E14", 540, 470, ease(seg(t, T_HEIGHTS - 0.3, T_HEIGHTS)) * (1 - k2))
        if k2 > 0:
            ctx.set_source_rgba(*hexc("#9CBE62")[:3], k2)
            ctx.move_to(0, 1150); ctx.curve_to(400, 1100, 700, 1120, W, 1140); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
            ctx.set_source_rgba(*hexc("#E8D2A0")[:3], k2)
            ctx.move_to(440, 1150); ctx.line_to(640, 1150); ctx.line_to(1000, H); ctx.line_to(80, H); ctx.close_path(); ctx.fill()
            walk = ease(seg(t, T_WALK - 0.3, B4 + 0.3))
            Q.person(ctx, 540, lerp(1700, 1500, walk), lerp(1.4, 1.1, walk), hexc("#2A1C14"), 0, 0, 0, 0.15, 0, k2)
            P.tag(ctx, "Psalm 18:36", 540, 200, seg(t, T_WIDE - 0.2, T_WIDE + 0.2), k2, 260)
            fit_text(ctx, "a wide place to walk", F_SERIF, 84, "#3B2A1E", 540, 360, ease(seg(t, T_WIDE - 0.3, T_WALK)) * k2)
            fit_text(ctx, "so my feet don’t slip", F_SERIF_I, 72, "#7A4E14", 540, 470, ease(seg(t, T_SLIP - 0.3, T_SLIP)) * k2)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(k); ctx.restore()


def scene4(ctx, lt):
    """'I will praise you among the nations' (18:49); Paul quotes it in Romans 15:9: the nations praising God for his mercy."""
    t = lt + B4
    R.bg(ctx, hexc("#EAD2A4"))
    rays(ctx, 540, 820, 0, 2 * math.pi, 20, 1300, 0.45, t * 0.2)
    g = cairo.RadialGradient(540, 820, 60, 540, 820, 330)
    g.add_color_stop_rgba(0, *hexc("#8FB6C0")); g.add_color_stop_rgba(1, *hexc("#4E7E8A"))
    ga = ease(seg(t, B4, B4 + 0.7))
    ctx.set_source(g); ctx.arc(540, 820, 300 * ga, 0, 2 * math.pi); ctx.fill()
    if ga > 0:
        ctx.set_source_rgba(*hexc("#7FAA4E")[:3], ga)
        for cx, cy, rx, ry in ((450, 740, 110, 70), (640, 860, 90, 120), (500, 940, 70, 50), (660, 700, 60, 40)):
            ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    r = random.Random(49)
    n = int(14 * ease(seg(t, T_NATIONS1 - 0.2, T_NATIONS2 + 0.5)))
    shades = ["#2A1C14", "#4A2E1E", "#6E5039", "#3B2A1E", "#8A6A44"]
    for k in range(14):
        if k >= n:
            break
        a = math.pi * (0.1 + 0.8 * k / 13) + math.pi
        x = 540 + 440 * math.cos(a) * -1
        y = 1560 - 60 * math.sin(k)
        x = 70 + k * 72
        Q.person(ctx, x, 1600 + 20 * (k % 2), 0.8, hexc(shades[k % 5]), 0, 0, 0, 0.7 + 0.2 * math.sin(t * 3 + k))
    draw_text(ctx, "he ends with praise", F_SERIF_I, 64, "#3B2A1E", 540, 330, ease(seg(t, T_THEN - 0.1, T_PRAISE1)) * (1 - ease(seg(t, T_PRAISE2 - 0.5, T_PRAISE2 - 0.2))))
    a1 = ease(seg(t, T_PRAISE2 - 0.3, T_PRAISE2)) * (1 - ease(seg(t, T_PAUL - 0.4, T_PAUL - 0.1)))
    P.tag(ctx, "Psalm 18:49", 540, 200, seg(t, T_PRAISE2 - 0.2, T_PRAISE2 + 0.2) if t < T_PAUL - 0.2 else 0, 1.0, 260)
    fit_text(ctx, "I will praise you", F_SERIF, 88, "#3B2A1E", 540, 330, a1)
    fit_text(ctx, "among the nations", F_SERIF_I, 76, "#A8741A", 540, 440, a1 * ease(seg(t, T_NATIONS1 - 0.3, T_NATIONS1)))
    a2 = ease(seg(t, T_PAUL - 0.3, T_PAUL))
    P.tag(ctx, "Romans 15:8-9", 540, 200, seg(t, T_ROMANS - 0.3, T_ROMANS + 0.1), 1.0, 280)
    fit_text(ctx, "Paul quotes it", F_SERIF_I, 70, "#3B2A1E", 540, 330, a2 * (1 - ease(seg(t, T_NATIONS2 - 0.5, T_NATIONS2 - 0.2))))
    fit_text(ctx, "the nations praise God", F_SERIF, 76, "#3B2A1E", 540, 330, ease(seg(t, T_NATIONS2 - 0.4, T_NATIONS2)))
    fit_text(ctx, "for his mercy", F_SERIF_I, 70, "#7A4E14", 540, 440, ease(seg(t, T_MERCY - 0.3, T_MERCY)))
    fit_text(ctx, "through Christ", F_SERIF, 96, "#A8741A", 540, 1200, ease(seg(t, T_CHRIST - 0.3, T_CHRIST)),
             0.92 + 0.08 * back_out(seg(t, T_CHRIST - 0.3, T_CHRIST + 0.2)))


def scene5(ctx, lt):
    """Close: name your wall, bring it to God before you climb. End card; loop."""
    t = lt + B5
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_YOUR - 0.4, T_YOUR))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    P.verse_card(ctx, 540, 900, 760, 380, ca, 0.95 + 0.05 * back_out(seg(lt, 0.0, 0.4)))
    draw_text(ctx, "name your wall", F_SERIF_I, 74, "#3B2A1E", 540, 840, ca * ease(seg(t, T_NAME - 0.3, T_NAME)))
    draw_text(ctx, "bring it to God first", F_SERIF, 56, "#8A6A44", 540, 950, ca * ease(seg(t, T_BRING - 0.3, T_BRING)))
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    end_card(ctx, t, "PSALM 18", ICON, "Your wall.", "His strength.", T_YOUR, T_STRENGTH, sub="Part 2 · in a minute")
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    wall(c, x, y + 150, 150, 200)
    c.set_source_rgba(*hexc("#C9962E")); c.set_line_width(7); c.set_dash([16, 12])
    c.move_to(x - 230, y + 150); c.curve_to(x - 120, y - 170, x + 120, y - 170, x + 230, y + 150); c.stroke(); c.set_dash([])
    Q.person(c, x, y - 70, 0.55, hexc("#2A1C14"), 0, 0, 0, 0.9)

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, DUR + 1, scene5)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 18", ICON, "Your wall.", "His strength.", f"{E.dir}/psalm18b_thumbnail.png", sub="Part 2 · in a minute")
    else:
        E.main(sys.argv)
