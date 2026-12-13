"""Psalm 24 Short. Ochre and stone: the whole earth; the Lord's hill; ancient city gates that lift for the King of glory;
a balance that drops under the weight of glory (kavod). Central image: the opened gate with light pouring through."""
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

E = Episode(24)
wt, DUR = E.wt, E.dur
T_OWNS = wt("owns"); T_YOURS = wt("yours"); T_PSALM = wt("psalm"); T_EARTH = wt("earth"); T_EVERYTHING = wt("everything")
T_ASKS = wt("asks"); T_CLIMB = wt("climb"); T_HOLY = wt("holy"); T_CLEAN = wt("clean"); T_PURE = wt("pure"); T_BLESSING = wt("blessing")
T_THEN2 = wt("then", 2); T_ANCIENT = wt("ancient"); T_HEADS = wt("heads"); T_KING1 = wt("king", 1); T_KING2 = wt("king", 2)
T_MIGHTY = wt("mighty"); T_HOSTS = wt("hosts"); T_HEBREW = wt("hebrew"); T_KAVOD = wt("kahvode"); T_HEAVY = wt("heavy")
T_WEIGHT = wt("weight"); T_REAL = wt("real"); T_MATTERS = wt("matters"); T_TODAY = wt("today"); T_DOOR = wt("door")
T_SHUT = wt("shut"); T_KING3 = wt("king", 3); T_LIFT2 = wt("lift", 2); T_LET2 = wt("let", 2)

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_THEN2 - 0.35
B4 = wt("glory", 3) - 0.35
B5 = T_TODAY - 0.4

E.zooms = [(0.1, 0.12), (T_YOURS, 0.08), (T_EARTH, 0.08), (T_HOLY, 0.06), (T_PURE, 0.07), (T_HEADS, 0.08),
           (T_KING2, 0.08), (T_HOSTS, 0.1), (T_KAVOD, 0.12), (T_WEIGHT, 0.1), (T_LIFT2, 0.07), (T_LET2, 0.1)]
E.shakes = [(0.1, 10, 0.5), (T_HEAVY + 0.2, 18, 0.7), (T_HEADS - 0.2, 10, 0.8)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_KING1, (1, 0.93, 0.75), 0.45, 0.6), (T_KAVOD, (1, 0.88, 0.55), 0.3, 0.4),
             (T_LET2, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5)]

STONE = hexc("#9A8A72")
STONE2 = hexc("#6E604C")


def gate(ctx, cx, base, w, h, lift, light, alpha=1.0):
    """City gate: two towers, an arch, and a portcullis that lifts."""
    ctx.save()
    ctx.set_source_rgba(*STONE[:3], alpha)
    ctx.rectangle(cx - w / 2 - 170, base - h - 160, 170, h + 160); ctx.fill()
    ctx.rectangle(cx + w / 2, base - h - 160, 170, h + 160); ctx.fill()
    ctx.rectangle(cx - w / 2, base - h - 120, w, 140); ctx.fill()
    for x in range(int(cx - w / 2 - 170), int(cx + w / 2 + 170), 60):
        ctx.rectangle(x, base - h - 200, 34, 44); ctx.fill()
    ctx.set_source_rgba(*STONE2[:3], alpha); ctx.set_line_width(3)
    for r in range(0, int(h + 160), 50):
        ctx.move_to(cx - w / 2 - 170, base - r); ctx.line_to(cx - w / 2, base - r); ctx.move_to(cx + w / 2, base - r); ctx.line_to(cx + w / 2 + 170, base - r)
    ctx.stroke()
    ctx.move_to(cx - w / 2, base); ctx.line_to(cx - w / 2, base - h + w / 2); ctx.arc(cx, base - h + w / 2, w / 2, math.pi, 2 * math.pi); ctx.line_to(cx + w / 2, base); ctx.close_path()
    ctx.save(); ctx.clip()
    g = cairo.LinearGradient(0, base - h, 0, base)
    g.add_color_stop_rgba(0, *lerpc(hexc("#1A140E"), hexc("#FFF1C8"), light)[:3], alpha); g.add_color_stop_rgba(1, *lerpc(hexc("#2A2016"), hexc("#FFD98A"), light)[:3], alpha)
    ctx.set_source(g); ctx.paint()
    if light > 0:
        rays(ctx, cx, base - h * 0.4, 0, 2 * math.pi, 14, 700, 0.7 * light * alpha, 0)
    py = -h * lift
    ctx.set_source_rgba(*hexc("#3A2E22")[:3], alpha); ctx.set_line_width(14)
    for x in range(int(cx - w / 2) + 30, int(cx + w / 2), 60):
        ctx.move_to(x, base - h + py); ctx.line_to(x, base + py); ctx.stroke()
    for y in range(int(base - h) + 40, int(base), 70):
        ctx.move_to(cx - w / 2, y + py); ctx.line_to(cx + w / 2, y + py); ctx.stroke()
    ctx.restore()
    ctx.restore()


