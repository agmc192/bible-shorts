"""Psalm 21 Short. Warm rose-gold. Psalm 20's prayer and Psalm 21's thanks side by side; a crown of fine gold;
a face turned up into light (panim); a king who will not be moved. Central image: the answered prayer note with a gold check."""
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

E = Episode(21)
wt, DUR = E.wt, E.dur
T_ANSWERED1 = wt("answered", 1); T_THANK1 = wt("thank", 1); T_PSALM1 = wt("psalm", 1); T_KING1 = wt("king", 1)
T_DESIRE1 = wt("desire", 1); T_PSALM2 = wt("psalm", 2); T_THANKS1 = wt("thanks", 1); T_GIVEN = wt("given"); T_DESIRE2 = wt("desire", 2)
T_KING2 = wt("king", 2); T_LIFE = wt("life"); T_GAVE = wt("gave"); T_CROWN1 = wt("crown", 1); T_GOLD = wt("gold")
T_CROWN2 = wt("crown", 2); T_BEST = wt("best"); T_GLAD = wt("glad"); T_JOY1 = wt("joy", 1); T_PRESENCE1 = wt("presence", 1)
T_HEBREW = wt("hebrew"); T_PANIM = wt("pahneem"); T_FACE1 = wt("face", 1); T_JOY2 = wt("joy", 2); T_FACE2 = wt("face", 2)
T_WHY = wt("why"); T_FIRM = wt("firm"); T_TRUSTS = wt("trusts"); T_STEADFAST = wt("steadfast"); T_MOVED = wt("moved")
T_TODAY = wt("today"); T_ANSWERED2 = wt("answered", 2); T_THANK2 = wt("thank", 2); T_ANSWERED3 = wt("answered", 3); T_THANKS2 = wt("thanks", 2)

B1 = 0.0
B2 = T_PSALM1 - 0.35
B3 = T_KING2 - 0.4
B4 = T_GLAD - 0.6
B5 = T_WHY - 0.35
B6 = T_TODAY - 0.35

E.zooms = [(0.1, 0.12), (T_THANK1, 0.08), (T_DESIRE2, 0.08), (T_GOLD, 0.1), (T_JOY1, 0.08), (T_PANIM, 0.12),
           (T_FACE2, 0.08), (T_MOVED, 0.08), (T_ANSWERED3, 0.07), (T_THANKS2, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_FIRM, 10, 0.8)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_GOLD, (1, 0.93, 0.7), 0.35, 0.5), (T_PANIM, (1, 0.88, 0.55), 0.3, 0.4),
             (T_THANKS2, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5, B6)]

ROSE = hexc("#E9B8A0")
ROSE2 = hexc("#B87A6A")


