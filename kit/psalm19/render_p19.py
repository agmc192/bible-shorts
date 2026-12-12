"""Psalm 19 Short. Deep blue night sky that turns to a running sun; an open scroll glowing with honey-gold light;
a prayer card; the go'el who buys back what was lost. Central image: the sky above the open word (look up, then look in)."""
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

E = Episode(19)
wt, DUR = E.wt, E.dur
T_TOLD = wt("told"); T_WORD1 = wt("word", 1); T_SAID = wt("said"); T_PSALM = wt("psalm"); T_HEAVENS = wt("heavens")
T_GLORY = wt("glory"); T_DAY1 = wt("day", 1); T_SPEECH = wt("speech"); T_WORDS1 = wt("words", 1); T_SUN = wt("sun")
T_JOY = wt("joy"); T_STRONG = wt("strong"); T_THEN1 = wt("then", 1); T_WORD2 = wt("word", 2); T_PERFECT = wt("perfect")
T_REVIVING = wt("reviving"); T_SOUL = wt("soul"); T_HONEY = wt("honey"); T_WARNS = wt("warns"); T_CLEARED = wt("cleared")
T_FAULTS = wt("faults"); T_SEE = wt("see"); T_PRAYS = wt("prays"); T_WORDS2 = wt("words", 2); T_MOUTH = wt("mouth")
T_MEDITATION = wt("meditation"); T_HEART = wt("heart"); T_ACCEPTABLE = wt("acceptable"); T_LORD = wt("lord"); T_ROCK = wt("rock")
T_REDEEMER1 = wt("redeemer", 1); T_REDEEMER2 = wt("redeemer", 2); T_GOEL = wt("gohayl"); T_RELATIVE = wt("relative")
T_BUY = wt("buy"); T_LOST = wt("lost"); T_TODAY = wt("today"); T_LOOK1 = wt("look", 1); T_THEN2 = wt("then", 2)
T_OPEN = wt("open"); T_LOOK2 = wt("look", 2); T_THEN3 = wt("then", 3)

B1 = 0.0
B2 = T_PSALM - 0.35
B3 = T_THEN1 - 0.35
B4 = T_PRAYS - 0.6
B5 = T_REDEEMER2 - 0.4
B6 = T_TODAY - 0.4

E.zooms = [(0.1, 0.12), (T_SAID, 0.08), (T_GLORY, 0.08), (T_SUN, 0.07), (T_STRONG, 0.06), (T_PERFECT, 0.07),
           (T_HONEY, 0.07), (T_ROCK, 0.08), (T_GOEL, 0.12), (T_LOST, 0.06), (T_LOOK2, 0.07), (T_THEN3, 0.1)]
E.shakes = [(0.1, 10, 0.5)]
E.flashes = [(0.1, (1, 1, 1), 0.25, 0.3), (T_SUN, (1, 0.93, 0.7), 0.4, 0.55), (T_GOEL, (1, 0.88, 0.55), 0.3, 0.4),
             (T_THEN3, (1, 0.95, 0.85), 0.35, 0.45)]
E.blur = [(b - 0.3, b + 0.1) for b in (B2, B3, B4, B5, B6)]

NAVY = hexc("#141C3A")
NAVY2 = hexc("#2E3E6E")


def sky(ctx, t, day=0.0):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *lerpc(NAVY, hexc("#F0B86E"), day))
    g.add_color_stop_rgba(0.6, *lerpc(NAVY2, hexc("#F7D9A0"), day))
    g.add_color_stop_rgba(1, *lerpc(hexc("#4A5A88"), hexc("#FBEBC8"), day))
    ctx.set_source(g); ctx.paint()
    r = random.Random(19)
    for i in range(110):
        x, y = r.uniform(0, W), r.uniform(0, 1300)
        a = (0.35 + 0.55 * abs(math.sin(t * 1.3 + i * 0.7))) * (1 - day)
        ctx.set_source_rgba(1, 0.97, 0.85, a)
        ctx.arc(x, y, r.uniform(1.5, 4.2), 0, 2 * math.pi); ctx.fill()