def balance(ctx, cx, cy, tilt, wt_a, alpha=1.0):
    ctx.save(); ctx.translate(cx, cy)
    ctx.set_source_rgba(*hexc("#7A5230")[:3], alpha); ctx.rectangle(-12, 0, 24, 380); ctx.fill(); rounded(ctx, -120, 370, 240, 30, 10); ctx.fill()
    ctx.rotate(tilt)
    ctx.set_source_rgba(*hexc("#C9962E")[:3], alpha); ctx.rectangle(-300, -10, 600, 20); ctx.fill()
    for side in (-1, 1):
        x = side * 280
        ctx.set_line_width(4); ctx.move_to(x, 0); ctx.line_to(x - 70, 180); ctx.move_to(x, 0); ctx.line_to(x + 70, 180); ctx.stroke()
        ctx.save(); ctx.translate(x, 180); ctx.rotate(-tilt)
        ctx.move_to(-110, 0); ctx.curve_to(-80, 50, 80, 50, 110, 0); ctx.close_path(); ctx.fill()
        if side == 1 and wt_a > 0:
            ctx.set_source_rgba(*hexc("#E3B04B")[:3], alpha * wt_a)
            ctx.move_to(-60, -10); ctx.line_to(60, -10); ctx.line_to(40, -110); ctx.line_to(-40, -110); ctx.close_path(); ctx.fill()
            draw_text(ctx, "GLORY", F_CAP, 30, "#3B2A1E", 0, -58, alpha * wt_a)
        if side == -1:
            ctx.set_source_rgba(0.85, 0.8, 0.7, alpha); ctx.arc(0, -25, 22, 0, 2 * math.pi); ctx.fill()
        ctx.restore()
    ctx.restore()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: a figure behind a pile of 'mine' things: house, car, phone, cash."""
    t = lt
    R.bg(ctx, hexc("#D8CEBC"))
    ctx.set_source_rgba(*hexc("#A8987E")); ctx.rectangle(0, 1460, W, H); ctx.fill()
    Q.person(ctx, 300, 1470, 1.6, hexc("#2A2420"), 0, 0, 0, 0.4)
    items = [(560, 1460, "house"), (760, 1460, "car"), (650, 1250, "phone"), (860, 1260, "cash")]
    for k, (x, y, kind) in enumerate(items):
        a = ease(seg(t, 0.2 + k * 0.25, 0.5 + k * 0.25))
        ctx.set_source_rgba(*hexc("#7A6A58")[:3], a)
        if kind == "house":
            ctx.rectangle(x - 90, y - 150, 180, 150); ctx.fill(); ctx.move_to(x - 110, y - 150); ctx.line_to(x, y - 240); ctx.line_to(x + 110, y - 150); ctx.fill()
        elif kind == "car":
            rounded(ctx, x - 110, y - 90, 220, 70, 20); ctx.fill(); rounded(ctx, x - 60, y - 140, 120, 60, 20); ctx.fill()
            ctx.arc(x - 60, y - 20, 22, 0, 2 * math.pi); ctx.arc(x + 60, y - 20, 22, 0, 2 * math.pi); ctx.fill()
        elif kind == "phone":
            rounded(ctx, x - 45, y - 170, 90, 170, 16); ctx.fill()
        else:
            ctx.rectangle(x - 80, y - 60, 160, 60); ctx.fill()
    kword(ctx, "MINE?", t, T_YOURS - 0.1, 540, 380, 150, "#3B2A1E", B2 - T_YOURS + 0.2)


def scene2(ctx, lt):
    """Title; the earth is the Lord's and everything in it; who may climb his hill? clean hands, a pure heart."""
    t = lt + B2
    hill_k = ease(seg(t, T_ASKS - 0.4, T_ASKS))
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *hexc("#3A4A6A")); g.add_color_stop_rgba(1, *lerpc(hexc("#8A9AB0"), hexc("#F3DFB0"), hill_k))
    ctx.set_source(g); ctx.paint()
    if hill_k < 1:
        ea = ease(seg(t, T_EARTH - 0.4, T_EARTH)) * (1 - hill_k)
        g2 = cairo.RadialGradient(540, 1100, 40, 540, 1100, 380)
        g2.add_color_stop_rgba(0, *hexc("#8FB6C0")[:3], ea); g2.add_color_stop_rgba(1, *hexc("#3E6E7A")[:3], ea)
        ctx.set_source(g2); ctx.arc(540, 1100, 360, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(*hexc("#7FAA4E")[:3], ea)
        for cx, cy, rx, ry in ((440, 1010, 130, 80), (650, 1150, 100, 140), (480, 1230, 80, 60), (680, 960, 70, 50)):
            ctx.save(); ctx.translate(cx, cy); ctx.scale(rx, ry); ctx.arc(0, 0, 1, 0, 2 * math.pi); ctx.restore(); ctx.fill()
        rays(ctx, 540, 1100, 0, 2 * math.pi, 18, 900, 0.3 * ea, t * 0.2)
    if hill_k > 0:
        ctx.set_source_rgba(*hexc("#A8875A")[:3], hill_k)
        ctx.move_to(-50, H); ctx.curve_to(200, 1300, 400, 900, 540, 860); ctx.curve_to(680, 900, 880, 1300, 1130, H); ctx.close_path(); ctx.fill()
        ctx.set_source_rgba(*hexc("#E8D2A6")[:3], hill_k); ctx.rectangle(470, 760, 140, 100); ctx.fill()
        ctx.move_to(450, 760); ctx.line_to(540, 700); ctx.line_to(630, 760); ctx.close_path(); ctx.fill()
        rays(ctx, 540, 760, 0, 2 * math.pi, 14, 700, 0.4 * hill_k, t * 0.3)
        cl = ease(seg(t, T_CLIMB - 0.2, T_BLESSING + 0.3))
        px, py = lerp(240, 470, cl), lerp(1500, 920, cl)
        Q.person(ctx, px, py, 1.0, hexc("#2A1C14"), 0, 0, 0, 0.3 + 0.5 * ease(seg(t, T_CLEAN - 0.2, T_CLEAN + 0.2)), 0, hill_k)
        hg = ease(seg(t, T_CLEAN - 0.3, T_PURE + 0.3))
        if hg > 0:
            g3 = cairo.RadialGradient(px, py - 140, 5, px, py - 140, 160)
            g3.add_color_stop_rgba(0, 1, 0.95, 0.75, 0.8 * hg); g3.add_color_stop_rgba(1, 1, 0.9, 0.6, 0)
            ctx.set_source(g3); ctx.arc(px, py - 140, 160, 0, 2 * math.pi); ctx.fill()
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_EARTH - 0.4, T_EARTH - 0.1)))
    draw_text(ctx, "PSALM 24", F_SERIF, 150, "#FBF6EC", 540, 420, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#3A4A6A")
    a1 = ease(seg(t, T_EARTH - 0.3, T_EARTH)) * (1 - hill_k)
    P.tag(ctx, "Psalm 24:1", 540, 200, seg(t, T_EARTH - 0.3, T_EARTH + 0.1) if t < T_ASKS - 0.3 else 0, 1.0, 250)
    fit_text(ctx, "The earth is the Lord’s", F_SERIF, 88, "#FBF6EC", 540, 380, a1, stroke=3, stroke_color="#3A4A6A")
    fit_text(ctx, "and everything in it", F_SERIF_I, 72, "#F2D58A", 540, 490, a1 * ease(seg(t, T_EVERYTHING - 0.3, T_EVERYTHING)), stroke=3, stroke_color="#3A4A6A")
    P.tag(ctx, "Psalm 24:3-5", 540, 200, seg(t, T_ASKS - 0.2, T_ASKS + 0.2), 1.0, 270)
    a2 = ease(seg(t, T_CLIMB - 0.3, T_CLIMB)) * (1 - ease(seg(t, T_CLEAN - 0.4, T_CLEAN - 0.1)))
    fit_text(ctx, "Who may climb the Lord’s hill?", F_SERIF_I, 70, "#FBF6EC", 540, 360, a2, stroke=3, stroke_color="#3A4A6A")
    a3 = ease(seg(t, T_CLEAN - 0.3, T_CLEAN))
    fit_text(ctx, "clean hands", F_SERIF, 92, "#FBF6EC", 540, 340, a3, stroke=3, stroke_color="#3A4A6A")
    fit_text(ctx, "and a pure heart", F_SERIF_I, 80, "#F2D58A", 540, 450, ease(seg(t, T_PURE - 0.3, T_PURE)), stroke=3, stroke_color="#3A4A6A")
    fit_text(ctx, "blessing and righteousness from God", F_SERIF_I, 54, "#FBF6EC", 540, 550, ease(seg(t, T_BLESSING - 0.3, T_BLESSING + 0.3)), stroke=2, stroke_color="#3A4A6A")


def scene3(ctx, lt):
    """The ancient doors lift up their heads; the King of glory comes in. The Lord, strong and mighty; the Lord of hosts."""
    t = lt + B3
    k = ease(seg(t, T_KING1 - 0.4, T_KING1 + 0.4))
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(hexc("#4A4038"), hexc("#F0B86E"), k)); g.add_color_stop_rgba(1, *lerpc(hexc("#8A7A64"), hexc("#FBEBC8"), k))
    ctx.set_source(g); ctx.paint()
    lift = ease(seg(t, T_HEADS - 0.5, T_KING1))
    gate(ctx, 540, 1560, 360, 620, lift, k)
    ctx.set_source_rgba(*hexc("#7A6A54")); ctx.rectangle(0, 1560, W, H); ctx.fill()
    draw_text(ctx, "the ancient doors", F_SERIF_I, 70, "#FBF6EC", 540, 360, ease(seg(t, T_ANCIENT - 0.3, T_ANCIENT)) * (1 - ease(seg(t, T_KING1 - 0.4, T_KING1 - 0.1))), stroke=3, stroke_color="#3A3028")
    draw_text(ctx, "lift up your heads!", F_SERIF, 84, "#F2D58A", 540, 470, ease(seg(t, T_HEADS - 0.4, T_HEADS)) * (1 - ease(seg(t, T_KING1 - 0.4, T_KING1 - 0.1))), stroke=3, stroke_color="#3A3028")
    P.tag(ctx, "Psalm 24:7-10", 540, 200, seg(t, T_ANCIENT - 0.3, T_ANCIENT + 0.1), 1.0, 290)
    a2 = ease(seg(t, T_KING1 - 0.3, T_KING1)) * (1 - ease(seg(t, T_KING2 - 0.4, T_KING2 - 0.1)))
    fit_text(ctx, "the King of glory comes in", F_SERIF, 80, "#3B2A1E", 540, 360, a2)
    a3 = ease(seg(t, T_KING2 - 0.3, T_KING2))
    fit_text(ctx, "Who is this King of glory?", F_SERIF_I, 72, "#3B2A1E", 540, 340, a3)
    fit_text(ctx, "The Lord, strong and mighty.", F_SERIF, 76, "#7A4E14", 540, 450, ease(seg(t, T_MIGHTY - 0.5, T_MIGHTY)))
    fit_text(ctx, "The Lord of hosts.", F_SERIF, 96, "#A8741A", 540, 570, ease(seg(t, T_HOSTS - 0.4, T_HOSTS)), 0.92 + 0.08 * back_out(seg(t, T_HOSTS - 0.3, T_HOSTS + 0.2)))


