"""Psalm 25 Short. Soft teal-grey and parchment: lifted hands; branching paths with one lit; a ledger of youthful sins wiped clean
while one name stays; a figure watching a door with expectation (qavah). Central image: the wiped slate with a gold heart."""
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

E = Episode(25)
wt, DUR = E.wt, E.dur
T_PAST = wt("past"); T_FORGET1 = wt("forget", 1); T_PSALM = wt("psalm"); T_LIFTS = wt("lifts"); T_SOUL = wt("soul")
T_TAUGHT = wt("taught"); T_WAYS = wt("ways"); T_PATHS = wt("paths"); T_THEN = wt("then"); T_BOLD = wt("bold")
T_REM1 = wt("remember", 1); T_YOUTH = wt("youth"); T_LOVE = wt("love"); T_REM2 = wt("remember", 2); T_WHY = wt("why")
T_GOOD = wt("good"); T_UPRIGHT = wt("upright"); T_SINNERS = wt("sinners"); T_WAY = wt("way"); T_THREE = wt("three")
T_WAITS = wt("waits"); T_HEBREW = wt("hebrew"); T_QAVAH = wt("kahvah"); T_EXPECT = wt("expectation"); T_DOOR = wt("door")
T_COMING = wt("coming"); T_TODAY = wt("today"); T_REGRET = wt("regret"); T_REM3 = wt("remember", 3); T_FORGET2 = wt("forget", 2)
T_REM4 = wt("remember", 4)

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_THEN - 0.35
B4 = T_WHY - 0.4
B5 = T_THREE - 0.35
B6 = T_TODAY - 0.35

E.zooms = [(0.1, 0.12), (T_FORGET1, 0.08), (T_SOUL, 0.07), (T_PATHS, 0.07), (T_YOUTH, 0.06), (T_REM2, 0.1),
           (T_UPRIGHT, 0.07), (T_QAVAH, 0.12), (T_COMING, 0.08), (T_FORGET2, 0.07), (T_REM4, 0.1)]
E.shakes = [(0.1, 10, 0.5)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_REM2, (1, 0.93, 0.75), 0.4, 0.55), (T_QAVAH, (1, 0.88, 0.55), 0.3, 0.4),
             (T_REM4, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5, B6)]

TEAL = hexc("#4E6E74")
TEAL2 = hexc("#9AB4B4")


def calm(ctx, k=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(TEAL, hexc("#F0C88A"), k)); g.add_color_stop_rgba(1, *lerpc(TEAL2, hexc("#FBEBC8"), k))
    ctx.set_source(g); ctx.paint()


def ledger(ctx, cx, cy, wipe, keep, alpha=1.0):
    """A page of scribbled lines; wipe 0..1 erases them left to right; keep shows 'remember me' in gold."""
    ctx.save(); ctx.translate(cx, cy)
    ctx.set_source_rgba(0.2, 0.12, 0.06, 0.2 * alpha); rounded(ctx, -320 + 12, -400 + 16, 640, 800, 20); ctx.fill()
    ctx.set_source_rgba(*hexc("#FBF6EC")[:3], alpha); rounded(ctx, -320, -400, 640, 800, 20); ctx.fill()
    r = random.Random(25)
    for k in range(9):
        y = -320 + k * 70
        x0 = -260
        segs = []
        x = x0
        while x < 240:
            l = r.uniform(40, 120); segs.append((x, x + l)); x += l + r.uniform(14, 30)
        for a, b in segs:
            vis = clamp((a + 260) / 520 - wipe * 1.15 + 0.15, 0, 1) if wipe > 0 else 1
            if vis <= 0:
                continue
            ctx.set_source_rgba(0.28, 0.2, 0.16, alpha * min(1, vis * 3)); ctx.set_line_width(10); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
            ctx.move_to(a, y + 6 * math.sin(a)); ctx.line_to(b, y + 6 * math.sin(b)); ctx.stroke()
    if wipe > 0 and wipe < 1:
        ex = -260 + 560 * wipe
        ctx.set_source_rgba(*hexc("#E9A4A0")[:3], alpha); rounded(ctx, ex - 40, -360, 80, 140, 14); ctx.fill()
    if keep > 0:
        draw_text(ctx, "remember me", F_SERIF_I, 80, "#A8741A", 0, 300, alpha * keep)
    ctx.restore()


