"""Psalm 17 Short. Night violet and silver; a grey crowd; a lion in the dark; a great eye whose pupil holds a tiny figure;
wide wings that shelter. Central image: the apple of the eye (the little man reflected in the pupil)."""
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

E = Episode(17)
wt, DUR = E.wt, E.dur
T_FACE1 = wt("face", 1); T_CROWD1 = wt("crowd", 1); T_PSALM = wt("psalm"); T_ENEMIES = wt("enemies"); T_LION = wt("lion")
T_TEAR = wt("tear"); T_PRAYS = wt("prays"); T_HEAR = wt("hear"); T_CRY = wt("cry"); T_THEN = wt("then"); T_BEAUTIFUL = wt("beautiful")
T_KEEP = wt("keep"); T_APPLE1 = wt("apple", 1); T_HIDE = wt("hide"); T_SHADOW = wt("shadow"); T_WINGS = wt("wings")
T_HEBREW = wt("hebrew"); T_APPLE2 = wt("apple", 2); T_ISHON = wt("eeshohn"); T_PUPIL = wt("pupil"); T_LITERALLY = wt("literally")
T_LITTLE = wt("little"); T_MAN = wt("man"); T_TINY = wt("tiny"); T_REFLECT = wt("reflection"); T_CLOSE2 = wt("close", 2)
T_THATS = wt("thats"); T_KEPT = wt("kept"); T_TODAY = wt("today"); T_STRANGER = wt("stranger"); T_PRAY2 = wt("pray", 2)
T_CLOSE4 = wt("close", 4); T_NOT = wt("not"); T_APPLE3 = wt("apple", 3)

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_THEN - 0.35
B4 = T_HEBREW - 0.45
B5 = T_TODAY - 0.55

E.zooms = [(0.1, 0.12), (T_CROWD1, 0.08), (T_LION, 0.08), (T_CRY, 0.06), (T_APPLE1, 0.1), (T_WINGS, 0.08),
           (T_ISHON, 0.12), (T_MAN, 0.08), (T_KEPT, 0.06), (T_CLOSE4, 0.08), (T_APPLE3, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_TEAR, 16, 0.7)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_APPLE1, (1, 0.95, 0.85), 0.3, 0.4), (T_ISHON, (1, 0.88, 0.55), 0.3, 0.4),
             (T_APPLE3, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5)]

NIGHT1 = hexc("#1C1830")
NIGHT2 = hexc("#4A3E66")
SILVER = hexc("#C9C6D8")


def night(ctx, t, k=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(NIGHT1, hexc("#3A2E4A"), k))
    g.add_color_stop_rgba(1, *lerpc(NIGHT2, hexc("#C9A878"), k))
    ctx.set_source(g)
    ctx.paint()
    r = random.Random(17)
    for i in range(70):
        x, y = r.uniform(0, W), r.uniform(0, 1100)
        a = (0.3 + 0.5 * abs(math.sin(t * 1.5 + i))) * (1 - k)
        ctx.set_source_rgba(1, 1, 1, a * 0.7)
        ctx.arc(x, y, r.uniform(1.5, 3.5), 0, 2 * math.pi); ctx.fill()


