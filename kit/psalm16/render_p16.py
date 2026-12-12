"""Psalm 16 Short. Cool grey 'never enough' room -> warm gold; a cup that fills; surveyor's lines falling on a green field;
a dark tomb that light floods; Peter at Pentecost; an empty tomb. Central image: the overflowing cup (the Lord is my portion and my cup)."""
import sys, math, random
sys.path.insert(0, "/home/claude")
sys.path.insert(0, "/home/claude/psalm4")
import cairo
from engine import Episode, end_card, end_thumbnail, fit_text
import render as R
import render_v2 as V
import render_p2 as P
import render_p3 as Q
import render_p4 as P4
from render import (W, H, col, hexc, lerp, lerpc, clamp, seg, ease, eout, ein, draw_text, rounded,
                    F_SERIF, F_SERIF_I, F_SERIF_R, F_HEB, F_CAP)
back_out, rays, dust, grade, kword = V.back_out, V.rays, V.dust, V.grade, V.kword

E = Episode(16)
wt, DUR = E.wt, E.dur
T_TAKE = wt("take"); T_FINALLY = wt("finally"); T_ENOUGH1 = wt("enough", 1); T_PSALM = wt("psalm"); T_DAVID1 = wt("david", 1)
T_LORD1 = wt("lord", 1); T_GOOD1 = wt("good", 1); T_APART = wt("apart"); T_CALLS = wt("calls"); T_PORTION = wt("portion")
T_CUP = wt("cup"); T_LINES1 = wt("lines", 1); T_FALLEN = wt("fallen"); T_PLEASANT = wt("pleasant"); T_BEAUTIFUL = wt("beautiful")
T_INHERIT = wt("inheritance"); T_THEN = wt("then"); T_FURTHER = wt("further"); T_ABANDON = wt("abandon"); T_GRAVE = wt("grave")
T_HOLY = wt("holy"); T_DECAY1 = wt("decay", 1); T_PRESENCE = wt("presence"); T_JOY = wt("joy"); T_DAY = wt("day")
T_PENTECOST = wt("pentecost"); T_PETER = wt("peter"); T_ACTS = wt("acts"); T_DAVID2 = wt("david", 2); T_AHEAD = wt("ahead")
T_JESUS = wt("jesus"); T_RAISED = wt("raised"); T_DEAD = wt("dead"); T_BODY = wt("body"); T_DECAY2 = wt("decay", 2)
T_SO = wt("so"); T_TODAY = wt("today"); T_NAME = wt("name"); T_GOOD2 = wt("good", 2); T_THANK = wt("thank"); T_SOURCE = wt("source")
T_ENOUGH2 = wt("enough", 2); T_THING2 = wt("thing", 2); T_PERSON = wt("person")

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_CALLS - 0.35
B4 = T_THEN - 0.35
B5 = T_DAY - 0.55
B6 = T_SO - 0.35

E.zooms = [(0.1, 0.12), (T_ENOUGH1, 0.1), (T_LORD1, 0.07), (T_CUP, 0.08), (T_INHERIT, 0.06), (T_GRAVE, 0.07),
           (T_JOY, 0.1), (T_PETER, 0.06), (T_JESUS, 0.12), (T_DECAY2, 0.06), (T_ENOUGH2, 0.07), (T_PERSON, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_ENOUGH1, 9, 0.5), (T_GRAVE, 8, 0.6)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_JOY, (1, 0.93, 0.7), 0.45, 0.6), (T_JESUS, (1, 0.9, 0.6), 0.35, 0.5),
             (T_PERSON, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5, B6)]

GREY1 = hexc("#4A5058")
GREY2 = hexc("#8E949A")
FIELD = hexc("#6F9A4A")
FIELD2 = hexc("#9CBE62")
STONE = hexc("#6B5A48")


