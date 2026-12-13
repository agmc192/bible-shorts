"""Psalm 23 Short. Spring green pastures and still water -> a deep blue-violet valley -> golden light running after a walker.
Central image: the shepherd's crook. Nugget radaph: goodness and mercy chase you down."""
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

E = Episode(23)
wt, DUR = E.wt, E.dur
T_SHEP1 = wt("shepherd", 1); T_PICTURE = wt("picture"); T_PSALM = wt("psalm"); T_TRUST = wt("trust"); T_SHEP2 = wt("shepherd", 2)
T_WANT = wt("want"); T_GREEN = wt("green"); T_STILL = wt("still"); T_RESTORES = wt("restores"); T_VALLEY = wt("valley")
T_SHADOW = wt("shadow"); T_FEAR = wt("fear"); T_WITH = wt("with"); T_THEN = wt("then"); T_SURPRISE = wt("surprise")
T_GOOD1 = wt("goodness", 1); T_FOLLOW1 = wt("follow", 1); T_LIFE = wt("life"); T_FOLLOW2 = wt("follow", 2); T_RADAPH = wt("rahdahf")
T_TRAILING = wt("trailing"); T_PURSUE = wt("pursue"); T_CHASE = wt("chase"); T_GOOD2 = wt("goodness", 2); T_LAGGING = wt("lagging")
T_RUNNING = wt("running"); T_TODAY = wt("today"); T_WEEK = wt("week"); T_CAUGHT = wt("caught"); T_NOT = wt("not", 2); T_PURSUED = wt("pursued")

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_VALLEY - 0.4
B4 = T_THEN - 0.35
B5 = T_TODAY - 0.4

E.zooms = [(0.1, 0.12), (T_PICTURE, 0.07), (T_WANT, 0.07), (T_RESTORES, 0.07), (T_SHADOW, 0.06), (T_WITH, 0.1),
           (T_FOLLOW1, 0.07), (T_RADAPH, 0.12), (T_CHASE, 0.08), (T_RUNNING, 0.08), (T_NOT, 0.07), (T_PURSUED, 0.12)]
E.shakes = [(0.1, 10, 0.5)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_WITH, (1, 0.93, 0.75), 0.35, 0.5), (T_RADAPH, (1, 0.88, 0.55), 0.3, 0.4),
             (T_PURSUED, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5)]

MEADOW = hexc("#8FBF5A")
MEADOW2 = hexc("#5F8F3E")


def crook(ctx, x, base, h, c, alpha=1.0, lw=14):
    ctx.set_source_rgba(*c[:3], alpha); ctx.set_line_width(lw); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.move_to(x, base); ctx.line_to(x, base - h)
    ctx.arc(x + h * 0.13, base - h, h * 0.13, math.pi, 2 * math.pi); ctx.line_to(x + h * 0.26, base - h + h * 0.08)
    ctx.stroke()