def scroll(ctx, cx, cy, w, h, open_, glow=0.0, alpha=1.0):
    """An open scroll, rolled at both ends."""
    if alpha <= 0.01:
        return
    ww = w * open_
    if glow > 0:
        g = cairo.RadialGradient(cx, cy, 20, cx, cy, w)
        g.add_color_stop_rgba(0, 1, 0.88, 0.5, 0.6 * glow * alpha); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        ctx.set_source(g); ctx.arc(cx, cy, w, 0, 2 * math.pi); ctx.fill()
    ctx.set_source_rgba(*hexc("#F3E6C8")[:3], alpha); ctx.rectangle(cx - ww / 2, cy - h / 2, ww, h); ctx.fill()
    ctx.set_source_rgba(*hexc("#C9A878")[:3], alpha * 0.8); ctx.set_line_width(5)
    for k in range(6):
        y = cy - h / 2 + 60 + k * (h - 120) / 5
        ctx.move_to(cx - ww / 2 + 50, y); ctx.line_to(cx + ww / 2 - 50, y)
    ctx.stroke()
    for side in (-1, 1):
        x = cx + side * ww / 2
        ctx.set_source_rgba(*hexc("#B88A4E")[:3], alpha); rounded(ctx, x - 28, cy - h / 2 - 30, 56, h + 60, 28); ctx.fill()
        ctx.set_source_rgba(*hexc("#7A5230")[:3], alpha); rounded(ctx, x - 10, cy - h / 2 - 60, 20, h + 120, 10); ctx.fill()


def honey_drops(ctx, t, x, y0, alpha):
    for k in range(5):
        u = (t * 0.7 + k / 5) % 1
        ctx.set_source_rgba(0.88, 0.62, 0.15, alpha * (1 - u * 0.5))
        yy = y0 + 420 * u * u
        ctx.move_to(x + k * 40 - 80, yy - 26); ctx.curve_to(x + k * 40 - 64, yy - 4, x + k * 40 - 64, yy + 14, x + k * 40 - 80, yy + 14)
        ctx.curve_to(x + k * 40 - 96, yy + 14, x + k * 40 - 96, yy - 4, x + k * 40 - 80, yy - 26); ctx.fill()


# ---------------------------------------------------------------- scenes
def scene1(ctx, lt):
    """Hook: two figures; one look says it all; an empty speech bubble."""
    t = lt
    R.bg(ctx, hexc("#C8C2B4"))
    ctx.set_source_rgba(*hexc("#8E8676")); ctx.rectangle(0, 1460, W, H); ctx.fill()
    Q.person(ctx, 340, 1470, 1.7, hexc("#2A2A2E"), 0, 0, 0, 0.05)
    Q.person(ctx, 760, 1470, 1.6, hexc("#3A3530"), 0.15 * ease(seg(t, 0.6, 1.0)), 0, 0, 0.05)
    ba = ease(seg(t, 0.3, 0.6))
    P4.bubble(ctx, 400, 900, 280, 130, hexc("#FFF4DE"), ba, 1)
    for k in range(3):
        a = ba * (0.4 + 0.6 * abs(math.sin(t * 4 - k * 0.6)))
        ctx.set_source_rgba(0.25, 0.18, 0.12, a); ctx.arc(340 + k * 60, 900, 14, 0, 2 * math.pi); ctx.fill()
    kword(ctx, "WITHOUT A WORD?", t, T_WORD1 - 0.1, 540, 380, 96, "#3B2A1E", B2 - T_WORD1 + 0.2)
    grade(ctx, desat=0.2)