HEB = "כָּבוֹד"


def scene4(ctx, lt):
    """Nugget: kavod, glory, from a root meaning heavy. A balance drops under the weight of glory."""
    t = lt + B4
    R.bg(ctx, hexc("#2A2018"))
    dust(ctx, t, 0.5, "gold2", 6, -12)
    hb = ease(seg(t, T_KAVOD - 0.45, T_KAVOD - 0.1))
    reveal = ease(seg(t, T_KAVOD - 0.4, T_KAVOD + 0.4))
    rays(ctx, 540, 480, 0, 2 * math.pi, 18, 1000, hb * 0.5, t * 0.4)
    draw_text(ctx, "“Glory,” in Hebrew", F_SERIF_I, 62, "#E8DCC8", 540, 300, ease(seg(t, T_HEBREW - 0.3, T_HEBREW)))
    P.burn_word(ctx, HEB, F_HEB, 220, 540, 480, reveal, hb, rtl=True)
    draw_text(ctx, "kah-VODE", F_SERIF_I, 80, "#FBF6EC", 540, 660, ease(seg(t, T_KAVOD, T_KAVOD + 0.3)))
    fit_text(ctx, "from a root meaning heavy", F_SERIF, 64, "#E3B04B", 540, 780, ease(seg(t, T_HEAVY - 0.6, T_HEAVY)))
    drop = ease(seg(t, T_HEAVY - 0.1, T_HEAVY + 0.5))
    balance(ctx, 540, 1080, lerp(-0.12, 0.3, drop), ease(seg(t, T_HEAVY - 0.5, T_HEAVY - 0.1)))
    fit_text(ctx, "God’s glory has weight.", F_SERIF, 70, "#FBF6EC", 540, 1620, ease(seg(t, T_WEIGHT - 0.4, T_WEIGHT)))
    fit_text(ctx, "It’s real, and it matters.", F_SERIF_I, 60, "#E8DCC8", 540, 1720, ease(seg(t, T_REAL - 0.3, T_MATTERS)))


