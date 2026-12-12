"""Psalm 18 Part 1 Short. Deep-sea teal and storm grey -> dawn gold; a figure going under; cords that bind;
a sky that bows down; a great hand that draws him out of deep waters. Central image: the rescuing hand."""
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

E = Episode("18a")
wt, DUR = E.wt, E.dur
T_RESCUE = wt("rescue"); T_YOURSELF = wt("yourself"); T_PSALM = wt("psalm"); T_SONG = wt("song"); T_RESCUED1 = wt("rescued", 1)
T_ENEMIES = wt("enemies"); T_SAUL = wt("saul"); T_AFFECTION = wt("affection"); T_LOVE = wt("love"); T_STRENGTH = wt("strength")
T_HEBREW = wt("hebrew"); T_ERCH = wt("erkhahmkha"); T_ROOT = wt("root"); T_COMPASSION = wt("compassion"); T_THEN = wt("then")
T_CORDS = wt("cords"); T_DEATH = wt("death"); T_CRIED = wt("cried"); T_HEARD = wt("heard"); T_EARTH = wt("earth"); T_SHOOK = wt("shook")
T_BOWED = wt("bowed"); T_HEAVENS = wt("heavens"); T_CAME = wt("came"); T_REACHED = wt("reached"); T_DREW = wt("drew")
T_WATERS = wt("waters"); T_WHY = wt("why"); T_RESCUED2 = wt("rescued", 2); T_DELIGHTED1 = wt("delighted", 1)
T_TODAY = wt("today"); T_PLAINLY = wt("plainly"); T_RESCUING = wt("rescuing"); T_NOT = wt("not"); T_DELIGHTED2 = wt("delighted", 2)

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_HEBREW - 0.45
B4 = T_THEN - 0.35
B5 = T_WHY - 0.45
B6 = T_TODAY - 0.55

E.zooms = [(0.1, 0.12), (T_RESCUE, 0.08), (T_SAUL, 0.06), (T_LOVE, 0.08), (T_ERCH, 0.12), (T_CORDS, 0.07),
           (T_SHOOK, 0.1), (T_CAME, 0.08), (T_WATERS, 0.08), (T_DELIGHTED1, 0.1), (T_NOT, 0.07), (T_DELIGHTED2, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_EARTH - 0.1, 26, 1.3)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_ERCH, (1, 0.88, 0.55), 0.3, 0.4), (T_CAME, (1, 0.95, 0.8), 0.4, 0.5),
             (T_DELIGHTED1, (1, 0.93, 0.7), 0.4, 0.55), (T_DELIGHTED2, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5, B6)]

SEA1 = hexc("#0E2A33")
SEA2 = hexc("#2D6470")
STORM = hexc("#3A3E48")


def water(ctx, t, level, alpha=1.0, gold=0.0):
    """Deep water from y=level down, with a rolling surface."""
    g = cairo.LinearGradient(0, level, 0, H)
    g.add_color_stop_rgba(0, *lerpc(SEA2, hexc("#E8C98A"), gold)[:3], alpha)
    g.add_color_stop_rgba(1, *lerpc(SEA1, hexc("#8A6A3A"), gold)[:3], alpha)
    ctx.set_source(g)
    ctx.move_to(0, level)
    for i in range(41):
        x = i * W / 40
        ctx.line_to(x, level + 14 * math.sin(t * 2.2 + i * 0.6) + 8 * math.sin(t * 3.1 + i * 1.3))
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()


def bubbles(ctx, t, x0, y0, alpha):
    r = random.Random(18)
    for k in range(12):
        u = (t * 0.5 + k / 12) % 1
        x = x0 + r.uniform(-60, 60) + 12 * math.sin(t * 3 + k)
        y = y0 - 600 * u
        ctx.set_source_rgba(0.85, 0.95, 1, alpha * (1 - u) * 0.6)
        ctx.set_line_width(3); ctx.arc(x, y, 6 + 8 * r.random(), 0, 2 * math.pi); ctx.stroke()