def scene2(ctx, lt):
    """Title; the heavens tell the glory of God; day after day, speech with no words; the sun runs with joy."""
    t = lt + B2
    day = ease(seg(t, T_SUN - 0.6, T_STRONG))
    sky(ctx, t, day)
    sx = lerp(-200, 1250, clamp((t - (T_SUN - 0.6)) / (B3 - T_SUN + 1.0)))
    sy = 1100 - 700 * math.sin(math.pi * clamp((sx + 200) / 1450))
    if day > 0:
        g = cairo.RadialGradient(sx, sy, 20, sx, sy, 360)
        g.add_color_stop_rgba(0, 1, 0.95, 0.7, day); g.add_color_stop_rgba(1, 1, 0.8, 0.4, 0)
        ctx.set_source(g); ctx.arc(sx, sy, 360, 0, 2 * math.pi); ctx.fill()
        ctx.set_source_rgba(1, 0.9, 0.55, day); ctx.arc(sx, sy, 110, 0, 2 * math.pi); ctx.fill()
        rays(ctx, sx, sy, 0, 2 * math.pi, 16, 700, 0.5 * day, t * 0.5)
    V.hills(ctx, 1450, 60, lerpc(hexc("#1E2848"), hexc("#B08A5A"), day), t * 0.0, 7)
    ctx.set_source_rgba(*lerpc(hexc("#141C30"), hexc("#8A6A44"), day)); ctx.rectangle(0, 1520, W, H); ctx.fill()
    if day < 1:
        for k, (wx, wy) in enumerate(((260, 620), (760, 540), (520, 820))):
            a = ease(seg(t, T_SPEECH - 0.3 + k * 0.15, T_SPEECH + k * 0.15)) * (1 - ease(seg(t, T_SUN - 0.5, T_SUN))) * (1 - day)
            if a > 0:
                ctx.set_source_rgba(1, 0.95, 0.8, 0.5 * a); ctx.set_line_width(5)
                for rr in (40, 80, 120):
                    ctx.arc(wx, wy, rr + 20 * math.sin(t * 3 + k), -0.6, 0.6); ctx.stroke()
    ti = ease(seg(lt, 0.0, 0.3)) * (1 - ease(seg(t, T_HEAVENS - 0.3, T_HEAVENS)))
    draw_text(ctx, "PSALM 19", F_SERIF, 150, "#FBF6EC", 540, 420, ti, 0.9 + 0.1 * back_out(seg(lt, 0.0, 0.3)), stroke=3, stroke_color="#141C3A")
    a1 = ease(seg(t, T_HEAVENS - 0.3, T_HEAVENS)) * (1 - ease(seg(t, T_DAY1 - 0.3, T_DAY1)))
    P.tag(ctx, "Psalm 19:1", 540, 200, seg(t, T_HEAVENS - 0.3, T_HEAVENS + 0.1) if t < T_DAY1 - 0.2 else 0, 1.0, 250)
    fit_text(ctx, "The heavens declare", F_SERIF_I, 76, "#FBF6EC", 540, 360, a1, stroke=3, stroke_color="#141C3A")
    fit_text(ctx, "the glory of God", F_SERIF, 96, "#F2D58A", 540, 470, a1 * ease(seg(t, T_GLORY - 0.3, T_GLORY)), stroke=3, stroke_color="#141C3A")
    a2 = ease(seg(t, T_DAY1 - 0.3, T_DAY1)) * (1 - ease(seg(t, T_SUN - 0.4, T_SUN - 0.1)))
    P.tag(ctx, "Psalm 19:2-3", 540, 200, seg(t, T_DAY1 - 0.3, T_DAY1 + 0.1) if t < T_SUN - 0.3 else 0, 1.0, 270)
    fit_text(ctx, "Day after day, they pour out speech", F_SERIF_I, 66, "#FBF6EC", 540, 360, a2, stroke=3, stroke_color="#141C3A")
    fit_text(ctx, "with no words at all", F_SERIF, 84, "#F2D58A", 540, 470, a2 * ease(seg(t, T_WORDS1 - 0.4, T_WORDS1)), stroke=3, stroke_color="#141C3A")
    a3 = ease(seg(t, T_SUN - 0.3, T_SUN))
    P.tag(ctx, "Psalm 19:5", 540, 200, seg(t, T_SUN - 0.3, T_SUN + 0.1), 1.0, 250)
    fit_text(ctx, "The sun runs its course with joy,", F_SERIF_I, 66, "#3B2A1E", 540, 360, a3)
    fit_text(ctx, "like a strong man", F_SERIF, 92, "#A8741A", 540, 470, ease(seg(t, T_STRONG - 0.3, T_STRONG)))