def warm(ctx, k=1.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#6A5A66"), hexc("#F0B88A"), k))
    g.add_color_stop_rgba(1, *lerpc(hexc("#A89A9A"), hexc("#FBE6CC"), k))
    ctx.set_source(g); ctx.paint()


def crown(ctx, cx, cy, s, alpha=1.0, glow=0.0):
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    if glow > 0:
        g = cairo.RadialGradient(0, -40, 10, 0, -40, 300)
        g.add_color_stop_rgba(0, 1, 0.9, 0.55, 0.7 * glow * alpha); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
        ctx.set_source(g); ctx.arc(0, -40, 300, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#E3B04B")[:3], alpha)
    ctx.move_to(-150, 40); ctx.line_to(-170, -110); ctx.line_to(-85, -30); ctx.line_to(0, -150); ctx.line_to(85, -30); ctx.line_to(170, -110); ctx.line_to(150, 40); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*hexc("#B8862E")[:3], alpha); ctx.rectangle(-152, 20, 304, 40); ctx.fill()
    for x, cc in ((-90, "#B84A3A"), (0, "#3A6AB8"), (90, "#3A8A5A")):
        ctx.set_source_rgba(*hexc(cc)[:3], alpha); ctx.arc(x, 40, 13, 0, 2 * math.pi); ctx.fill()
    for x, y in ((-170, -110), (0, -150), (170, -110)):
        ctx.set_source_rgba(*hexc("#F2D58A")[:3], alpha); ctx.arc(x, y, 16, 0, 2 * math.pi); ctx.fill()
    ctx.restore()


def note(ctx, cx, cy, s, check, alpha=1.0, rot=-0.05):
    """A folded prayer note; check 0..1 draws a gold tick."""
    ctx.save(); ctx.translate(cx, cy); ctx.rotate(rot); ctx.scale(s, s)
    ctx.set_source_rgba(0.2, 0.12, 0.06, 0.18 * alpha); rounded(ctx, -140 + 10, -170 + 14, 280, 340, 18); ctx.fill()
    ctx.set_source_rgba(*hexc("#FBF6EC")[:3], alpha); rounded(ctx, -140, -170, 280, 340, 18); ctx.fill()
    ctx.set_source_rgba(*hexc("#C9A878")[:3], alpha); ctx.set_line_width(5)
    for k in range(5):
        ctx.move_to(-100, -110 + k * 50); ctx.line_to(100 - (k == 4) * 80, -110 + k * 50)
    ctx.stroke()
    if check > 0:
        ctx.set_source_rgba(*hexc("#C9962E")[:3], alpha); ctx.set_line_width(26); ctx.set_line_cap(cairo.LINE_CAP_ROUND); ctx.set_line_join(cairo.LINE_JOIN_ROUND)
        ctx.move_to(-80, 10)
        if check < 0.35:
            ctx.line_to(-80 + 60 * check / 0.35, 10 + 60 * check / 0.35)
        else:
            ctx.line_to(-20, 70); ctx.line_to(-20 + 140 * (check - 0.35) / 0.65, 70 - 170 * (check - 0.35) / 0.65)
        ctx.stroke()
    ctx.restore()


def profile(ctx, cx, cy, s, c, alpha=1.0, tilt=0.0):
    """Side-view head and shoulders, face turned up by tilt."""
    ctx.save(); ctx.translate(cx, cy); ctx.scale(s, s)
    ctx.set_source_rgba(*c[:3], alpha)
    ctx.move_to(-260, 420); ctx.curve_to(-250, 250, -120, 200, 0, 200); ctx.curve_to(120, 200, 200, 260, 220, 420); ctx.close_path(); ctx.fill()
    ctx.rotate(-tilt)
    ctx.move_to(-40, 210); ctx.line_to(-60, 120)
    ctx.curve_to(-150, 90, -160, -80, -40, -120); ctx.curve_to(60, -150, 110, -70, 100, -20)
    ctx.line_to(140, 20); ctx.line_to(105, 35); ctx.line_to(115, 60); ctx.line_to(100, 75); ctx.line_to(110, 95)
    ctx.curve_to(80, 130, 50, 130, 40, 140); ctx.line_to(40, 210); ctx.close_path(); ctx.fill()
    ctx.restore()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a prayer note gets its gold check; does anyone say thank you?"""
    t = lt
    R.bg(ctx, hexc("#D8CFC8"))
    rays(ctx, 540, 900, 0, 2 * math.pi, 16, 1100, 0.25, t * 0.2)
    note(ctx, 540, 960, 1.6, ease(seg(t, T_ANSWERED1 - 0.3, T_ANSWERED1 + 0.4)))
    kword(ctx, "THANK YOU?", t, T_THANK1 - 0.1, 540, 380, 92, "#3B2A1E", B2 - T_THANK1 + 0.2)
    grade(ctx, desat=0.15)


def scene2(ctx, lt):
    """Psalm 20 prayed it, Psalm 21 gives thanks: two cards side by side."""
    t = lt + B2
    warm(ctx, 0.4 + 0.6 * ease(seg(t, T_PSALM2 - 0.3, T_GIVEN)))
    a1 = ease(seg(t, T_PSALM1 - 0.2, T_PSALM1 + 0.3))
    a2 = ease(seg(t, T_PSALM2 - 0.2, T_PSALM2 + 0.3))
    P.verse_card(ctx, 290, 950, 460, 620, a1, 0.95 + 0.05 * back_out(seg(t, T_PSALM1 - 0.2, T_PSALM1 + 0.3)))
    P.verse_card(ctx, 790, 950, 460, 620, a2, 0.95 + 0.05 * back_out(seg(t, T_PSALM2 - 0.2, T_PSALM2 + 0.3)))
    P.tag(ctx, "Psalm 20:4", 290, 690, seg(t, T_PSALM1 - 0.2, T_PSALM1 + 0.2), a1, 230)
    P.tag(ctx, "Psalm 21:2", 790, 690, seg(t, T_PSALM2 - 0.2, T_PSALM2 + 0.2), a2, 230)
    draw_text(ctx, "PRAYED", F_CAP, 44, "#8A6A44", 290, 790, a1)
    draw_text(ctx, "THANKS", F_CAP, 44, "#A8741A", 790, 790, a2)
    for k, ln in enumerate(("“May he", "grant you", "your heart’s", "desire.”")):
        draw_text(ctx, ln, F_SERIF_I, 54, "#3B2A1E", 290, 900 + k * 74, a1 * ease(seg(t, T_DESIRE1 - 1.2 + k * 0.2, T_DESIRE1 - 0.8 + k * 0.2)))
    for k, ln in enumerate(("“You have", "given him", "his heart’s", "desire.”")):
        draw_text(ctx, ln, F_SERIF, 54, "#7A4E14", 790, 900 + k * 74, a2 * ease(seg(t, T_GIVEN - 0.5 + k * 0.2, T_GIVEN - 0.1 + k * 0.2)))
    ck = ease(seg(t, T_DESIRE2 - 0.1, T_DESIRE2 + 0.5))
    if ck > 0:
        note(ctx, 960, 1240, 0.35, ck, 1.0, 0.1)
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_PSALM2 - 0.3, T_PSALM2)))
    draw_text(ctx, "a prayer…", F_SERIF_I, 70, "#FBF6EC", 540, 400, ti, stroke=2, stroke_color="#6A5A66")
    draw_text(ctx, "PSALM 21", F_SERIF, 140, "#3B2A1E", 540, 380, ease(seg(t, T_PSALM2 - 0.3, T_PSALM2)), 0.9 + 0.1 * back_out(seg(t, T_PSALM2 - 0.3, T_PSALM2 + 0.2)))
    draw_text(ctx, "gives thanks", F_SERIF_I, 70, "#A8741A", 540, 500, ease(seg(t, T_THANKS1 - 0.3, T_THANKS1)))


def scene3(ctx, lt):
    """The king asked for life and God gave it; a crown of fine gold; but the crown isn't the best part."""
    t = lt + B3
    warm(ctx, 1.0)
    rays(ctx, 540, 700, 0, 2 * math.pi, 18, 1300, 0.45, t * 0.2)
    ctx.set_source_rgba(*ROSE2); ctx.move_to(0, 1480); ctx.curve_to(300, 1420, 760, 1420, W, 1480); ctx.line_to(W, H); ctx.line_to(0, H); ctx.close_path(); ctx.fill()
    Q.person(ctx, 540, 1440, 1.9, hexc("#2A1C14"), 0.2 * (1 - ease(seg(t, T_GAVE - 0.3, T_GAVE))), 0, 0, 0.6 * ease(seg(t, T_GAVE - 0.3, T_GAVE + 0.2)))
    dn = ease(seg(t, T_CROWN1 - 0.3, T_GOLD + 0.2))
    dim = ease(seg(t, T_CROWN2 - 0.2, T_BEST))
    crown(ctx, 540, lerp(600, 905, dn), lerp(0.9, 0.45, dn), (1 - 0.5 * dim) * ease(seg(t, T_CROWN1 - 0.4, T_CROWN1)), (1 - dim) * dn)
    P.tag(ctx, "Psalm 21:3-4", 540, 200, seg(t, T_LIFE - 0.3, T_LIFE + 0.1), 1.0, 270)
    a1 = ease(seg(t, T_KING2 - 0.3, T_LIFE)) * (1 - ease(seg(t, T_CROWN1 - 0.5, T_CROWN1 - 0.2)))
    fit_text(ctx, "He asked for life,", F_SERIF_I, 76, "#3B2A1E", 540, 340, a1)
    fit_text(ctx, "and God gave it.", F_SERIF, 84, "#7A4E14", 540, 450, a1 * ease(seg(t, T_GAVE - 0.3, T_GAVE)))
    a2 = ease(seg(t, T_CROWN1 - 0.3, T_CROWN1)) * (1 - ease(seg(t, T_CROWN2 - 0.4, T_CROWN2 - 0.1)))
    fit_text(ctx, "a crown of fine gold", F_SERIF, 92, "#A8741A", 540, 380, a2, 0.94 + 0.06 * back_out(seg(t, T_GOLD - 0.3, T_GOLD + 0.2)))
    fit_text(ctx, "But the crown isn’t the best part…", F_SERIF_I, 66, "#3B2A1E", 540, 380, ease(seg(t, T_CROWN2 - 0.3, T_BEST)))


HEB = "פָּנִים"


def scene4(ctx, lt):
    """'You make him glad with the joy of your presence' (21:6). Panim: face. The king's joy is being before God's face."""
    t = lt + B4
    R.bg(ctx, hexc("#2E2028"))
    k = ease(seg(t, T_JOY1 - 0.4, T_PRESENCE1 + 0.3))
    g = cairo.RadialGradient(860, 300, 20, 860, 300, 1300)
    g.add_color_stop_rgba(0, 1, 0.92, 0.7, 0.9 * k); g.add_color_stop_rgba(0.5, 1, 0.8, 0.5, 0.35 * k); g.add_color_stop_rgba(1, 1, 0.75, 0.4, 0)
    ctx.set_source(g); ctx.paint()
    rays(ctx, 860, 300, 0, 2 * math.pi, 20, 1500, 0.5 * k, t * 0.2)
    dust(ctx, t, 0.5, "gold2", 6, -12)
    up = ease(seg(t, T_FACE1 - 0.3, T_FACE2 + 0.3))
    profile(ctx, 380, 1250, 1.5, lerpc(hexc("#1A1014"), hexc("#3A2418"), k), 1.0, 0.15 + 0.35 * up)
    P.tag(ctx, "Psalm 21:6", 540, 200, seg(t, T_GLAD - 0.3, T_GLAD + 0.1) if t < T_HEBREW - 0.2 else 0, 1.0, 250)
    a1 = ease(seg(t, T_GLAD - 0.3, T_GLAD)) * (1 - ease(seg(t, T_HEBREW - 0.3, T_HEBREW)))
    fit_text(ctx, "You make him glad", F_SERIF_I, 76, "#FBF6EC", 540, 360, a1, stroke=3, stroke_color="#2E2028")
    fit_text(ctx, "with the joy of your presence", F_SERIF, 76, "#F2D58A", 540, 470, a1 * ease(seg(t, T_JOY1 - 0.3, T_PRESENCE1)), stroke=3, stroke_color="#2E2028")
    hb = ease(seg(t, T_PANIM - 0.45, T_PANIM - 0.1))
    reveal = ease(seg(t, T_PANIM - 0.4, T_PANIM + 0.4))
    draw_text(ctx, "presence, in Hebrew", F_SERIF_I, 60, "#E8DCC8", 540, 330, ease(seg(t, T_HEBREW - 0.2, T_HEBREW + 0.2)), stroke=2, stroke_color="#2E2028")
    P.burn_word(ctx, HEB, F_HEB, 220, 540, 540, reveal, hb, rtl=True)
    draw_text(ctx, "pah-NEEM", F_SERIF_I, 80, "#FBF6EC", 540, 730, ease(seg(t, T_PANIM, T_PANIM + 0.3)), stroke=2, stroke_color="#2E2028")
    draw_text(ctx, "face", F_SERIF, 120, "#E3B04B", 540, 860, ease(seg(t, T_FACE1 - 0.3, T_FACE1)), 0.9 + 0.1 * back_out(seg(t, T_FACE1 - 0.3, T_FACE1 + 0.2)), stroke=3, stroke_color="#2E2028")
    fit_text(ctx, "his joy: being before God’s face", F_SERIF_I, 58, "#FBF6EC", 540, 980, ease(seg(t, T_JOY2 - 0.3, T_FACE2)), stroke=2, stroke_color="#2E2028")


def scene5(ctx, lt):
    """Why will he stand firm? He trusts the Lord; through steadfast love he will not be moved."""
    t = lt + B5
    warm(ctx, 1.0)
    wind = 1 - ease(seg(t, T_MOVED - 0.2, T_MOVED + 0.6))
    for k in range(10):
        y = 500 + k * 90 + 30 * math.sin(t * 2 + k)
        x = ((t * 900 + k * 230) % 1500) - 200
        ctx.set_source_rgba(1, 1, 1, 0.35 * wind); ctx.set_line_width(5)
        ctx.move_to(x, y); ctx.curve_to(x + 80, y - 20, x + 160, y + 20, x + 240, y); ctx.stroke()
    ctx.set_source_rgba(*hexc("#7A6A5A")); ctx.move_to(250, 1480); ctx.curve_to(350, 1300, 730, 1300, 830, 1480); ctx.line_to(830, H); ctx.line_to(250, H); ctx.close_path(); ctx.fill()
    ctx.set_source_rgba(*ROSE2); ctx.rectangle(0, 1480, W, H); ctx.fill()
    Q.person(ctx, 540, 1330, 1.7, hexc("#2A1C14"), 0, 0, 0.8, 0.1)
    P.tag(ctx, "Psalm 21:7", 540, 200, seg(t, T_TRUSTS - 0.3, T_TRUSTS + 0.1), 1.0, 250)
    draw_text(ctx, "Why will he stand firm?", F_SERIF_I, 72, "#3B2A1E", 540, 360, ease(seg(t, T_WHY - 0.2, T_FIRM)) * (1 - ease(seg(t, T_TRUSTS - 0.4, T_TRUSTS - 0.1))))
    fit_text(ctx, "He trusts the Lord.", F_SERIF, 80, "#3B2A1E", 540, 340, ease(seg(t, T_TRUSTS - 0.3, T_TRUSTS)))
    fit_text(ctx, "Through steadfast love", F_SERIF_I, 68, "#7A4E14", 540, 450, ease(seg(t, T_STEADFAST - 0.3, T_STEADFAST)))
    fit_text(ctx, "he will not be moved.", F_SERIF, 84, "#A8741A", 540, 560, ease(seg(t, T_MOVED - 0.4, T_MOVED)), 0.94 + 0.06 * back_out(seg(t, T_MOVED - 0.3, T_MOVED + 0.2)))


def scene6(ctx, lt):
    """Close: go back to one answered prayer and thank him. End card; loop."""
    t = lt + B6
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_ANSWERED3 - 0.4, T_ANSWERED3))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    note(ctx, 540, 1000, 1.2, ease(seg(t, T_ANSWERED2 - 0.2, T_ANSWERED2 + 0.4)), ca)
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "one answered prayer", F_SERIF_I, 70, "#3B2A1E", 540, 460, ca * ease(seg(t, T_ANSWERED2 - 0.3, T_ANSWERED2)))
    draw_text(ctx, "thank him for it", F_SERIF, 76, "#A8741A", 540, 570, ca * ease(seg(t, T_THANK2 - 0.3, T_THANK2)))
    end_card(ctx, t, "PSALM 21", ICON, "He answered.", "Now say thanks.", T_ANSWERED3, T_THANKS2)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    note(c, x, y + 10, 0.62, 1.0, 1.0, -0.06)

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, B6, scene5), (B6, DUR + 1, scene6)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 21", ICON, "He answered.", "Now say thanks.", f"{E.dir}/psalm21_thumbnail.png")
    else:
        E.main(sys.argv)