def hand(ctx, x, y, s, alpha=1.0, color=None, open_=1.0):
    """A large open hand reaching down, palm toward viewer; (x, y) = fingertips' centre."""
    if alpha <= 0.01:
        return
    c = color or hexc("#F2D58A")
    ctx.save()
    ctx.translate(x, y)
    ctx.scale(s, s)
    ctx.set_source_rgba(*c[:3], alpha)
    # arm/wrist from above
    ctx.rectangle(-70, -900, 140, 700); ctx.fill()
    rounded(ctx, -120, -260, 240, 220, 70); ctx.fill()
    for k, (fx, L) in enumerate(((-90, 150), (-30, 185), (30, 180), (90, 150))):
        ctx.save(); ctx.translate(fx, -60); ctx.rotate((fx / 300) * open_)
        rounded(ctx, -24, -20, 48, L, 24); ctx.fill(); ctx.restore()
    ctx.save(); ctx.translate(-125, -170); ctx.rotate(0.9 * open_ + 0.2)
    rounded(ctx, -24, -10, 48, 140, 24); ctx.fill(); ctx.restore()
    ctx.restore()


def cords(ctx, t, cx, cy, wrap, alpha):
    """Dark cords that coil around a figure."""
    if wrap <= 0.01:
        return
    ctx.set_source_rgba(0.08, 0.06, 0.06, alpha)
    ctx.set_line_width(14); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(5):
        y = cy - 260 + k * 60
        ctx.move_to(lerp(cx - 560, cx - 95, wrap), y + 40 * math.sin(t * 2 + k))
        ctx.curve_to(cx - 130, y - 30, cx + 130, y + 30, cx + lerp(560, 95, wrap), y + 20 * math.sin(t * 2.3 + k))
        ctx.stroke()


