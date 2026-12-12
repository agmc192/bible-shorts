"""Psalm 20 Short. Dusty bronze battlefield; a king among praying people; chariots and horses that collapse
while the people rise upright; walls that close in (tsarah). Central image: the chariot wheel set down (not chariots, his name)."""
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

E = Episode(20)
wt, DUR = E.wt, E.dur
T_LEANING = wt("leaning"); T_THROUGH = wt("through"); T_PSALM1 = wt("psalm", 1); T_KING = wt("king"); T_PRAY = wt("pray")
T_ANSWER = wt("answer"); T_TROUBLE1 = wt("trouble", 1); T_GRANT = wt("grant"); T_DESIRE = wt("desire"); T_THEN = wt("then")
T_CHARIOTS1 = wt("chariots", 1); T_HORSES1 = wt("horses", 1); T_TRUST2 = wt("trust", 2); T_NAME1 = wt("name", 1); T_GOD = wt("god")
T_CHARIOTS2 = wt("chariots", 2); T_MILITARY = wt("military"); T_COLLAPSE = wt("collapse"); T_FALL = wt("fall")
T_RISE = wt("rise"); T_UPRIGHT = wt("upright"); T_TROUBLE3 = wt("trouble", 3); T_HEBREW = wt("hebrew"); T_TSARAH = wt("tsahrah")
T_NARROW = wt("narrow"); T_TIGHT1 = wt("tight", 1); T_CLOSES = wt("closes"); T_TODAY = wt("today"); T_TIGHT2 = wt("tight", 2)
T_NAME2 = wt("name", 2); T_CHARIOT = wt("chariot"); T_NOT = wt("not"); T_NAME3 = wt("name", 3)

B1 = 0.0
B2 = T_PSALM1 - 0.35
B3 = T_THEN - 0.35
B4 = T_TROUBLE3 - 1.0
B5 = T_TODAY - 0.45

E.zooms = [(0.1, 0.12), (T_LEANING, 0.07), (T_KING, 0.07), (T_TROUBLE1, 0.06), (T_DESIRE, 0.06), (T_CHARIOTS1, 0.07),
           (T_NAME1, 0.1), (T_FALL, 0.08), (T_UPRIGHT, 0.08), (T_TSARAH, 0.12), (T_CLOSES, 0.06), (T_NOT, 0.07), (T_NAME3, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_COLLAPSE, 20, 1.0), (T_THROUGH, 8, 0.5)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_NAME1, (1, 0.93, 0.7), 0.4, 0.55), (T_TSARAH, (1, 0.88, 0.55), 0.3, 0.4),
             (T_NAME3, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5)]

DUST1 = hexc("#C89A62")
DUST2 = hexc("#8A5E3A")
BRONZE = hexc("#6E4A2A")