def scene3(ctx, lt):
    """God's word: perfect, reviving the soul, sweeter than honey; it warns; cleared of hidden faults."""
    t = lt + B3
    R.bg(ctx, hexc("#2A2030"))
    rays(ctx, 540, 1000, 0, 2 * math.pi, 18, 1200, 0.35 * ease(seg(t, T_PERFECT - 0.3, T_PERFECT)), t * 0.2)
    dust(ctx, t, 0.5, "gold2", 6, -12)
    op = ease(seg(t, T_WORD2 - 0.5, T_WORD2 + 0.2))
    scroll(ctx, 540, 1050, 720, 460, max(0.08, op), 0.4 + 0.6 * ease(seg(t, T_REVIVING - 0.3, T_SOUL)))
    ha = ease(seg(t, T_HONEY - 0.4, T_HONEY)) * (1 - ease(seg(t, T_WARNS - 0.3, T_WARNS)))
    if ha > 0:
        honey_drops(ctx, t, 540, 1290, ha)
    sh = ease(seg(t, T_CLEARED - 0.3, T_FAULTS))
    if sh > 0:
        r = random.Random(12)
        for k in range(7):
            x, y = r.uniform(250, 830), r.uniform(900, 1200)
            fade = 1 - ease(seg(t, T_SEE - 0.1, T_SEE + 0.6))
            ctx.set_source_rgba(0.1, 0.07, 0.08, 0.55 * sh * fade); ctx.arc(x, y, r.uniform(20, 45), 0, 2 * math.pi); ctx.fill()
    draw_text(ctx, "David turns to God’s word", F_SERIF_I, 64, "#E8DCC8", 540, 360, ease(seg(t, T_THEN1, T_WORD2)) * (1 - ease(seg(t, T_PERFECT - 0.4, T_PERFECT - 0.1))))
    beats = [("perfect, reviving the soul", T_PERFECT, T_HONEY - 0.3, "Psalm 19:7"), ("sweeter than honey", T_HONEY, T_WARNS - 0.3, "Psalm 19:10"),
             ("by them he is warned", T_WARNS, T_CLEARED - 0.3, "Psalm 19:11"), ("clear me from hidden faults", T_CLEARED, B4 + 0.2, "Psalm 19:12")]
    for txt, a, b, ref in beats:
        al = ease(seg(t, a - 0.3, a)) * (1 - ease(seg(t, b - 0.1, b + 0.2)))
        if al > 0.01:
            P.tag(ctx, ref, 540, 200, 1.0, al, 260)
            fit_text(ctx, txt, F_SERIF, 84, "#F2D58A", 540, 380, al, 0.95 + 0.05 * back_out(seg(t, a - 0.3, a + 0.2)))


def scene4(ctx, lt):
    """The prayer, Psalm 19:14, written out on a card line by line."""
    t = lt + B4
    R.bg(ctx, hexc("#EBD2A6"))
    rays(ctx, 540, 900, 0, 2 * math.pi, 16, 1200, 0.4, t * 0.2)
    ca = ease(seg(lt, 0.0, 0.4))
    P.verse_card(ctx, 540, 960, 900, 900, ca, 0.95 + 0.05 * back_out(seg(lt, 0.0, 0.4)))
    P.tag(ctx, "Psalm 19:14", 540, 200, seg(t, T_PRAYS - 0.2, T_PRAYS + 0.2), 1.0, 260)
    draw_text(ctx, "so he prays", F_SERIF_I, 70, "#3B2A1E", 540, 360, ease(seg(t, T_PRAYS - 0.3, T_PRAYS)))
    lines = [("Let the words of my mouth", T_WORDS2, "#3B2A1E", F_SERIF_I), ("and the meditation of my heart", T_MEDITATION, "#3B2A1E", F_SERIF_I),
             ("be acceptable in your sight,", T_ACCEPTABLE, "#3B2A1E", F_SERIF_I), ("O Lord,", T_LORD, "#7A4E14", F_SERIF),
             ("my rock and my redeemer.", T_ROCK, "#A8741A", F_SERIF)]
    for k, (txt, tk, c, f) in enumerate(lines):
        fit_text(ctx, txt, f, 60 if f == F_SERIF_I else 72, c, 540, 690 + k * 120, ease(seg(t, tk - 0.35, tk + 0.05)), maxw=800)


HEB = "גֹּאֵל"