def eye(ctx, cx, cy, s, open_, alpha=1.0, tiny=0.0, glow=0.0, look=0.0):
    """A big almond eye; the pupil can hold a tiny gold figure (the 'little man of the eye')."""
    if alpha <= 0.01 or open_ <= 0.01:
        return
    ctx.save()
    ctx.translate(cx, cy)
    ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, 0, 20, 0, 0, 420)
        g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.55 * glow * alpha)
        g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(0, 0, 420, 0, 2 * math.pi); ctx.fill()
    h = 170 * open_

    def lids():
        ctx.move_to(-300, 0); ctx.curve_to(-150, -h, 150, -h, 300, 0); ctx.curve_to(150, h, -150, h, -300, 0); ctx.close_path()
    ctx.set_source_rgba(*hexc("#FBF6EC")[:3], alpha); lids(); ctx.fill()
    ctx.save(); lids(); ctx.clip()
    ix = 40 * look
    ctx.set_source_rgba(*hexc("#7A5A2E")[:3], alpha); ctx.arc(ix, 0, 120, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#B8862E")[:3], alpha); ctx.arc(ix, 0, 96, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#1A120C")[:3], alpha); ctx.arc(ix, 0, 62, 0, 2 * math.pi); ctx.fill()
    if tiny > 0:
        Q.person(ctx, ix, 34, 0.28, hexc("#F2D58A"), 0, 0, 0, 0.3, 0, alpha * tiny)
    ctx.set_source_rgba(1, 1, 1, 0.85 * alpha); ctx.arc(ix + 34, -34, 18, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    ctx.set_source_rgba(*hexc("#2A1D14")[:3], alpha); ctx.set_line_width(12); lids(); ctx.stroke()
    ctx.restore()


def wings(ctx, cx, cy, s, spread, alpha=1.0):
    """Two great sheltering wings, feathered in layers; spread 0..1 opens them."""
    if alpha <= 0.01:
        return
    for side in (-1, 1):
        ctx.save()
        ctx.translate(cx, cy)
        ctx.scale(side * s, s)
        ctx.rotate(-0.9 * (1 - spread))
        for row, (L, c) in enumerate(((520, "#E8DCC8"), (420, "#D9C9A8"), (300, "#C9B48A"))):
            n = 9 - row * 2
            for k in range(n):
                a = -1.25 + 1.3 * k / max(1, n - 1)
                ctx.save()
                ctx.rotate(a)
                ctx.set_source_rgba(*hexc(c)[:3], alpha)
                ctx.move_to(0, 0); ctx.curve_to(L * 0.3, -40, L * 0.8, -36, L, 0); ctx.curve_to(L * 0.8, 36, L * 0.3, 40, 0, 0); ctx.fill()
                ctx.set_source_rgba(0.45, 0.35, 0.22, 0.35 * alpha); ctx.set_line_width(3)
                ctx.move_to(10, 0); ctx.line_to(L * 0.92, 0); ctx.stroke()
                ctx.restore()
        ctx.restore()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a grey crowd, rows deep; one small figure lost in it."""
    t = lt
    night(ctx, t, 0.0)
    ctx.set_source_rgba(0, 0, 0, 0.25); ctx.paint()
    r = random.Random(5)
    pull = ease(seg(t, 0.2, T_CROWD1 + 0.3))
    for row in range(5):
        y = 1150 + row * 130
        s = 0.7 + row * 0.18
        for k in range(10):
            x = -40 + k * 125 + (row % 2) * 60 + r.uniform(-15, 15)
            c = lerpc(hexc("#6A6478"), hexc("#2E2A3A"), row / 4)
            Q.person(ctx, x, y, s, c, 0, 0, 0, 0.05, 0, 1.0)
    hl = ease(seg(t, T_FACE1 - 0.2, T_FACE1 + 0.2))
    ctx.set_source_rgba(1, 0.9, 0.6, 0.35 * hl); ctx.arc(565, 1510, 120, 0, 2 * math.pi); ctx.fill()
    Q.person(ctx, 565, 1560, 1.25, lerpc(hexc("#3E3850"), hexc("#E3B04B"), hl * 0.6), 0, 0, 0, 0.05)
    kword(ctx, "JUST A FACE", t, T_FACE1 - 0.1, 540, 380, 110, "#FBF6EC", max(0.3, T_CROWD1 - T_FACE1 - 0.25))
    kword(ctx, "IN THE CROWD?", t, T_CROWD1 - 0.1, 540, 380, 80, "#E3B04B", B2 - T_CROWD1 + 0.2)
    grade(ctx, desat=0.3 * (1 - pull * 0.3))


def scene2(ctx, lt):
    """Title; enemies close in like a lion; he prays: hear a just cause, Lord. Listen to my cry."""
    t = lt + B2
    night(ctx, t, 0.0)
    ctx.set_source_rgba(*hexc("#151222")); ctx.rectangle(0, 1450, W, H); ctx.fill()
    Q.person(ctx, 360, 1460, 1.7, hexc("#0E0B16"), 0.3 * ease(seg(t, T_PRAYS - 0.3, T_PRAYS)), 0, 0,
             0.2 + 0.5 * ease(seg(t, T_PRAYS - 0.2, T_HEAR)), 0.6 * ease(seg(t, T_PRAYS - 0.3, T_PRAYS)))
    la = ease(seg(t, T_ENEMIES - 0.2, T_LION))
    lx = lerp(1250, 820, ease(seg(t, T_ENEMIES - 0.2, T_TEAR)))
    if la > 0:
        R.lion(ctx, lx, 1430, 1.0, la * (1 - 0.6 * ease(seg(t, T_HEAR - 0.3, T_HEAR + 0.4))), 0.5 * math.sin(t * 3))
        ctx.set_source_rgba(0.05, 0.03, 0.1, 0.45 * la); ctx.rectangle(0, 0, W, H); ctx.fill()
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_ENEMIES - 0.3, T_ENEMIES)))
    draw_text(ctx, "PSALM 17", F_SERIF, 150, "#FBF6EC", 540, 420, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#1C1830")
    a1 = ease(seg(t, T_LION - 0.3, T_LION)) * (1 - ease(seg(t, T_PRAYS - 0.3, T_PRAYS)))
    P.tag(ctx, "Psalm 17:12", 540, 200, seg(t, T_LION - 0.3, T_LION + 0.1) if t < T_PRAYS else 0, 1.0, 260)
    fit_text(ctx, "like a lion eager to tear", F_SERIF_I, 70, "#E8DCC8", 540, 400, a1)
    P.tag(ctx, "Psalm 17:1", 540, 200, seg(t, T_HEAR - 0.3, T_HEAR + 0.1), 1.0, 250)
    fit_text(ctx, "Hear a just cause, Lord.", F_SERIF, 84, "#FBF6EC", 540, 380, ease(seg(t, T_HEAR - 0.3, T_HEAR)), stroke=3, stroke_color="#1C1830")
    fit_text(ctx, "Listen to my cry.", F_SERIF_I, 74, "#E3B04B", 540, 500, ease(seg(t, T_CRY - 0.4, T_CRY)), stroke=3, stroke_color="#1C1830")
    grade(ctx, cool=0.08)


def scene3(ctx, lt):
    """'Keep me as the apple of your eye' (a great eye opens); 'hide me in the shadow of your wings' (wings fold round)."""
    t = lt + B3
    k = ease(seg(t, T_KEEP - 0.3, T_APPLE1 + 0.3))
    night(ctx, t, 0.6 * k)
    rays(ctx, 540, 900, 0, 2 * math.pi, 18, 1100, 0.35 * k, t * 0.2)
    sh = ease(seg(t, T_HIDE - 0.3, T_WINGS + 0.2))
    pre = 1 - k
    if pre > 0.01:
        rays(ctx, 540, 1300, -math.pi, 0, 14, 1100, 0.3 * pre, t * 0.2)
        Q.person(ctx, 540, 1450, 1.6, hexc("#0E0B16"), 0.4, 0, 0, 0.6, 0.7, pre)
    eye(ctx, 540, 880, 1.4, ease(seg(t, T_KEEP - 0.2, T_APPLE1)) , 1 - sh, ease(seg(t, T_APPLE1 - 0.1, T_APPLE1 + 0.5)), 0.6 * k)
    if sh > 0:
        ctx.save(); ctx.push_group()
        g = cairo.RadialGradient(540, 1100, 50, 540, 1100, 900)
        g.add_color_stop_rgba(0, 1, 0.88, 0.6, 0.6); g.add_color_stop_rgba(1, 0.25, 0.2, 0.32, 1)
        ctx.set_source(g); ctx.paint()
        wings(ctx, 540, 1150, 1.0, ease(seg(t, T_HIDE - 0.2, T_WINGS)), 1.0)
        Q.person(ctx, 540, 1400, 1.2, hexc("#2A1D14"), 0.4, 0, 0, 0.1, 0.6)
        ctx.pop_group_to_source(); ctx.paint_with_alpha(sh); ctx.restore()
    draw_text(ctx, "he asks for something beautiful", F_SERIF_I, 60, "#E8DCC8", 540, 380, ease(seg(t, T_THEN - 0.1, T_BEAUTIFUL)) * (1 - ease(seg(t, T_KEEP - 0.4, T_KEEP - 0.1))))
    P.tag(ctx, "Psalm 17:8", 540, 200, seg(t, T_KEEP - 0.3, T_KEEP + 0.1), 1.0, 250)
    a1 = ease(seg(t, T_KEEP - 0.3, T_APPLE1)) * (1 - sh)
    fit_text(ctx, "Keep me as", F_SERIF_I, 70, "#FBF6EC", 540, 330, a1, stroke=3, stroke_color="#1C1830")
    fit_text(ctx, "the apple of your eye", F_SERIF, 92, "#F2D58A", 540, 440, a1, 0.94 + 0.06 * back_out(seg(t, T_APPLE1 - 0.3, T_APPLE1 + 0.2)), stroke=3, stroke_color="#1C1830")
    fit_text(ctx, "Hide me in the shadow", F_SERIF_I, 72, "#FBF6EC", 540, 330, sh, stroke=3, stroke_color="#3A2E4A")
    fit_text(ctx, "of your wings", F_SERIF, 100, "#F2D58A", 540, 450, ease(seg(t, T_WINGS - 0.3, T_WINGS)), stroke=3, stroke_color="#3A2E4A")


HEB = "אִישׁוֹן בַּת־עָיִן"


def scene4(ctx, lt):
    """Nugget: ishon bat ayin, the pupil, 'the little man of the eye'. The pupil holds a tiny reflected figure."""
    t = lt + B4
    R.bg(ctx, hexc("#231C2E"))
    dust(ctx, t, 0.45, "gold2", 6, -12)
    hb = ease(seg(t, T_ISHON - 0.45, T_ISHON - 0.1))
    reveal = ease(seg(t, T_ISHON - 0.4, T_ISHON + 1.2))
    move = ease(seg(t, T_PUPIL - 0.5, T_PUPIL))
    draw_text(ctx, "the apple of the eye", F_SERIF_I, 64, "#E8DCC8", 540, 330, ease(seg(t, T_APPLE2 - 0.3, T_APPLE2)) * (1 - move))
    rays(ctx, 540, 520, 0, 2 * math.pi, 18, 1000, hb * 0.45 * (1 - move), t * 0.4)
    P.burn_word(ctx, HEB, F_HEB, 150, 540, lerp(520, 300, move), reveal, hb, rtl=True)
    draw_text(ctx, "ee-SHOHN bat AH-yin", F_SERIF_I, 70, "#FBF6EC", 540, lerp(690, 440, move), ease(seg(t, T_ISHON, T_ISHON + 0.4)))
    zoom = ease(seg(t, T_LITTLE - 0.4, T_REFLECT + 0.3))
    eye(ctx, 540, lerp(1150, 1080, zoom), lerp(1.1, 2.4, zoom), ease(seg(t, T_APPLE2 - 0.3, T_APPLE2 + 0.3)), 1.0,
        ease(seg(t, T_MAN - 0.3, T_MAN + 0.3)), 0.4 + 0.4 * zoom)
    draw_text(ctx, "the pupil", F_SERIF, 76, "#E3B04B", 540, 560, ease(seg(t, T_PUPIL - 0.3, T_PUPIL)) * (1 - ease(seg(t, T_LITTLE - 0.4, T_LITTLE - 0.1))))
    fit_text(ctx, "“the little man of the eye”", F_SERIF_I, 70, "#F2D58A", 540, 570, ease(seg(t, T_LITTLE - 0.3, T_MAN)) * (1 - ease(seg(t, T_THATS - 0.3, T_THATS))))
    fit_text(ctx, "That’s how close he asks to be kept.", F_SERIF_I, 62, "#FBF6EC", 540, 570, ease(seg(t, T_THATS - 0.3, T_KEPT)))


def scene5(ctx, lt):
    """Close: don't pray like a stranger, pray close. End card; loop."""
    t = lt + B5
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_NOT - 0.4, T_NOT))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    near = ease(seg(t, T_PRAY2 - 0.3, T_CLOSE4 + 0.3))
    Q.person(ctx, lerp(260, 470, near), 1450, 1.5, hexc("#2A1D14"), 0.3, 0, 0, 0.1, 0.7, ca)
    g = cairo.RadialGradient(720, 1150, 10, 720, 1150, 420)
    g.add_color_stop_rgba(0, 1, 0.9, 0.6, 0.8 * ca); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    ctx.set_source(g); ctx.arc(720, 1150, 420, 0, 2 * math.pi); ctx.fill()
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "not like a stranger", F_SERIF_I, 70, "#8A6A44", 540, 470, ca * ease(seg(t, T_STRANGER - 0.3, T_STRANGER)) * (1 - near))
    draw_text(ctx, "Pray close.", F_SERIF, 110, "#3B2A1E", 540, 470, ca * near, 0.92 + 0.08 * back_out(seg(t, T_PRAY2 - 0.2, T_CLOSE4 + 0.2)))
    end_card(ctx, t, "PSALM 17", ICON, "Not a face in the crowd.", "The apple of his eye.", T_NOT, T_APPLE3)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    eye(c, x, y, 0.62, 1.0, 1.0, 1.0, 0.0)

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, DUR + 1, scene5)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 17", ICON, "Not a face in the crowd.", "The apple of his eye.", f"{E.dir}/psalm17_thumbnail.png")
    else:
        E.main(sys.argv)