def plain(ctx, t, k=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#A8805A"), hexc("#F0B86E"), k))
    g.add_color_stop_rgba(1, *lerpc(DUST1, hexc("#FBEBC8"), k))
    ctx.set_source(g); ctx.paint()


def wheel(ctx, cx, cy, r, rot, alpha=1.0, crack=0.0, c=None):
    c = c or BRONZE
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot)
    ctx.set_source_rgba(*c[:3], alpha); ctx.set_line_width(r * 0.16); ctx.arc(0, 0, r, 0, 2 * math.pi); ctx.stroke()
    ctx.set_line_width(r * 0.08)
    for k in range(6):
        if crack > 0.5 and k == 2:
            continue
        a = k * math.pi / 3
        ctx.move_to(0, 0); ctx.line_to(r * math.cos(a), r * math.sin(a)); ctx.stroke()
    ctx.arc(0, 0, r * 0.18, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def horse(ctx, x, base, s, c, alpha=1.0, gallop=0.0, tilt=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s); ctx.rotate(tilt)
    ctx.set_source_rgba(*c[:3], alpha)
    ctx.save(); ctx.translate(0, -190); ctx.scale(150, 70); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(110, -230); ctx.line_to(170, -350); ctx.line_to(215, -345); ctx.line_to(175, -210); ctx.close_path(); ctx.fill()
    ctx.save(); ctx.translate(215, -330); ctx.rotate(0.5); ctx.scale(60, 28); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
    ctx.move_to(-140, -210); ctx.curve_to(-200, -200, -220, -140, -210, -90); ctx.line_to(-190, -100); ctx.curve_to(-190, -150, -170, -180, -130, -180); ctx.fill()
    ctx.set_line_width(24); ctx.set_line_cap(cairo.LINE_CAP_ROUND)
    ctx.set_source_rgba(*c[:3], alpha)
    for k, lx in enumerate((-100, -60, 70, 110)):
        sw = 0.35 * math.sin(gallop + k * 1.7)
        ctx.move_to(lx, -150); ctx.line_to(lx + 120 * math.sin(sw), -150 + 140 * math.cos(sw)); ctx.stroke()
    ctx.restore()


def chariot(ctx, x, base, s, c, alpha=1.0, t=0.0, fall=0.0):
    ctx.save(); ctx.translate(x, base); ctx.scale(s, s); ctx.rotate(-0.5 * fall)
    horse(ctx, 260, 0, 0.9, c, alpha, t * 8 * (1 - fall))
    ctx.set_source_rgba(*c[:3], alpha)
    ctx.move_to(-160, -230); ctx.line_to(40, -230); ctx.line_to(60, -110); ctx.line_to(-170, -110); ctx.close_path(); ctx.fill()
    ctx.set_line_width(10); ctx.move_to(40, -150); ctx.line_to(250, -190); ctx.stroke()
    wheel(ctx, -60, -90, 90, t * 4 * (1 - fall), alpha, fall, c)
    ctx.restore()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a figure leans on a column that cracks."""
    t = lt
    R.bg(ctx, hexc("#B8AC98"))
    ctx.set_source_rgba(*hexc("#7A6E5E")); ctx.rectangle(0, 1480, W, H); ctx.fill()
    cr = ease(seg(t, T_THROUGH - 0.4, T_THROUGH + 0.1))
    ctx.save(); ctx.translate(680, 1480); ctx.rotate(0.06 * cr)
    ctx.set_source_rgba(*hexc("#D8CCB4")); ctx.rectangle(-70, -700, 140, 700); ctx.fill()
    ctx.set_source_rgba(*hexc("#C8BCA4")); ctx.rectangle(-95, -740, 190, 50); ctx.fill(); ctx.rectangle(-95, -40, 190, 40); ctx.fill()
    if cr > 0:
        ctx.set_source_rgba(0.25, 0.2, 0.15, cr); ctx.set_line_width(6)
        ctx.move_to(-70, -420); ctx.line_to(-10, -380); ctx.line_to(-40, -320); ctx.line_to(30, -270); ctx.line_to(70, -280); ctx.stroke()
    ctx.restore()
    ctx.save(); ctx.translate(520, 1480); ctx.rotate(0.22 + 0.08 * cr)
    Q.person(ctx, 0, 0, 1.7, hexc("#2A2420"), 0, 0, 0, 0.05)
    ctx.restore()
    kword(ctx, "LEANING ON…?", t, T_LEANING - 0.05, 540, 380, 84, "#3B2A1E", B2 - T_LEANING + 0.2)
    grade(ctx, desat=0.25)


def scene2(ctx, lt):
    """Title; a prayer for the king: may the Lord answer you in the day of trouble; grant your heart's desire."""
    t = lt + B2
    k = ease(seg(t, T_GRANT - 0.3, T_DESIRE + 0.3))
    plain(ctx, t, 0.5 * k)
    rays(ctx, 540, 1100, -math.pi, 0, 16, 1300, 0.3 + 0.3 * k, t * 0.15)
    ctx.set_source_rgba(*DUST2); ctx.move_to(0, 1480); ctx.curve_to(300, 1420, 760, 1420, W, 1480); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    Q.person(ctx, 540, 1430, 1.9, hexc("#2A1C14"), 0.1, 0, ease(seg(t, T_KING - 0.3, T_KING + 0.2)), 0.1)
    pr = ease(seg(t, T_PRAY - 0.3, T_PRAY + 0.3))
    for k2, (x, s) in enumerate(((140, 1.0), (260, 1.15), (820, 1.15), (940, 1.0), (60, 0.85), (1020, 0.85))):
        Q.person(ctx, x, 1560, s, hexc("#3A2A1E"), 0, 0, 0, 0.1 + 0.8 * pr * (0.8 + 0.2 * math.sin(t * 2 + k2)), 0, pr)
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_ANSWER - 0.4, T_ANSWER - 0.1)))
    draw_text(ctx, "PSALM 20", F_SERIF, 150, "#FBF6EC", 540, 400, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#5A3E28")
    draw_text(ctx, "a prayer for the king", F_SERIF_I, 70, "#FFF4DE", 540, 530, ti * ease(seg(t, T_KING - 0.6, T_KING)), stroke=2, stroke_color="#5A3E28")
    a1 = ease(seg(t, T_ANSWER - 0.3, T_ANSWER)) * (1 - ease(seg(t, T_GRANT - 0.4, T_GRANT - 0.1)))
    P.tag(ctx, "Psalm 20:1", 540, 200, seg(t, T_ANSWER - 0.3, T_ANSWER + 0.1) if t < T_GRANT - 0.3 else 0, 1.0, 250)
    fit_text(ctx, "May the Lord answer you", F_SERIF, 80, "#FBF6EC", 540, 360, a1, stroke=3, stroke_color="#5A3E28")
    fit_text(ctx, "in the day of trouble", F_SERIF_I, 72, "#FFE3A3", 540, 470, a1 * ease(seg(t, T_TROUBLE1 - 0.3, T_TROUBLE1)), stroke=3, stroke_color="#5A3E28")
    a2 = ease(seg(t, T_GRANT - 0.3, T_GRANT))
    P.tag(ctx, "Psalm 20:4", 540, 200, seg(t, T_GRANT - 0.3, T_GRANT + 0.1), 1.0, 250)
    fit_text(ctx, "May he grant you", F_SERIF_I, 76, "#3B2A1E", 540, 360, a2)
    fit_text(ctx, "your heart’s desire", F_SERIF, 92, "#A8741A", 540, 470, ease(seg(t, T_DESIRE - 0.4, T_DESIRE)))


def scene3(ctx, lt):
    """Some trust in chariots and horses, we trust in the name; chariots collapse and fall, we rise and stand upright."""
    t = lt + B3
    nm = ease(seg(t, T_NAME1 - 0.3, T_GOD + 0.3))
    plain(ctx, t, 0.6 * nm)
    ctx.set_source_rgba(*DUST2); ctx.rectangle(0, 1460, W, H); ctx.fill()
    fall = ease(seg(t, T_COLLAPSE - 0.2, T_FALL + 0.3))
    ch = ease(seg(t, T_CHARIOTS1 - 0.4, T_CHARIOTS1))
    run = min(160, (t - B3) * 25)
    for k, (x0, s) in enumerate(((-120, 0.7), (180, 0.8))):
        chariot(ctx, x0 + run * (1 - fall) - 80 * (1 - ch), 1460 + 60 * fall * k, s, lerpc(BRONZE, hexc("#5A4A3A"), fall), ch * (1 - 0.6 * fall), t, fall)
    up = ease(seg(t, T_RISE - 0.3, T_UPRIGHT + 0.2))
    if nm > 0:
        rays(ctx, 540, 700, 0, 2 * math.pi, 20, 1300, 0.55 * nm, t * 0.2)
    for k, x in enumerate((640, 780, 920)):
        Q.person(ctx, x, 1470, 1.15, hexc("#2A1C14"), 0.6 * (1 - up), 0, 0, 0.1 + 0.8 * up, 0.8 * (1 - up), ease(seg(t, T_TRUST2 - 0.3, T_TRUST2)))
    a1 = ease(seg(t, T_CHARIOTS1 - 0.3, T_CHARIOTS1)) * (1 - ease(seg(t, T_CHARIOTS2 - 0.4, T_CHARIOTS2 - 0.1)))
    P.tag(ctx, "Psalm 20:7", 540, 200, seg(t, T_CHARIOTS1 - 0.3, T_CHARIOTS1 + 0.1) if t < T_CHARIOTS2 - 0.3 else 0, 1.0, 250)
    draw_text(ctx, "the line it’s known for", F_SERIF_I, 62, "#3B2A1E", 540, 340, ease(seg(t, T_THEN - 0.1, T_THEN + 0.4)) * (1 - ease(seg(t, T_CHARIOTS1 - 0.4, T_CHARIOTS1 - 0.1))))
    fit_text(ctx, "Some trust in chariots", F_SERIF_I, 70, "#3B2A1E", 540, 330, a1)
    fit_text(ctx, "and some in horses,", F_SERIF_I, 66, "#5A3E28", 540, 425, a1 * ease(seg(t, T_HORSES1 - 0.3, T_HORSES1)))
    fit_text(ctx, "but we trust in the name", F_SERIF, 76, "#3B2A1E", 540, 535, a1 * ease(seg(t, T_TRUST2 - 0.3, T_TRUST2)))
    fit_text(ctx, "of the Lord our God", F_SERIF, 92, "#A8741A", 540, 650, a1 * ease(seg(t, T_NAME1, T_GOD)), 0.94 + 0.06 * back_out(seg(t, T_GOD - 0.3, T_GOD + 0.2)))
    a2 = ease(seg(t, T_CHARIOTS2 - 0.3, T_CHARIOTS2))
    P.tag(ctx, "Psalm 20:8", 540, 200, seg(t, T_COLLAPSE - 0.3, T_COLLAPSE + 0.1), 1.0, 250)
    fit_text(ctx, "the military might of the day", F_SERIF_I, 64, "#3B2A1E", 540, 340, a2 * (1 - ease(seg(t, T_COLLAPSE - 0.4, T_COLLAPSE - 0.1))))
    fit_text(ctx, "They collapse and fall.", F_SERIF, 80, "#5A3E28", 540, 340, ease(seg(t, T_COLLAPSE - 0.3, T_COLLAPSE)))
    fit_text(ctx, "We rise and stand upright.", F_SERIF, 80, "#A8741A", 540, 460, ease(seg(t, T_RISE - 0.3, T_RISE)), 0.94 + 0.06 * back_out(seg(t, T_UPRIGHT - 0.3, T_UPRIGHT + 0.2)))


HEB = "צָרָה"


def scene4(ctx, lt):
    """Nugget: tsarah, trouble, from a root for narrow, tight: the walls close in."""
    t = lt + B4
    R.bg(ctx, hexc("#2A1E1A"))
    dust(ctx, t, 0.4, "gold2", 6, -12)
    sq = ease(seg(t, T_NARROW - 0.3, T_CLOSES + 0.3))
    gap = lerp(380, 150, sq)
    ctx.set_source_rgba(*hexc("#4A3A30")); ctx.rectangle(0, 1100, 540 - gap, 700); ctx.fill(); ctx.rectangle(540 + gap, 1100, 540 - gap + 10, 700); ctx.fill()
    Q.person(ctx, 540, 1700, 1.3, hexc("#120C0A"), 0.3 * sq, 0, 0, 0.05, 0)
    draw_text(ctx, "that day of trouble?", F_SERIF_I, 64, "#E8DCC8", 540, 330, ease(seg(t, B4 + 0.1, B4 + 0.5)) * (1 - ease(seg(t, T_HEBREW - 0.3, T_HEBREW))))
    hb = ease(seg(t, T_TSARAH - 0.45, T_TSARAH - 0.1))
    reveal = ease(seg(t, T_TSARAH - 0.4, T_TSARAH + 0.3))
    rays(ctx, 540, 540, 0, 2 * math.pi, 18, 1000, hb * 0.5, t * 0.4)
    draw_text(ctx, "trouble, in Hebrew", F_SERIF_I, 60, "#E8DCC8", 540, 330, ease(seg(t, T_HEBREW - 0.2, T_HEBREW + 0.2)))
    P.burn_word(ctx, HEB, F_HEB, 240, 540, 560, reveal, hb, rtl=True)
    draw_text(ctx, "tsah-RAH", F_SERIF_I, 84, "#FBF6EC", 540, 760, ease(seg(t, T_TSARAH, T_TSARAH + 0.3)))
    fit_text(ctx, "from a root for narrow, tight", F_SERIF, 64, "#E3B04B", 540, 890, ease(seg(t, T_NARROW - 0.3, T_TIGHT1)))
    fit_text(ctx, "the day when life closes in", F_SERIF_I, 58, "#E8DCC8", 540, 990, ease(seg(t, T_CLOSES - 0.4, T_CLOSES)))


def scene5(ctx, lt):
    """Close: when things feel tight, say his name before you reach for your chariot. End card; loop."""
    t = lt + B5
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_NOT - 0.4, T_NOT))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    P.verse_card(ctx, 540, 900, 780, 380, ca, 0.95 + 0.05 * back_out(seg(lt, 0.0, 0.4)))
    draw_text(ctx, "when things feel tight,", F_SERIF_I, 62, "#3B2A1E", 540, 820, ca * ease(seg(t, T_TIGHT2 - 0.4, T_TIGHT2)))
    draw_text(ctx, "say his name", F_SERIF, 86, "#A8741A", 540, 920, ca * ease(seg(t, T_NAME2 - 0.3, T_NAME2)))
    draw_text(ctx, "before you reach for your chariot", F_SERIF_I, 46, "#8A6A44", 540, 1010, ca * ease(seg(t, T_CHARIOT - 0.5, T_CHARIOT)))
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    end_card(ctx, t, "PSALM 20", ICON, "Not chariots.", "His name.", T_NOT, T_NAME3)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    c.set_source_rgba(*hexc("#8A6A44")); c.rectangle(x - 220, y + 120, 440, 14); c.fill()
    wheel(c, x - 30, y + 40, 90, 0.3, 1.0, 1.0, hexc("#6E4A2A"))
    rays(c, x + 40, y - 120, 0, 2 * math.pi, 12, 200, 0.7, 0)
    g = cairo.RadialGradient(x + 40, y - 120, 5, x + 40, y - 120, 90)
    g.add_color_stop_rgba(0, 1, 0.95, 0.75, 1); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.set_source(g); c.arc(x + 40, y - 120, 90, 0, 2 * math.pi); c.fill()

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, DUR + 1, scene5)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 20", ICON, "Not chariots.", "His name.", f"{E.dir}/psalm20_thumbnail.png")
    else:
        E.main(sys.argv)