def heart(ctx, cx, cy, s, c, alpha=1.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.set_source_rgba(*c[:3], alpha)
    ctx.move_to(0, 40); ctx.curve_to(-90, -20, -60, -100, 0, -50); ctx.curve_to(60, -100, 90, -20, 0, 40); ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: memory snapshots drift by; one is dark."""
    t = lt
    calm(ctx, 0.0)
    for k, (x, y, rot, dark) in enumerate(((260, 820, -0.12, False), (760, 760, 0.1, True), (420, 1220, 0.06, False), (820, 1260, -0.08, False))):
        a = ease(seg(t, 0.1 + k * 0.2, 0.4 + k * 0.2))
        ctx.save(); ctx.translate(x, y + 10 * math.sin(t * 1.5 + k)); ctx.rotate(rot)
        ctx.set_source_rgba(0.98, 0.96, 0.92, a); ctx.rectangle(-150, -170, 300, 340); ctx.fill()
        ctx.set_source_rgba(*(hexc("#2A2028") if dark else hexc("#B8C8C4"))[:3], a); ctx.rectangle(-125, -145, 250, 240); ctx.fill()
        Q.person(ctx, 0, 90, 0.5, hexc("#3A3A40") if not dark else hexc("#120E14"), 0.4 if dark else 0, 0, 0, 0.1, 0, a)
        ctx.restore()
    kword(ctx, "FORGET IT?", t, T_FORGET1 - 0.1, 540, 380, 120, "#FBF6EC", B2 - T_FORGET1 + 0.2)
    grade(ctx, desat=0.2)


def scene2(ctx, lt):
    """Title; he lifts his soul and asks to be taught: make me know your ways; teach me your paths."""
    t = lt + B2
    k = ease(seg(t, T_LIFTS - 0.3, T_SOUL + 0.3))
    calm(ctx, 0.5 * k)
    rays(ctx, 540, 600, 0, 2 * math.pi, 16, 1200, 0.35 * k, t * 0.2)
    pa = ease(seg(t, T_WAYS - 0.4, T_PATHS + 0.3))
    ctx.set_source_rgba(*hexc("#7A9A6A")); ctx.rectangle(0, 1300, W, H); ctx.fill()
    for i, (x1, lit) in enumerate(((140, False), (540, True), (940, False))):
        ctx.set_source_rgba(*lerpc(hexc("#C8BC9A"), hexc("#FFE6A0"), pa if lit else 0)[:3], 1)
        ctx.move_to(540 - 40, H); ctx.line_to(540 + 40, H); ctx.line_to(x1 + 18, 1300); ctx.line_to(x1 - 18, 1300); ctx.close_path(); ctx.fill()
    Q.person(ctx, 540, 1700, 1.5, hexc("#2A1C14"), 0, 0, 0, 0.1 + 0.8 * k)
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_WAYS - 0.4, T_WAYS - 0.1)))
    draw_text(ctx, "PSALM 25", F_SERIF, 150, "#FBF6EC", 540, 400, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#3A5458")
    P.tag(ctx, "Psalm 25:1", 540, 200, seg(t, T_LIFTS - 0.3, T_LIFTS + 0.1) if t < T_WAYS - 0.3 else 0, 1.0, 250)
    draw_text(ctx, "he lifts his soul to God", F_SERIF_I, 66, "#FFF9EE", 540, 525, ti * ease(seg(t, T_LIFTS - 0.3, T_SOUL)), stroke=2, stroke_color="#3A5458")
    a = ease(seg(t, T_WAYS - 0.4, T_WAYS))
    P.tag(ctx, "Psalm 25:4", 540, 200, seg(t, T_WAYS - 0.3, T_WAYS + 0.1), 1.0, 250)
    fit_text(ctx, "Make me know your ways, Lord.", F_SERIF, 78, "#FBF6EC", 540, 360, a, stroke=3, stroke_color="#3A5458")
    fit_text(ctx, "Teach me your paths.", F_SERIF_I, 80, "#F2D58A", 540, 470, ease(seg(t, T_PATHS - 0.4, T_PATHS)), stroke=3, stroke_color="#3A5458")


def scene3(ctx, lt):
    """'Remember not the sins of my youth; according to your steadfast love, remember me.' The ledger wipes clean; one line stays."""
    t = lt + B3
    calm(ctx, 0.6)
    rays(ctx, 540, 1000, 0, 2 * math.pi, 18, 1200, 0.3 + 0.3 * ease(seg(t, T_REM2 - 0.3, T_REM2)), t * 0.2)
    ledger(ctx, 540, 1080, ease(seg(t, T_REM1, T_LOVE + 0.3)), ease(seg(t, T_REM2 - 0.3, T_REM2 + 0.1)))
    draw_text(ctx, "he prays something bold", F_SERIF_I, 64, "#3B2A1E", 540, 360, ease(seg(t, T_THEN - 0.1, T_BOLD)) * (1 - ease(seg(t, T_REM1 - 0.4, T_REM1 - 0.1))))
    P.tag(ctx, "Psalm 25:7", 540, 200, seg(t, T_REM1 - 0.3, T_REM1 + 0.1), 1.0, 250)
    fit_text(ctx, "Remember not the sins of my youth.", F_SERIF, 70, "#3B2A1E", 540, 340, ease(seg(t, T_REM1 - 0.3, T_YOUTH)))
    fit_text(ctx, "According to your steadfast love,", F_SERIF_I, 64, "#5A4A3A", 540, 450, ease(seg(t, T_LOVE - 0.6, T_LOVE)))
    fit_text(ctx, "remember me.", F_SERIF, 96, "#A8741A", 540, 560, ease(seg(t, T_REM2 - 0.3, T_REM2)), 0.92 + 0.08 * back_out(seg(t, T_REM2 - 0.3, T_REM2 + 0.3)))


def scene4(ctx, lt):
    """Why he dares: the Lord is good and upright, so he instructs sinners in the way. A guiding light on a path."""
    t = lt + B4
    calm(ctx, 0.8)
    rays(ctx, 540, 700, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    ctx.set_source_rgba(*hexc("#9AB07A")); ctx.rectangle(0, 1350, W, H); ctx.fill()
    ctx.set_source_rgba(*hexc("#F2E0B0")); ctx.move_to(480, H); ctx.line_to(600, H); ctx.line_to(560, 1350); ctx.line_to(520, 1350); ctx.close_path(); ctx.fill()
    walk = ease(seg(t, T_SINNERS - 0.4, B5 + 0.3))
    Q.person(ctx, 540, lerp(1760, 1560, walk), lerp(1.4, 1.0, walk), hexc("#2A1C14"), 0, 0, 0, 0.1)
    g = cairo.RadialGradient(540, lerp(1350, 1200, walk), 10, 540, lerp(1350, 1200, walk), 260)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.9 * ease(seg(t, T_GOOD - 0.3, T_GOOD))); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.arc(540, lerp(1350, 1200, walk), 260, 0, 2 * math.pi); ctx.fill()
    draw_text(ctx, "why he dares to ask:", F_SERIF_I, 64, "#3B2A1E", 540, 340, ease(seg(t, T_WHY - 0.2, T_WHY + 0.3)))
    P.tag(ctx, "Psalm 25:8", 540, 200, seg(t, T_GOOD - 0.3, T_GOOD + 0.1), 1.0, 250)
    fit_text(ctx, "The Lord is good and upright,", F_SERIF, 76, "#3B2A1E", 540, 450, ease(seg(t, T_GOOD - 0.3, T_UPRIGHT)))
    fit_text(ctx, "so he instructs sinners in the way.", F_SERIF_I, 62, "#7A4E14", 540, 560, ease(seg(t, T_SINNERS - 0.4, T_WAY)))


HEB = "קָוָה"


def scene5(ctx, lt):
    """Nugget: qavah, to wait with expectation, like watching the door for someone you know is coming."""
    t = lt + B5
    R.bg(ctx, hexc("#24202A"))
    dust(ctx, t, 0.4, "gold2", 6, -12)
    hb = ease(seg(t, T_QAVAH - 0.45, T_QAVAH - 0.1))
    reveal = ease(seg(t, T_QAVAH - 0.4, T_QAVAH + 0.3))
    rays(ctx, 540, 480, 0, 2 * math.pi, 18, 900, hb * 0.45, t * 0.4)
    draw_text(ctx, "“wait,” three times", F_SERIF_I, 62, "#E8DCC8", 540, 300, ease(seg(t, T_THREE - 0.2, T_WAITS)) * (1 - ease(seg(t, T_QAVAH - 0.5, T_QAVAH - 0.2))))
    P.tag(ctx, "Psalm 25:3, 5, 21", 540, 200, seg(t, T_WAITS - 0.3, T_WAITS + 0.1), 1.0, 400)
    P.burn_word(ctx, HEB, F_HEB, 220, 540, 470, reveal, hb, rtl=True)
    draw_text(ctx, "kah-VAH", F_SERIF_I, 80, "#FBF6EC", 540, 660, ease(seg(t, T_QAVAH, T_QAVAH + 0.3)))
    fit_text(ctx, "to wait with expectation", F_SERIF, 66, "#E3B04B", 540, 780, ease(seg(t, T_EXPECT - 0.5, T_EXPECT)))
    dg = ease(seg(t, T_DOOR - 0.3, T_COMING + 0.3))
    ctx.set_source_rgba(*hexc("#3A3040")); rounded(ctx, 640, 1000, 260, 480, 10); ctx.fill()
    g = cairo.LinearGradient(640, 1000, 900, 1480)
    g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.9 * dg); g.add_color_stop_rgba(1, 1, 0.8, 0.45, 0.6 * dg)
    ctx.set_source(g); rounded(ctx, 650, 1010, 240, 460, 8); ctx.fill()
    ctx.set_source_rgba(*hexc("#6E5039")); ctx.set_line_width(12); rounded(ctx, 640, 1000, 260, 480, 10); ctx.stroke()
    if dg > 0:
        rays(ctx, 770, 1240, 0, 2 * math.pi, 12, 500, 0.4 * dg, t * 0.3)
    ctx.set_source_rgba(*hexc("#2E2834")); ctx.rectangle(0, 1480, W, H); ctx.fill()
    Q.person(ctx, 330, 1490, 1.5, hexc("#0E0A10"), 0, 0, 0, 0.1 + 0.4 * dg)
    fit_text(ctx, "like watching the door", F_SERIF_I, 58, "#E8DCC8", 540, 875, ease(seg(t, T_DOOR - 0.4, T_DOOR)))
    fit_text(ctx, "for someone you know is coming", F_SERIF_I, 52, "#F2D58A", 540, 945, ease(seg(t, T_COMING - 0.6, T_COMING)))


def scene6(ctx, lt):
    """Close: hand God one old regret; ask him to remember you instead. End card; loop."""
    t = lt + B6
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_FORGET2 - 0.4, T_FORGET2))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    up = ease(seg(t, T_REGRET - 0.2, T_REM3 + 0.3))
    ctx.save(); ctx.translate(540, lerp(1300, 900, up)); ctx.rotate(-0.08 + 0.08 * up)
    ctx.set_source_rgba(0.98, 0.96, 0.92, ca * (1 - 0.6 * up)); rounded(ctx, -130, -90, 260, 180, 12); ctx.fill()
    ctx.set_source_rgba(0.4, 0.3, 0.25, ca * (1 - up)); ctx.set_line_width(7)
    for k in range(3):
        ctx.move_to(-90, -40 + k * 40); ctx.line_to(90 - k * 30, -40 + k * 40); ctx.stroke()
    ctx.restore()
    if up > 0:
        heart(ctx, 540, 900, 1.2, hexc("#E3B04B"), ca * up)
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "hand God one old regret", F_SERIF_I, 66, "#3B2A1E", 540, 460, ca * ease(seg(t, T_REGRET - 0.4, T_REGRET)))
    draw_text(ctx, "ask him to remember you", F_SERIF, 66, "#A8741A", 540, 570, ca * ease(seg(t, T_REM3 - 0.4, T_REM3)))
    end_card(ctx, t, "PSALM 25", ICON, "Forget my sins.", "Remember me.", T_FORGET2, T_REM4)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    c.save(); c.translate(x, y + 20)
    c.set_source_rgba(*hexc("#FBF6EC")); rounded(c, -170, -150, 340, 300, 18); c.fill()
    c.set_source_rgba(*hexc("#C9962E")); c.set_line_width(6); rounded(c, -170, -150, 340, 300, 18); c.stroke()
    c.set_source_rgba(0.4, 0.3, 0.25, 0.35); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in range(4):
        c.move_to(-130, -100 + k * 50); c.line_to(-60 + 20 * (k % 2), -100 + k * 50); c.stroke()
    c.restore()
    heart(c, x + 40, y + 30, 1.1, hexc("#E3B04B"))

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, B6, scene5), (B6, DUR + 1, scene6)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 25", ICON, "Forget my sins.", "Remember me.", f"{E.dir}/psalm25_thumbnail.png")
    else:
        E.main(sys.argv)