def sheep(ctx, x, y, s, alpha=1.0, t=0.0, k=0):
    ctx.save(); ctx.translate(x, y + 3 * math.sin(t * 2 + k)); ctx.scale(s, s)
    ctx.set_source_rgba(0.96, 0.94, 0.88, alpha)
    for dx, dy, r in ((-30, 0, 34), (0, -14, 36), (30, 0, 34), (0, 12, 32)):
        ctx.arc(dx, dy, r, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(0.2, 0.15, 0.12, alpha)
    ctx.save(); ctx.translate(56, -10); ctx.scale(22, 16); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.set_line_width(7)
    for lx in (-25, 20):
        ctx.move_to(lx, 30); ctx.line_to(lx, 58); ctx.stroke()
    ctx.restore()


def meadow(ctx, t, k=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#7A8A9A"), hexc("#BFE0F0"), k)); g.add_color_stop_rgba(0.6, *lerpc(hexc("#9AA8A0"), hexc("#F3EBC8"), k))
    ctx.set_source(g); ctx.paint()
    V.hills(ctx, 1180, 60, lerpc(hexc("#5A6A50"), hexc("#A8CF78"), k), 0, 3)
    ctx.set_source_rgba(*lerpc(hexc("#4A5A40"), MEADOW, k)); ctx.move_to(0, 1300); ctx.curve_to(300, 1250, 760, 1260, W, 1300); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: 'The Lord is my shepherd' — what do you picture? A thought bubble with a crook."""
    t = lt
    R.bg(ctx, hexc("#DCD4C4"))
    ctx.set_source_rgba(*hexc("#A89A84")); ctx.rectangle(0, 1460, W, H); ctx.fill()
    Q.person(ctx, 360, 1470, 1.7, hexc("#2A2420"), 0, 0, 0, 0.05)
    ba = ease(seg(t, T_SHEP1 - 0.3, T_SHEP1 + 0.2))
    P4.bubble(ctx, 650, 880, 420, 300, hexc("#FFF9EE"), ba, -1)
    crook(ctx, 600, 1000, 230, hexc("#7A5230"), ba, 12)
    sheep(ctx, 720, 960, 0.8, ba, t)
    kword(ctx, "WHAT DO YOU PICTURE?", t, T_PICTURE - 0.15, 540, 380, 56, "#3B2A1E", B2 - T_PICTURE + 0.2)


def scene2(ctx, lt):
    """Title; the Lord is my shepherd; green pastures, still waters, he restores my soul."""
    t = lt + B2
    k = ease(seg(t, T_GREEN - 0.5, T_GREEN + 0.2))
    meadow(ctx, t, 0.5 + 0.5 * k)
    wa = ease(seg(t, T_STILL - 0.4, T_STILL))
    if wa > 0:
        g = cairo.LinearGradient(0, 1420, 0, 1560)
        g.add_color_stop_rgba(0, 0.55, 0.78, 0.85, wa); g.add_color_stop_rgba(1, 0.35, 0.6, 0.7, wa)
        ctx.set_source(g); ctx.save(); ctx.translate(560, 1490); ctx.scale(420, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        ctx.set_source_rgba(1, 1, 1, 0.5 * wa); ctx.set_line_width(4)
        for dx in (-200, -40, 140):
            ctx.move_to(560 + dx, 1480); ctx.line_to(560 + dx + 80, 1480); ctx.stroke()
    for k2, (x, y) in enumerate(((180, 1360), (300, 1400), (820, 1380), (930, 1340), (700, 1640))):
        sheep(ctx, x, y, 0.8, ease(seg(t, T_GREEN - 0.3 + k2 * 0.1, T_GREEN + k2 * 0.1)), t, k2)
    Q.person(ctx, 480, 1620, 1.6, hexc("#2A1C14"), 0, 0, 0, 0.1)
    crook(ctx, 600, 1640, 400, hexc("#2A1C14"), 1.0, 14)
    rs = ease(seg(t, T_RESTORES - 0.3, T_RESTORES + 0.4))
    if rs > 0:
        rays(ctx, 540, 600, 0, 2 * math.pi, 16, 1200, 0.45 * rs, t * 0.2)
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_SHEP2 - 0.4, T_SHEP2 - 0.1)))
    draw_text(ctx, "PSALM 23", F_SERIF, 150, "#FBF6EC", 540, 400, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#4A5A40")
    draw_text(ctx, "a song of trust", F_SERIF_I, 68, "#FFF9EE", 540, 525, ti * ease(seg(t, T_TRUST - 0.4, T_TRUST)), stroke=2, stroke_color="#4A5A40")
    a1 = ease(seg(t, T_SHEP2 - 0.3, T_SHEP2)) * (1 - ease(seg(t, T_GREEN - 0.4, T_GREEN - 0.1)))
    P.tag(ctx, "Psalm 23:1-3", 540, 200, seg(t, T_SHEP2 - 0.3, T_SHEP2 + 0.1), 1.0, 270)
    fit_text(ctx, "The Lord is my shepherd;", F_SERIF, 84, "#3B2A1E", 540, 360, a1)
    fit_text(ctx, "I shall not want.", F_SERIF_I, 76, "#5F6A2E", 540, 470, a1 * ease(seg(t, T_WANT - 0.3, T_WANT)))
    a2 = ease(seg(t, T_GREEN - 0.3, T_GREEN))
    fit_text(ctx, "green pastures, still waters", F_SERIF_I, 70, "#3B2A1E", 540, 360, a2 * (1 - ease(seg(t, T_RESTORES - 0.4, T_RESTORES - 0.1))))
    fit_text(ctx, "He restores my soul.", F_SERIF, 92, "#7A4E14", 540, 400, ease(seg(t, T_RESTORES - 0.3, T_RESTORES)), 0.94 + 0.06 * back_out(seg(t, T_RESTORES - 0.3, T_RESTORES + 0.2)))


def scene3(ctx, lt):
    """The valley of the shadow of death: steep dark walls; but the shepherd walks beside him with a lamp."""
    t = lt + B3
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#1A1830")); g.add_color_stop_rgba(1, *hexc("#3A3050"))
    ctx.set_source(g); ctx.paint()
    ctx.set_source_rgba(*hexc("#0E0C1A"))
    ctx.move_to(0, 0); ctx.line_to(380, 0); ctx.curve_to(300, 600, 470, 1100, 420, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    ctx.move_to(W, 0); ctx.line_to(700, 0); ctx.curve_to(780, 600, 610, 1100, 660, H); ctx.line_to(W, H); ctx.close_path(); ctx.fill()
    wa = ease(seg(t, T_WITH - 0.4, T_WITH + 0.2))
    g2 = cairo.RadialGradient(560, 1350, 10, 560, 1350, 520)
    g2.add_color_stop_rgba(0, 1, 0.85, 0.5, 0.15 + 0.75 * wa); g2.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
    ctx.set_source(g2); ctx.arc(560, 1350, 520, 0, 2 * math.pi); ctx.fill()
    walk = (t - B3) * 12
    Q.person(ctx, 500, 1560 - walk, 1.25, hexc("#06050C"), 0.25 * (1 - wa), 0, 0, 0.1)
    Q.person(ctx, 620, 1560 - walk, 1.4, lerpc(hexc("#06050C"), hexc("#3A2A1A"), wa), 0, 0, 0, 0.1, 0, ease(seg(t, T_WITH - 0.5, T_WITH)))
    crook(ctx, 700, 1570 - walk, 380, lerpc(hexc("#06050C"), hexc("#C9962E"), wa), ease(seg(t, T_WITH - 0.5, T_WITH)), 12)
    P.tag(ctx, "Psalm 23:4", 540, 200, seg(t, T_VALLEY - 0.3, T_VALLEY + 0.1), 1.0, 250)
    fit_text(ctx, "the valley of the shadow of death", F_SERIF_I, 64, "#E8DCC8", 540, 360, ease(seg(t, T_VALLEY - 0.3, T_SHADOW)))
    fit_text(ctx, "I will fear no evil,", F_SERIF, 80, "#FBF6EC", 540, 470, ease(seg(t, T_FEAR - 0.3, T_FEAR)))
    fit_text(ctx, "for you are with me.", F_SERIF, 92, "#F2D58A", 540, 590, ease(seg(t, T_WITH - 0.4, T_WITH)), 0.94 + 0.06 * back_out(seg(t, T_WITH - 0.3, T_WITH + 0.2)))


HEB = "רָדַף"


def scene4(ctx, lt):
    """'Surely goodness and mercy shall follow me': follow = radaph, to pursue, chase down. Two lights run after the walker."""
    t = lt + B4
    k = ease(seg(t, T_GOOD1 - 0.4, T_GOOD1))
    meadow(ctx, t, 0.6 + 0.4 * k)
    ctx.set_source_rgba(*hexc("#E8D2A0")); ctx.move_to(0, 1560); ctx.curve_to(400, 1500, 700, 1520, W, 1500); ctx.line_to(W, 1580); ctx.curve_to(700, 1600, 400, 1580, 0, 1640); ctx.close_path(); ctx.fill()
    run = ease(seg(t, T_PURSUE - 0.3, T_RUNNING + 0.3))
    wx = 760
    Q.person(ctx, wx, 1560, 1.3, hexc("#2A1C14"), 0, 0, 0, 0.1)
    for j, lbl in enumerate(("goodness", "mercy")):
        lx = lerp(-120 - j * 240, wx - 180 - j * 230, run) + 20 * math.sin(t * 9 + j) * run
        la = ease(seg(t, T_GOOD1 - 0.3 + j * 0.2, T_GOOD1 + j * 0.2))
        g = cairo.RadialGradient(lx, 1470, 5, lx, 1470, 150)
        g.add_color_stop_rgba(0, 1, 0.92, 0.6, 0.9 * la); g.add_color_stop_rgba(1, 1, 0.85, 0.45, 0)
        ctx.set_source(g); ctx.arc(lx, 1470, 150, 0, 2 * math.pi); ctx.fill()
        Q.person(ctx, lx, 1560 - 25 * abs(math.sin(t * 9 + j)) * run, 1.1, hexc("#E3B04B"), 0, 0, 0, 0.8 * run, 0, la)
        draw_text(ctx, lbl, F_SERIF_I, 40, "#7A4E14", lx, 1690, la)
    a1 = ease(seg(t, T_GOOD1 - 0.3, T_GOOD1)) * (1 - ease(seg(t, T_FOLLOW2 - 0.4, T_FOLLOW2 - 0.1)))
    P.tag(ctx, "Psalm 23:6", 540, 200, seg(t, T_GOOD1 - 0.3, T_GOOD1 + 0.1) if t < T_FOLLOW2 - 0.3 else 0, 1.0, 250)
    draw_text(ctx, "the surprise at the end", F_SERIF_I, 62, "#3B2A1E", 540, 360, ease(seg(t, T_THEN - 0.1, T_SURPRISE)) * (1 - ease(seg(t, T_GOOD1 - 0.4, T_GOOD1 - 0.1))))
    fit_text(ctx, "Surely goodness and mercy", F_SERIF, 78, "#3B2A1E", 540, 340, a1)
    fit_text(ctx, "shall follow me", F_SERIF_I, 80, "#7A4E14", 540, 450, a1 * ease(seg(t, T_FOLLOW1 - 0.3, T_FOLLOW1)))
    fit_text(ctx, "all the days of my life", F_SERIF_I, 64, "#3B2A1E", 540, 550, a1 * ease(seg(t, T_LIFE - 0.4, T_LIFE)))
    hb = ease(seg(t, T_RADAPH - 0.45, T_RADAPH - 0.1)) * (1 - ease(seg(t, T_GOOD2 - 0.4, T_GOOD2 - 0.1)))
    reveal = ease(seg(t, T_RADAPH - 0.4, T_RADAPH + 0.3))
    P.burn_word(ctx, HEB, F_HEB, 190, 540, 420, reveal, hb, rtl=True)
    draw_text(ctx, "rah-DAHF", F_SERIF_I, 76, "#3B2A1E", 540, 590, hb * ease(seg(t, T_RADAPH, T_RADAPH + 0.3)))
    fit_text(ctx, "not trailing behind…", F_SERIF_I, 60, "#5A4A3A", 540, 690, hb * ease(seg(t, T_TRAILING - 0.3, T_TRAILING)) * (1 - ease(seg(t, T_PURSUE - 0.3, T_PURSUE))))
    fit_text(ctx, "to pursue, to chase down", F_SERIF, 70, "#A8741A", 540, 690, hb * ease(seg(t, T_PURSUE - 0.3, T_CHASE)))
    a3 = ease(seg(t, T_GOOD2 - 0.3, T_GOOD2))
    fit_text(ctx, "His goodness isn’t lagging behind you.", F_SERIF_I, 60, "#3B2A1E", 540, 360, a3)
    fit_text(ctx, "It’s running after you.", F_SERIF, 86, "#A8741A", 540, 480, ease(seg(t, T_RUNNING - 0.3, T_RUNNING)), 0.94 + 0.06 * back_out(seg(t, T_RUNNING - 0.3, T_RUNNING + 0.2)))


def scene5(ctx, lt):
    """Close: look back over your week; spot where his goodness caught up. End card; loop."""
    t = lt + B5
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_NOT - 0.4, T_NOT))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    lit = ease(seg(t, T_CAUGHT - 0.3, T_CAUGHT + 0.2))
    for i, d in enumerate("SMTWTFS"):
        x = 120 + i * 140
        on = lit if i == 4 else 0
        ctx.set_source_rgba(*lerpc(hexc("#FBF6EC"), hexc("#F2D58A"), on)[:3], ca); rounded(ctx, x - 55, 900, 110, 130, 16); ctx.fill()
        ctx.set_source_rgba(*col("gold", ca)); ctx.set_line_width(4); rounded(ctx, x - 55, 900, 110, 130, 16); ctx.stroke()
        draw_text(ctx, d, F_CAP, 50, "#3B2A1E", x, 965, ca)
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "look back over your week", F_SERIF_I, 64, "#3B2A1E", 540, 460, ca * ease(seg(t, T_WEEK - 0.4, T_WEEK)))
    fit_text(ctx, "where did his goodness catch up?", F_SERIF, 58, "#A8741A", 540, 1150, ca * ease(seg(t, T_CAUGHT - 0.4, T_CAUGHT)))
    end_card(ctx, t, "PSALM 23", ICON, "Not just led.", "Pursued.", T_NOT, T_PURSUED)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    crook(c, x - 40, y + 160, 330, hexc("#7A5230"), 1.0, 16)
    sheep(c, x + 90, y + 90, 0.9, 1.0)

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, DUR + 1, scene5)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 23", ICON, "Not just led.", "Pursued.", f"{E.dir}/psalm23_thumbnail.png")
    else:
        E.main(sys.argv)