def scene5(ctx, lt):
    """Nugget: go'el, the close relative who steps in to buy back what was lost."""
    t = lt + B5
    R.bg(ctx, hexc("#2A1D24"))
    dust(ctx, t, 0.5, "gold2", 6, -12)
    hb = ease(seg(t, T_GOEL - 0.45, T_GOEL - 0.1))
    reveal = ease(seg(t, T_GOEL - 0.4, T_GOEL + 0.4))
    rays(ctx, 540, 560, 0, 2 * math.pi, 18, 1000, hb * 0.5, t * 0.4)
    draw_text(ctx, "“Redeemer,” in Hebrew", F_SERIF_I, 62, "#E8DCC8", 540, 330, ease(seg(t, T_REDEEMER2 - 0.3, T_REDEEMER2)))
    P.burn_word(ctx, HEB, F_HEB, 240, 540, 560, reveal, hb, rtl=True)
    draw_text(ctx, "goh-AYL", F_SERIF_I, 84, "#FBF6EC", 540, 760, ease(seg(t, T_GOEL, T_GOEL + 0.3)))
    fit_text(ctx, "the close relative who steps in", F_SERIF_I, 58, "#E8DCC8", 540, 900, ease(seg(t, T_RELATIVE - 0.3, T_RELATIVE)))
    fit_text(ctx, "to buy back what was lost", F_SERIF, 72, "#E3B04B", 540, 1000, ease(seg(t, T_BUY - 0.3, T_LOST)))
    step = ease(seg(t, T_RELATIVE - 0.2, T_BUY + 0.2))
    Q.person(ctx, 360, 1560, 1.2, hexc("#120C10"), 0.5, 0, 0, 0.05, 0.6)
    Q.person(ctx, lerp(1150, 700, step), 1560, 1.5, hexc("#C9962E"), 0, 0, 0, 0.1 + 0.4 * ease(seg(t, T_BUY, T_LOST)))
    back = ease(seg(t, T_BUY - 0.1, T_LOST + 0.3))
    if back > 0:
        hx = lerp(700, 420, back)
        ctx.save(); ctx.translate(hx, 1300)
        ctx.set_source_rgba(*hexc("#F2D58A"), ); rounded(ctx, -60, -40, 120, 80, 10); ctx.fill()
        ctx.set_source_rgba(*hexc("#7A4E14")); ctx.move_to(-60, -40); ctx.line_to(0, -90); ctx.line_to(60, -40); ctx.close_path(); ctx.fill()
        ctx.restore()


def scene6(ctx, lt):
    """Close: look up, then open his word. End card; loop."""
    t = lt + B6
    up = ease(seg(t, T_LOOK1 - 0.3, T_LOOK1 + 0.2))
    op = ease(seg(t, T_OPEN - 0.3, T_OPEN + 0.2))
    sky(ctx, t, 0.3 + 0.5 * op)
    end = ease(seg(t, T_LOOK2 - 0.4, T_LOOK2))
    Q.person(ctx, 540, 1500, 1.7, hexc("#141C30"), 0, 0, 0, 0.15 + 0.5 * up, 0, 1 - end)
    if op > 0.03:
        scroll(ctx, 540, 960, 620, 300, op, op, 1 - end)
    draw_text(ctx, "so today…", F_SERIF_I, 70, "#FBF6EC", 540, 330, ease(seg(t, T_TODAY - 0.2, T_TODAY + 0.2)) * (1 - end))
    draw_text(ctx, "look up", F_SERIF, 100, "#F2D58A", 540, 460, ease(seg(t, T_LOOK1 - 0.3, T_LOOK1)) * (1 - end))
    draw_text(ctx, "then open his word", F_SERIF_I, 72, "#FBF6EC", 540, 580, ease(seg(t, T_OPEN - 0.3, T_OPEN)) * (1 - end))
    end_card(ctx, t, "PSALM 19", ICON, "Look up.", "Then look in.", T_LOOK2, T_THEN3)
    lp = ease(seg(t, DUR - 0.55, DUR))
    if lp > 0:
        ctx.push_group()
        scene1(ctx, 0.0)
        ctx.pop_group_to_source()
        ctx.paint_with_alpha(lp)


def ICON(c, x, y):
    g = cairo.RadialGradient(x, y - 90, 10, x, y - 90, 140)
    g.add_color_stop_rgba(0, 1, 0.92, 0.6, 1); g.add_color_stop_rgba(1, 1, 0.85, 0.5, 0)
    c.set_source(g); c.arc(x, y - 90, 140, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*hexc("#E3B04B")); c.arc(x, y - 90, 62, 0, 2 * math.pi); c.fill()
    scroll(c, x, y + 100, 340, 130, 1.0, 0.0)

E.scenes = [(B1, B2, scene1), (B2, B3, scene2), (B3, B4, scene3), (B4, B5, scene4), (B5, B6, scene5), (B6, DUR + 1, scene6)]

if __name__ == "__main__":
    if sys.argv[1] == "thumb":
        end_thumbnail("PSALM 19", ICON, "Look up.", "Then look in.", f"{E.dir}/psalm19_thumbnail.png")
    else:
        E.main(sys.argv)