def sunrise(ctx, k=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#5A4A5E"), hexc("#F0B86E"), k))
    g.add_color_stop_rgba(0.55, *lerpc(hexc("#8A7A80"), hexc("#F7DFA8"), k))
    g.add_color_stop_rgba(1, *lerpc(hexc("#A89A90"), hexc("#FBF0D6"), k))
    ctx.set_source(g)
    ctx.paint()


def cup(ctx, cx, cy, s, fill, alpha=1.0, glow=0.0, over=0.0, t=0.0):
    """A simple chalice. fill 0..1 = gold liquid level; over > 0 spills light over the rim."""
    if alpha <= 0.01:
        return
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, -60, 10, 0, -60, 320)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.6 * glow * alpha)
        g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(0, -60, 320, 0, 2 * math.pi); ctx.fill()
    gold = hexc("#C9962E"); dk = hexc("#8A5E1E")
    # bowl path
    def bowl():
        ctx.move_to(-130, -190); ctx.curve_to(-130, -40, -70, 10, 0, 10); ctx.curve_to(70, 10, 130, -40, 130, -190); ctx.close_path()
    ctx.set_source_rgba(*gold[:3], alpha); bowl(); ctx.fill()
    if fill > 0:
        ctx.save(); bowl(); ctx.clip()
        y = 10 - 200 * clamp(fill)
        ctx.set_source_rgba(1, 0.86, 0.45, alpha)
        ctx.move_to(-140, y)
        for i in range(15):
            x = -140 + i * 20
            ctx.line_to(x, y + 4 * math.sin(t * 5 + i))
        ctx.line_to(140, 20); ctx.line_to(-140, 20); ctx.close_path(); ctx.fill()
        ctx.restore()
    ctx.set_source_rgba(*dk[:3], alpha); ctx.set_line_width(8); bowl(); ctx.stroke()
    ctx.set_source_rgba(*hexc("#F2D58A")[:3], alpha * 0.8); ctx.set_line_width(10)
    ctx.move_to(-95, -150); ctx.curve_to(-95, -70, -60, -30, -30, -15); ctx.stroke()
    # stem and foot
    ctx.set_source_rgba(*gold[:3], alpha)
    ctx.rectangle(-16, 8, 32, 110); ctx.fill()
    ctx.arc(0, 60, 26, 0, 2 * math.pi); ctx.fill()
    ctx.save(); ctx.translate(0, 135); ctx.scale(1, 0.32); ctx.arc(0, 0, 105, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.set_source_rgba(*dk[:3], alpha); ctx.set_line_width(6)
    ctx.save(); ctx.translate(0, 135); ctx.scale(1, 0.32); ctx.arc(0, 0, 105, 0, 2 * math.pi); ctx.restore(); ctx.stroke()
    if over > 0:
        r = random.Random(16)
        for k in range(14):
            u = (t * 0.6 + k / 14) % 1
            side = -1 if k % 2 else 1
            x = side * (128 + 60 * u + r.uniform(0, 20))
            y = -190 + 330 * u * u
            ctx.set_source_rgba(1, 0.88, 0.5, alpha * over * (1 - u))
            ctx.arc(x, y, 10 * (1 - 0.5 * u), 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def boxes(ctx, t, n, x0, base, alpha):
    r = random.Random(7)
    y = base
    for k in range(n):
        w = r.uniform(140, 220); h = r.uniform(80, 120)
        x = x0 + r.uniform(-30, 30)
        ctx.set_source_rgba(*lerpc(hexc("#9A8468"), hexc("#B89E78"), r.random())[:3], alpha)
        ctx.rectangle(x - w / 2, y - h, w, h); ctx.fill()
        ctx.set_source_rgba(0.3, 0.24, 0.18, 0.5 * alpha)
        ctx.rectangle(x - 8, y - h, 16, h); ctx.fill()
        y -= h


def meter(ctx, cx, cy, w, v, alpha):
    ctx.set_source_rgba(0.1, 0.1, 0.12, 0.5 * alpha)
    rounded(ctx, cx - w / 2, cy - 28, w, 56, 28); ctx.fill()
    ctx.set_source_rgba(*col("gold2", alpha))
    rounded(ctx, cx - w / 2 + 8, cy - 20, max(40, (w - 16) * v), 40, 20); ctx.fill()


def field(ctx, t, top=1080, k=1.0, alpha=1.0):
    g = cairo.LinearGradient(0, top, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#8A8A70"), FIELD2, k)[:3], alpha)
    g.add_color_stop_rgba(1, *lerpc(hexc("#5A5A48"), FIELD, k)[:3], alpha)
    ctx.set_source(g)
    ctx.move_to(0, top + 40)
    ctx.curve_to(300, top - 30, 700, top + 60, W, top)
    ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()


def plot_lines(ctx, t, t0, alpha):
    """Surveyor's measuring cords fall and mark out a plot: 'the lines have fallen for me'."""
    pts = [(240, 1240), (840, 1200), (960, 1620), (140, 1660)]
    for i in range(4):
        u = ease(seg(t, t0 + i * 0.22, t0 + i * 0.22 + 0.45))
        if u <= 0:
            continue
        (x1, y1), (x2, y2) = pts[i], pts[(i + 1) % 4]
        drop = (1 - u) * 160
        ctx.set_source_rgba(*col("gold2", alpha))
        ctx.set_line_width(9); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
        ctx.move_to(x1, y1 - drop); ctx.curve_to(lerp(x1, x2, 0.33), lerp(y1, y2, 0.33) - drop + 30 * (1 - u),
                                                  lerp(x1, x2, 0.66), lerp(y1, y2, 0.66) - drop + 30 * (1 - u), x2, y2 - drop)
        ctx.stroke()
        ctx.set_source_rgba(*hexc("#6E5039")[:3], alpha * u)
        ctx.rectangle(x1 - 7, y1 - 60, 14, 60); ctx.fill()


def flowers(ctx, t, t0, alpha):
    r = random.Random(3)
    for k in range(22):
        x = r.uniform(200, 900); y = r.uniform(1260, 1600)
        u = ease(seg(t, t0 + k * 0.04, t0 + k * 0.04 + 0.4))
        if u <= 0:
            continue
        c = r.choice(["#F2D58A", "#FBF6EC", "#E9A46A"])
        ctx.set_source_rgba(*hexc(c)[:3], alpha * u)
        ctx.arc(x, y, 9 * u, 0, 2 * math.pi); ctx.fill()


def tomb(ctx, cx, base, open_, light, alpha=1.0):
    """A rock-cut tomb; open_ rolls the round stone aside; light pours from inside."""
    ctx.save()
    ctx.set_source_rgba(*STONE[:3], alpha)
    ctx.move_to(cx - 420, base); ctx.curve_to(cx - 400, base - 520, cx + 400, base - 560, cx + 440, base)
    ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*lerpc(hexc("#140E0A"), hexc("#FFE6A8"), light)[:3], alpha)
    ctx.move_to(cx - 110, base); ctx.line_to(cx - 110, base - 200); ctx.curve_to(cx - 110, base - 300, cx + 110, base - 300, cx + 110, base - 200)
    ctx.line_to(cx + 110, base); ctx.close_path(); ctx.fill()
    if light > 0:
        rays(ctx, cx, base - 150, -math.pi, 0, 14, 900, 0.7 * light * alpha, 0)
    sx = cx + 260 * open_
    ctx.set_source_rgba(*hexc("#4E4034")[:3], alpha)
    ctx.arc(sx, base - 150, 150, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#7A6A58")[:3], alpha)
    ctx.set_line_width(8); ctx.arc(sx, base - 150, 118, 0, 2 * math.pi); ctx.stroke()
    ctx.restore()


def crowd(ctx, t, alpha):
    r = random.Random(11)
    for k in range(16):
        x = 60 + k * 64 + r.uniform(-14, 14)
        y = 1700 + r.uniform(-20, 30)
        Q.person(ctx, x, y, r.uniform(0.75, 0.95), hexc("#2A1C14"), 0, 0, 0, 0.05, 0, alpha * r.uniform(0.7, 1.0))


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a figure keeps stacking boxes; the 'enough' bar nearly fills, then slips back."""
    t = lt
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *GREY1); g.add_color_stop_rgba(1, *GREY2)
    ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(*hexc("#3A3E44")); ctx.rectangle(0, 1440, W, H); ctx.fill()
    n = min(7, 2 + int(max(0, t - 0.2) / 0.45))
    boxes(ctx, t, n, 760, 1440, 1.0)
    Q.person(ctx, 380, 1450, 1.7, hexc("#22252A"), 0, 0, 0, 0.35)
    ma = ease(seg(t, 0.2, 0.5))
    v = 0.25 + 0.68 * ease(seg(t, 0.3, T_ENOUGH1 - 0.1)) - 0.45 * ease(seg(t, T_ENOUGH1 + 0.05, T_ENOUGH1 + 0.5))
    meter(ctx, 540, 640, 640, v, ma)
    draw_text(ctx, "ENOUGH", F_CAP, 48, "#F3EBDD", 540, 560, ma)
    kword(ctx, "ENOUGH?", t, T_ENOUGH1 - 0.05, 540, 360, 120, "#FBF6EC", B2 - T_ENOUGH1 + 0.2)
    grade(ctx, desat=0.25)


def scene2(ctx, lt):
    """Title; 'You are my Lord. I have no good apart from you.' A figure lifts open hands at sunrise."""
    t = lt + B2
    k = ease(seg(lt, 0.0, 1.2))
    sunrise(ctx, 0.3 + 0.7 * k)
    rays(ctx, 540, 1250, -math.pi, 0, 16, 1300, 0.45 * k, t * 0.15)
    field(ctx, t, 1380, 0.4 + 0.6 * k)
    Q.person(ctx, 540, 1430, 1.9, hexc("#2A1C14"), 0, 0, 0, 0.15 + 0.5 * ease(seg(t, T_LORD1 - 0.3, T_LORD1 + 0.3)))
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_LORD1 - 0.6, T_LORD1 - 0.25)))
    draw_text(ctx, "PSALM 16", F_SERIF, 150, "#FBF6EC", 540, 420, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#4A3A44")
    draw_text(ctx, "David says to God", F_SERIF_I, 66, "#FFF4DE", 540, 550, ti * ease(seg(t, T_DAVID1 - 0.3, T_DAVID1)), stroke=2, stroke_color="#4A3A44")
    P.tag(ctx, "Psalm 16:2", 540, 200, seg(t, T_LORD1 - 0.3, T_LORD1 + 0.1), 1.0, 250)
    draw_text(ctx, "You are my Lord.", F_SERIF, 100, "#FBF6EC", 540, 400, ease(seg(t, T_LORD1 - 0.4, T_LORD1)),
              0.94 + 0.06 * back_out(seg(t, T_LORD1 - 0.4, T_LORD1 + 0.1)), stroke=4, stroke_color="#4A3A44")
    a2 = ease(seg(t, T_GOOD1 - 0.3, T_APART))
    fit_text(ctx, "I have no good apart from you.", F_SERIF_I, 66, "#FFE3A3", 540, 530, a2, stroke=3, stroke_color="#4A3A44")
    grade(ctx, warm=0.06 * k)


def scene3(ctx, lt):
    """The Lord is my portion and my cup; the lines have fallen in pleasant places; a beautiful inheritance."""
    t = lt + B3
    sunrise(ctx, 1.0)
    shift = ease(seg(t, T_LINES1 - 0.6, T_LINES1 + 0.2))
    # part A: the cup fills
    if shift < 1:
        ctx.save(); ctx.push_group()
        R.bg(ctx, hexc("#EFDDB8"))
        rays(ctx, 540, 900, 0, 2 * math.pi, 18, 1100, 0.35, t * 0.2)
        fl = ease(seg(t, T_PORTION - 0.2, T_CUP + 0.6))
        cup(ctx, 540, 1000, 1.7, fl, 1.0, 0.4 + 0.6 * fl, 0.0, t)
        P.tag(ctx, "Psalm 16:5", 540, 200, seg(t, T_CALLS - 0.1, T_CALLS + 0.3), 1.0, 250)
        draw_text(ctx, "my portion", F_SERIF, 104, "#3B2A1E", 540, 380, ease(seg(t, T_PORTION - 0.3, T_PORTION)))
        draw_text(ctx, "and my cup", F_SERIF_I, 84, "#A8741A", 540, 500, ease(seg(t, T_CUP - 0.3, T_CUP)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - shift); ctx.restore()
    if shift > 0:
        ctx.save(); ctx.push_group()
        sunrise(ctx, 1.0)
        rays(ctx, 540, 1000, -math.pi, 0, 14, 1200, 0.4, t * 0.15)
        field(ctx, t, 1060, ease(seg(t, T_PLEASANT - 0.4, T_PLEASANT + 0.4)))
        plot_lines(ctx, t, T_FALLEN - 0.35, 1.0)
        flowers(ctx, t, T_PLEASANT - 0.2, 1.0)
        Q.person(ctx, 560, 1480, 1.3, hexc("#2A1C14"), 0, 0, 0, 0.2 + 0.4 * ease(seg(t, T_BEAUTIFUL - 0.3, T_BEAUTIFUL + 0.3)))
        P.tag(ctx, "Psalm 16:6", 540, 200, seg(t, T_LINES1 - 0.1, T_LINES1 + 0.3), 1.0, 250)
        e = ease(seg(t, T_BEAUTIFUL - 0.5, T_BEAUTIFUL - 0.2))
        fit_text(ctx, "the lines have fallen", F_SERIF, 84, "#3B2A1E", 540, 380, ease(seg(t, T_LINES1 - 0.2, T_FALLEN)) * (1 - e))
        fit_text(ctx, "in pleasant places", F_SERIF_I, 74, "#7A4E14", 540, 490, ease(seg(t, T_PLEASANT - 0.3, T_PLEASANT)) * (1 - e))
        fit_text(ctx, "a beautiful", F_SERIF_I, 80, "#3B2A1E", 540, 380, e)
        fit_text(ctx, "inheritance", F_SERIF, 120, "#A8741A", 540, 500, ease(seg(t, T_INHERIT - 0.3, T_INHERIT)),
                 0.92 + 0.08 * back_out(seg(t, T_INHERIT - 0.3, T_INHERIT + 0.2)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(shift); ctx.restore()
        grade(ctx, warm=0.05)


def scene4(ctx, lt):
    """He goes further: not abandoned to the grave, no decay; then light floods: fullness of joy."""
    t = lt + B4
    lit = ease(seg(t, T_PRESENCE - 0.4, T_JOY + 0.2))
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#1E1A22"), hexc("#F3C77A"), lit))
    g.add_color_stop_rgba(1, *lerpc(hexc("#3A3030"), hexc("#FBEBC8"), lit))
    ctx.set_source(g); ctx.paint()
    dust(ctx, t, 0.3 + 0.4 * lit, "gold2", 6, -14)
    tomb(ctx, 540, 1500, 0.0, lit, 1.0)
    ctx.set_source_rgba(*lerpc(hexc("#2A221C"), hexc("#8A7A5A"), lit)); ctx.rectangle(0, 1490, W, H); ctx.fill()
    if lit > 0:
        rays(ctx, 540, 1200, 0, 2 * math.pi, 22, 1400, 0.8 * lit, t * 0.25)
    P.tag(ctx, "Psalm 16:10-11", 540, 200, seg(t, T_ABANDON - 0.3, T_ABANDON + 0.1), 1.0, 320)
    draw_text(ctx, "he goes further", F_SERIF_I, 70, "#E8DCC8", 540, 380, ease(seg(t, T_THEN - 0.1, T_FURTHER)) * (1 - ease(seg(t, T_ABANDON - 0.4, T_ABANDON - 0.1))))
    a1 = ease(seg(t, T_ABANDON - 0.3, T_GRAVE)) * (1 - lit)
    fit_text(ctx, "You won’t abandon me", F_SERIF, 80, "#FBF6EC", 540, 360, a1)
    fit_text(ctx, "to the grave.", F_SERIF_I, 76, "#E8DCC8", 540, 460, a1 * ease(seg(t, T_GRAVE - 0.3, T_GRAVE)))
    fit_text(ctx, "Your holy one won’t see decay.", F_SERIF_I, 64, "#E3B04B", 540, 580, ease(seg(t, T_HOLY - 0.3, T_DECAY1)) * (1 - lit))
    fit_text(ctx, "In your presence", F_SERIF_I, 76, "#3B2A1E", 540, 380, ease(seg(t, T_PRESENCE - 0.4, T_PRESENCE)))
    fit_text(ctx, "fullness of joy", F_SERIF, 120, "#7A4E14", 540, 510, ease(seg(t, T_JOY - 0.4, T_JOY)),
             0.92 + 0.08 * back_out(seg(t, T_JOY - 0.3, T_JOY + 0.3)))
    grade(ctx, desat=0.2 * (1 - lit), warm=0.08 * lit)


def scene5(ctx, lt):
    """Nugget: at Pentecost Peter quotes these lines (Acts 2). The tomb stands open: Jesus, raised, no decay."""
    t = lt + B5
    op = ease(seg(t, T_JESUS - 0.5, T_RAISED + 0.3))
    # part A: Peter and the crowd
    if op < 1:
        ctx.save(); ctx.push_group()
        R.bg(ctx, hexc("#EAD2A4"))
        rays(ctx, 540, 900, -math.pi, 0, 16, 1300, 0.35, t * 0.2)
        ctx.set_source_rgba(*hexc("#C9A878")); ctx.rectangle(260, 1240, 560, 70); ctx.fill()
        ctx.rectangle(200, 1310, 680, 70); ctx.fill()
        Q.person(ctx, 540, 1245, 1.5, hexc("#2A1C14"), 0, 0, 0, 0.1 + 0.6 * ease(seg(t, T_PETER - 0.2, T_PETER + 0.3)))
        crowd(ctx, t, 1.0)
        P.tag(ctx, "Acts 2:25-31", 540, 200, seg(t, T_ACTS - 0.3, T_ACTS + 0.1), 1.0, 290)
        draw_text(ctx, "the day of Pentecost", F_SERIF_I, 70, "#3B2A1E", 540, 360, ease(seg(t, T_DAY - 0.2, T_PENTECOST)) * (1 - ease(seg(t, T_PETER - 0.3, T_PETER))))
        draw_text(ctx, "Peter quotes Psalm 16", F_SERIF, 76, "#3B2A1E", 540, 360, ease(seg(t, T_PETER - 0.3, T_PETER)) * (1 - ease(seg(t, T_DAVID2 - 0.3, T_DAVID2))))
        fit_text(ctx, "David was looking ahead…", F_SERIF_I, 70, "#7A4E14", 540, 360, ease(seg(t, T_DAVID2 - 0.3, T_AHEAD)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(1 - op); ctx.restore()
    if op > 0:
        ctx.save(); ctx.push_group()
        sunrise(ctx, 1.0)
        rays(ctx, 540, 1200, 0, 2 * math.pi, 22, 1400, 0.6, t * 0.25)
        open_ = ease(seg(t, T_RAISED - 0.4, T_DEAD + 0.2))
        tomb(ctx, 540, 1500, open_, open_, 1.0)
        ctx.set_source_rgba(*hexc("#8A7A5A")); ctx.rectangle(0, 1490, W, H); ctx.fill()
        P.tag(ctx, "Acts 2:31-32", 540, 200, seg(t, T_JESUS - 0.2, T_JESUS + 0.2), 1.0, 290)
        draw_text(ctx, "JESUS", F_SERIF, 190, "#FBF6EC", 540, 380, ease(seg(t, T_JESUS - 0.3, T_JESUS)),
                  0.9 + 0.1 * back_out(seg(t, T_JESUS - 0.3, T_JESUS + 0.3)), stroke=5, stroke_color="#7A4E14")
        fit_text(ctx, "raised from the dead", F_SERIF_I, 72, "#3B2A1E", 540, 540, ease(seg(t, T_RAISED - 0.3, T_DEAD)))
        fit_text(ctx, "his body never saw decay", F_SERIF_I, 64, "#7A4E14", 540, 650, ease(seg(t, T_BODY - 0.3, T_DECAY2)))
        ctx.pop_group_to_source(); ctx.paint_with_alpha(op); ctx.restore()


def scene6(ctx, lt):
    """Close: name one good thing, thank God as its source. End card; loop."""
    t = lt + B6
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_ENOUGH2 - 0.4, T_ENOUGH2))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    P.verse_card(ctx, 540, 900, 760, 380, ca, 0.95 + 0.05 * back_out(seg(lt, 0.0, 0.4)))
    draw_text(ctx, "one good thing", F_SERIF_I, 74, "#3B2A1E", 540, 840, ca * ease(seg(t, T_NAME - 0.2, T_GOOD2 + 0.1)))
    draw_text(ctx, "thank God, its source", F_SERIF, 58, "#8A6A44", 540, 950, ca * ease(seg(t, T_THANK - 0.3, T_SOURCE)))
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    end_card(ctx, t, "PSALM 16", ICON, "Enough isn’t a thing.", "It’s a person.", T_ENOUGH2, T_PERSON)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    cup(c, x, y + 20, 0.85, 0.85, 1.0, 0.6, 0.0, 0.0)

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, B6, scene5), (B6, DUR + 1, scene6)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 16", ICON, "Enough isn’t a thing.", "It’s a person.", f"{E.dir}/psalm16_thumbnail.png")
    else:
        E.main(sys.argv)