def sky_bow(ctx, t, bow, alpha=1.0):
    """The heavens bend down: a bright arch that lowers."""
    if bow <= 0.01:
        return
    y = lerp(-200, 520, bow)
    g = cairo.RadialGradient(540, y - 200, 50, 540, y - 200, 900)
    g.add_color_stop_rgba(0, 1, 0.95, 0.8, 0.95 * alpha)
    g.add_color_stop_rgba(1, 1, 0.85, 0.55, 0)
    ctx.set_source(g)
    ctx.move_to(-100, -100); ctx.line_to(W + 100, -100); ctx.line_to(W + 100, y - 300)
    ctx.curve_to(800, y + 120, 280, y + 120, -100, y - 300); ctx.close_path(); ctx.fill()
    rays(ctx, 540, y - 100, 0.2, math.pi - 0.2, 16, 1400, 0.6 * bow * alpha, t * 0.2)


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a figure going under deep water, one hand up."""
    t = lt
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *STORM); g.add_color_stop_rgba(1, *hexc("#5A6670"))
    ctx.set_source(g); ctx.paint()
    sink = ease(seg(t, 0.0, B2))
    Q.person(ctx, 540, lerp(1150, 1420, sink), 1.6, hexc("#141A20"), 0, 0, 0, 0.9, 0)
    water(ctx, t, 1000, 0.92)
    bubbles(ctx, t, 540, 1500, 0.8)
    kword(ctx, "RESCUE?", t, T_RESCUE - 0.05, 540, 380, 140, "#FBF6EC", T_YOURSELF - T_RESCUE + 0.4)
    grade(ctx, cool=0.12, desat=0.2)


def scene2(ctx, lt):
    """Title + heading: the day the Lord rescued him from all his enemies, and from Saul. 'I love you, Lord, my strength.'"""
    t = lt + B2
    k = ease(seg(t, T_AFFECTION - 0.4, T_LOVE + 0.3))
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#3E4A55"), hexc("#F0B86E"), k)); g.add_color_stop_rgba(1, *lerpc(hexc("#7A7A70"), hexc("#FBEBC8"), k))
    ctx.set_source(g); ctx.paint()
    rays(ctx, 540, 1250, -math.pi, 0, 16, 1300, 0.5 * k, t * 0.15)
    ctx.set_source_rgba(*lerpc(hexc("#4A443A"), hexc("#8A6A44"), k)); ctx.move_to(0, 1500); ctx.curve_to(300, 1350, 700, 1350, W, 1480); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    ea = ease(seg(t, T_ENEMIES - 0.3, T_ENEMIES)) * (1 - k)
    for x, s in ((120, 1.2), (240, 1.0), (880, 1.1), (990, 1.25)):
        Q.person(ctx, x, 1470, s, hexc("#1E1A18"), 0, 0, 0, 0.05, 0, ea)
        ctx.set_source_rgba(0.12, 0.1, 0.09, ea); ctx.set_line_width(6); ctx.move_to(x + 30 * s, 1470 - 230 * s); ctx.line_to(x + 50 * s, 1470 - 420 * s); ctx.stroke()
    Q.person(ctx, 540, 1430, 1.9, hexc("#2A1C14"), 0, 0, 0, 0.1 + 0.6 * k)
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_SONG - 0.1, T_SONG + 0.2)))
    draw_text(ctx, "PSALM 18", F_SERIF, 150, "#FBF6EC", 540, 400, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#2E3238")
    draw_text(ctx, "Part 1", F_SERIF_I, 70, "#F2D58A", 540, 520, ti, stroke=2, stroke_color="#2E3238")
    ha = ease(seg(t, T_SONG, T_RESCUED1)) * (1 - ease(seg(t, T_AFFECTION - 0.4, T_AFFECTION - 0.1)))
    P.tag(ctx, "Psalm 18, heading", 540, 200, seg(t, T_SONG, T_SONG + 0.4) if t < T_AFFECTION else 0, 1.0, 400)
    fit_text(ctx, "the day the Lord rescued him", F_SERIF, 74, "#FBF6EC", 540, 360, ha, stroke=3, stroke_color="#2E3238")
    fit_text(ctx, "from all his enemies", F_SERIF_I, 64, "#E8DCC8", 540, 470, ha * ease(seg(t, T_ENEMIES - 0.3, T_ENEMIES)), stroke=2, stroke_color="#2E3238")
    fit_text(ctx, "and from Saul", F_SERIF_I, 64, "#F2D58A", 540, 560, ha * ease(seg(t, T_SAUL - 0.3, T_SAUL)), stroke=2, stroke_color="#2E3238")
    P.tag(ctx, "Psalm 18:1", 540, 200, seg(t, T_LOVE - 0.3, T_LOVE + 0.1), 1.0, 250)
    fit_text(ctx, "I love you, Lord,", F_SERIF, 100, "#3B2A1E", 540, 380, ease(seg(t, T_LOVE - 0.4, T_LOVE)), 0.94 + 0.06 * back_out(seg(t, T_LOVE - 0.3, T_LOVE + 0.2)))
    fit_text(ctx, "my strength.", F_SERIF_I, 86, "#A8741A", 540, 500, ease(seg(t, T_STRENGTH - 0.3, T_STRENGTH)))


HEB = "אֶרְחָמְךָ"


def scene3(ctx, lt):
    """Nugget: erchamkha, from racham: deep, tender compassion."""
    t = lt + B3
    R.bg(ctx, hexc("#2A1D24"))
    dust(ctx, t, 0.5, "gold2", 6, -12)
    hb = ease(seg(t, T_ERCH - 0.45, T_ERCH - 0.1))
    reveal = ease(seg(t, T_ERCH - 0.4, T_ERCH + 0.6))
    rays(ctx, 540, 640, 0, 2 * math.pi, 18, 1000, hb * 0.5, t * 0.4)
    draw_text(ctx, "In Hebrew, “I love you” is", F_SERIF_I, 60, "#E8DCC8", 540, 380, ease(seg(t, T_HEBREW - 0.3, T_HEBREW)))
    P.burn_word(ctx, HEB, F_HEB, 220, 540, 640, reveal, hb, rtl=True)
    draw_text(ctx, "er-khahm-KHA", F_SERIF_I, 84, "#FBF6EC", 540, 830, ease(seg(t, T_ERCH, T_ERCH + 0.3)))
    draw_text(ctx, "from a root for", F_SERIF_I, 58, "#E8DCC8", 540, 1000, ease(seg(t, T_ROOT - 0.3, T_ROOT)))
    fit_text(ctx, "deep, tender compassion", F_SERIF, 76, "#E3B04B", 540, 1110, ease(seg(t, T_ROOT, T_COMPASSION)))
    hg = ease(seg(t, T_COMPASSION - 0.4, T_COMPASSION + 0.4))
    g = cairo.RadialGradient(540, 1400, 10, 540, 1400, 300)
    g.add_color_stop_rgba(0, 1, 0.75, 0.5, 0.6 * hg); g.add_color_stop_rgba(1, 1, 0.7, 0.4, 0)
    ctx.set_source(g); ctx.arc(540, 1400, 300, 0, 2 * math.pi); ctx.fill()


def scene4(ctx, lt):
    """The story: cords of death; he cries; the earth shakes; God bows the heavens and comes down; draws him out of deep waters."""
    t = lt + B4
    bow = ease(seg(t, T_BOWED - 0.3, T_CAME + 0.2))
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#1E2228"), hexc("#3E4A60"), bow)); g.add_color_stop_rgba(1, *lerpc(STORM, hexc("#5A6A78"), bow))
    ctx.set_source(g); ctx.paint()
    hg = cairo.RadialGradient(540, 1250, 40, 540, 1250, 520)
    hg.add_color_stop_rgba(0, 0.55, 0.62, 0.7, 0.55); hg.add_color_stop_rgba(1, 0.55, 0.62, 0.7, 0)
    ctx.set_source(hg); ctx.arc(540, 1250, 520, 0, 2 * math.pi); ctx.fill()
    sky_bow(ctx, t, bow)
    lift = ease(seg(t, T_DREW - 0.2, T_WATERS + 0.4))
    py = lerp(1430, 1120, lift)
    Q.person(ctx, 540, py, 1.5, hexc("#141A20"), 0.3 * (1 - lift), 0, 0, 0.9 * ease(seg(t, T_CRIED - 0.3, T_CRIED)), 0)
    cords(ctx, t, 540, py - 20, ease(seg(t, T_CORDS - 0.3, T_DEATH + 0.3)), 1.0 - ease(seg(t, T_DREW - 0.3, T_DREW + 0.2)))
    quake = ease(seg(t, T_EARTH - 0.2, T_EARTH)) * (1 - ease(seg(t, T_SHOOK + 0.4, T_SHOOK + 0.9)))
    lvl = 1330 + 30 * quake * math.sin(t * 30)
    water(ctx, t, lvl + 120 * lift, 0.9, 0.3 * lift)
    ra = ease(seg(t, T_REACHED - 0.4, T_REACHED + 0.3))
    hand(ctx, 540, lerp(-200, py - 330, ra), 0.9, ra)
    if quake > 0:
        ctx.set_source_rgba(0.1, 0.08, 0.06, 0.6 * quake); ctx.set_line_width(8)
        for k in range(4):
            x0 = 150 + k * 260
            ctx.move_to(x0, 1260); ctx.line_to(x0 + 30, 1320); ctx.line_to(x0 - 10, 1380); ctx.line_to(x0 + 40, 1460); ctx.stroke()
    lines = [("The cords of death", T_CORDS, T_CRIED - 0.3, "Psalm 18:4-6"), ("He cried out. God heard.", T_CRIED, T_EARTH - 0.3, "Psalm 18:6"),
             ("The earth shook.", T_EARTH, T_BOWED - 0.3, "Psalm 18:7"), ("He bowed the heavens|and came down.", T_BOWED, T_REACHED - 0.3, "Psalm 18:9"),
             ("He reached from on high|and drew me out of deep waters.", T_REACHED, B5 + 0.2, "Psalm 18:16")]
    for txt, a, b, ref in lines:
        al = ease(seg(t, a - 0.3, a)) * (1 - ease(seg(t, b - 0.1, b + 0.2)))
        if al > 0.01:
            P.tag(ctx, ref, 540, 200, 1.0, al, 280)
            l1, _, l2 = txt.partition("|")
            fit_text(ctx, l1, F_SERIF, 76, "#FBF6EC", 540, 360, al, stroke=3, stroke_color="#1E2228")
            if l2:
                fit_text(ctx, l2, F_SERIF_I, 68, "#F2D58A", 540, 465, al, stroke=3, stroke_color="#1E2228")
    draw_text(ctx, "he tells the story", F_SERIF_I, 66, "#E8DCC8", 540, 360, ease(seg(t, T_THEN - 0.1, T_THEN + 0.3)) * (1 - ease(seg(t, T_CORDS - 0.4, T_CORDS - 0.2))))
    grade(ctx, cool=0.1 * (1 - bow), warm=0.05 * bow)


def scene5(ctx, lt):
    """And why? He rescued me, because he delighted in me. Lifted into a broad, bright place."""
    t = lt + B5
    R.bg(ctx, hexc("#F3DFB0"))
    rays(ctx, 540, 900, 0, 2 * math.pi, 22, 1400, 0.6, t * 0.25)
    dust(ctx, t, 0.5, "gold2", 6, -14)
    ctx.set_source_rgba(*hexc("#C9A878")); ctx.move_to(0, 1450); ctx.curve_to(300, 1380, 780, 1380, W, 1450); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    joy = ease(seg(t, T_DELIGHTED1 - 0.3, T_DELIGHTED1 + 0.3))
    Q.person(ctx, 540, 1440 - 30 * joy * abs(math.sin(t * 4)), 1.9, hexc("#2A1C14"), 0, 0, 0, 0.2 + 0.7 * joy)
    draw_text(ctx, "And why?", F_SERIF_I, 90, "#3B2A1E", 540, 380, ease(seg(t, T_WHY - 0.3, T_WHY)) * (1 - ease(seg(t, T_RESCUED2 - 0.3, T_RESCUED2))))
    P.tag(ctx, "Psalm 18:19", 540, 200, seg(t, T_RESCUED2 - 0.3, T_RESCUED2 + 0.1), 1.0, 260)
    fit_text(ctx, "He rescued me,", F_SERIF_I, 76, "#3B2A1E", 540, 360, ease(seg(t, T_RESCUED2 - 0.3, T_RESCUED2)))
    fit_text(ctx, "because he delighted in me.", F_SERIF, 80, "#A8741A", 540, 480, ease(seg(t, T_DELIGHTED1 - 0.4, T_DELIGHTED1)),
             0.94 + 0.06 * back_out(seg(t, T_DELIGHTED1 - 0.3, T_DELIGHTED1 + 0.2)))


def scene6(ctx, lt):
    """Close: tell God plainly what you need rescuing from. End card; loop."""
    t = lt + B6
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_NOT - 0.4, T_NOT))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    P.verse_card(ctx, 540, 900, 760, 360, ca, 0.95 + 0.05 * back_out(seg(lt, 0.0, 0.4)))
    draw_text(ctx, "tell God plainly", F_SERIF_I, 70, "#3B2A1E", 540, 850, ca * ease(seg(t, T_PLAINLY - 0.4, T_PLAINLY)))
    draw_text(ctx, "what you need rescuing from", F_SERIF, 54, "#8A6A44", 540, 950, ca * ease(seg(t, T_RESCUING - 0.4, T_RESCUING)))
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    end_card(ctx, t, "PSALM 18", ICON, "Not just rescued.", "Delighted in.", T_NOT, T_DELIGHTED2, sub="Part 1 · in a minute")
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    c.save()
    c.rectangle(x - 260, y - 260, 520, 430); c.clip()
    g = cairo.LinearGradient(0, y + 60, 0, y + 170)
    g.add_color_stop_rgba(0, *hexc("#5A9AA6")); g.add_color_stop_rgba(1, *hexc("#2D6470"))
    c.set_source(g)
    c.move_to(x - 260, y + 80)
    for i in range(27):
        c.line_to(x - 260 + i * 20, y + 80 + 8 * math.sin(i * 0.9))
    c.line_to(x + 260, y + 170); c.line_to(x - 260, y + 170); c.close_path(); c.fill()
    Q.person(c, x, y + 60, 0.75, hexc("#2A1C14"), 0, 0, 0, 0.9, 0)
    hand(c, x, y - 60, 0.42, 1.0, hexc("#C9962E"))
    c.restore()

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, B6, scene5), (B6, DUR + 1, scene6)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 18", ICON, "Not just rescued.", "Delighted in.", f"{E.dir}/psalm18a_thumbnail.png", sub="Part 1 · in a minute")
    else:
        E.main(sys.argv)