def scene5(ctx, lt):
    """Close: open one door you've kept shut and let the King in. End card; loop."""
    t = lt + B5
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 300, 0, 2 * math.pi, 16, 1200, 0.45, t * 0.2)
    end = ease(seg(t, T_LIFT2 - 0.4, T_LIFT2))
    ca = ease(seg(lt, 0.0, 0.4)) * (1 - end)
    op = ease(seg(t, T_SHUT, T_KING3 + 0.2))
    ctx.save(); ctx.push_group()
    ctx.set_source_rgba(*hexc("#FFE8B0")); rounded(ctx, 380, 800, 320, 520, 12); ctx.fill()
    rays(ctx, 540, 1060, 0, 2 * math.pi, 14, 600, 0.6 * op, t * 0.3)
    ctx.set_source_rgba(*hexc("#7A5230")); ctx.set_line_width(16); rounded(ctx, 380, 800, 320, 520, 12); ctx.stroke()
    ctx.save(); ctx.translate(380, 800); ctx.scale(1 - 0.85 * op, 1)
    ctx.set_source_rgba(*hexc("#9A6A3A")); ctx.rectangle(0, 0, 320, 520); ctx.fill()
    ctx.set_source_rgba(*hexc("#E3B04B")); ctx.arc(270, 270, 16, 0, 2 * math.pi); ctx.fill()
    ctx.restore()
    ctx.pop_group_to_source(); ctx.paint_with_alpha(ca); ctx.restore()
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#3B2A1E", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "open one door you’ve kept shut", F_SERIF_I, 60, "#3B2A1E", 540, 460, ca * ease(seg(t, T_DOOR - 0.4, T_DOOR)))
    draw_text(ctx, "and let the King in", F_SERIF, 78, "#A8741A", 540, 570, ca * ease(seg(t, T_KING3 - 0.4, T_KING3)))
    end_card(ctx, t, "PSALM 24", ICON, "Lift up your head.", "Let him in.", T_LIFT2, T_LET2)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    c.save(); c.translate(x, y + 150); c.scale(0.42, 0.42)
    gate(c, 0, 0, 360, 520, 0.8, 1.0)
    c.restore()

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, DUR + 1, scene5)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 24", ICON, "Lift up your head.", "Let him in.", f"{E.dir}/psalm24_thumbnail.png")
    else:
        E.main(sys.argv)
