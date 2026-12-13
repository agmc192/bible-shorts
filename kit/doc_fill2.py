"""Fill Script Library tabs: per episode, any of STATUS, POST DATE, VOICEOVER plus copy/video/thumbnail from copy.json.
Usage: doc_fill2.py <read_doc json> <plan.json>  plan = [{ep, tab, fields:{LABEL:text}, copy:bool}]"""
import json, sys
d = json.load(open(sys.argv[1]))["content"]; plan = json.load(open(sys.argv[2]))
def walk(tabs):
    for t in tabs:
        yield t; yield from walk(t.get("childTabs", []))
tabs = {t["tabProperties"]["tabId"]: t for t in walk(d["tabs"])}
u16 = lambda s: len(s.encode("utf-16-le")) // 2
reqs = []
for p in plan:
    ep, tid = p["ep"], p["tab"]
    cells = []
    for el in tabs[tid]["documentTab"]["body"]["content"]:
        if "table" in el:
            for r in el["table"]["tableRows"]:
                c = r["tableCells"][0]
                txt = "".join(pe.get("textRun", {}).get("content", "") for q in c["content"] if "paragraph" in q for pe in q["paragraph"]["elements"])
                cells.append((c["content"][0]["startIndex"], c["content"][-1]["endIndex"], txt.strip()))
            break
    lab = {cells[i][2]: i + 1 for i in range(0, len(cells), 2)}
    edits = dict(p.get("fields", {}))
    if p.get("copy"):
        cp = json.load(open(f"/home/claude/psalm{ep}/copy.json"))
        N = "".join(ch for ch in ep if ch.isdigit()).zfill(3) + "".join(ch for ch in ep if ch.isalpha())
        base = f"https://github.com/agmc192/bible-shorts/blob/main/episodes/psalm-{N}/"
        edits.update({"YOUTUBE TITLE": cp["youtube_title"], "YOUTUBE DESCRIPTION": cp["youtube_description"],
                      "INSTAGRAM CAPTION": cp["instagram_caption"], "TIKTOK CAPTION": cp["tiktok_caption"],
                      "VIDEO": f"YouTube: {base}psalm{ep}_youtube.mp4\nInstagram: {base}psalm{ep}_instagram.mp4\nTikTok: {base}psalm{ep}_tiktok.mp4",
                      "THUMBNAIL": f"{base}psalm{ep}_thumbnail.png"})
    items = sorted(((cells[lab[k]], k, v) for k, v in edits.items()), key=lambda x: -x[0][0])
    for (s, e, old), k, txt in items:
        if e - 1 > s:
            reqs.append({"deleteContentRange": {"range": {"startIndex": s, "endIndex": e - 1, "tabId": tid}}})
        reqs.append({"insertText": {"location": {"index": s, "tabId": tid}, "text": txt}})
        reqs.append({"updateTextStyle": {"range": {"startIndex": s, "endIndex": s + u16(txt), "tabId": tid}, "textStyle": {"bold": False, "link": None}, "fields": "bold,link"}})
        if k in ("VIDEO", "THUMBNAIL"):
            off = 0
            for line in txt.split("\n"):
                url = line.split(": ", 1)[-1]
                st = s + off + u16(line) - u16(url)
                reqs.append({"updateTextStyle": {"range": {"startIndex": st, "endIndex": st + u16(url), "tabId": tid}, "textStyle": {"link": {"url": url}}, "fields": "link"}})
                off += u16(line) + 1
json.dump({"rev": d["revisionId"], "requests": reqs}, open("/tmp/docreq.json", "w"), ensure_ascii=False)
print(len(reqs))
