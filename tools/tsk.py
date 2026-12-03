"""Tiny slide DSL -> Tesseract action batches."""
import json, os, subprocess, sys
T = os.path.expanduser("~/Library/Application Support/Tesseract/bin/tsrct")
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FONTS = {"R": ("Pretendard", "Regular", "Regular"), "S": ("Pretendard SemiBold", "Regular", "SemiBold"),
         "B": ("Pretendard", "Bold", "Bold"), "X": ("Pretendard ExtraBold", "Regular", "ExtraBold")}
W, H = 1920, 1080

def hexc(h, a=1.0):
    h = h.lstrip("#"); return [int(h[i:i+2], 16)/255 for i in (0, 2, 4)] + [a]

# palette
INK = "#222222"; SUB = "#5E5E5E"; MUTE = "#8A8A8A"; RAUSCH = "#E0144C"; DEEP = "#B0103F"
BG = "#FFFFFF"; LINE = "#E6E6E6"; TINT = "#FFF0F3"; CARD = "#F7F7F7"; GREEN = "#1F8A5B"

_ADV = {}
def _adv(wt):
    if wt not in _ADV:
        from fontTools.ttLib import TTFont
        f = TTFont(os.path.join(ROOT, "fonts", f"Pretendard-{FONTS[wt][2]}.otf"))
        cm = f.getBestCmap(); hm = f["hmtx"]; u = f["head"].unitsPerEm
        _ADV[wt] = (cm, hm, u)
    return _ADV[wt]
def measure(s, size, wt):
    cm, hm, u = _adv(wt)
    return sum(hm[cm[ord(c)]][0] if ord(c) in cm else u for c in s) / u * size
def keepall(s, w, size, wt):
    """Korean keep-all wrapping: break only at spaces, using real glyph advances."""
    out = []
    for para in s.split("\n"):
        line = ""
        for word in para.split(" "):
            cand = word if not line else line + " " + word
            if line and measure(cand, size, wt) > w * 0.97: out.append(line); line = word
            else: line = cand
        out.append(line)
    return "\n".join(out)

class Slide:
    def __init__(self, name, bg=BG):
        self.name = name; self.acts = []; self.n = 0; self.bg = bg
        self.rect(0, 0, W, H, bg, name="Background")
    def _id(self):
        self.n += 1; return self.n
    def _tf(self, x, y):
        return {"anchorPoint": [0, 0], "position": [x, y], "scale": [100, 100], "rotation": 0, "opacity": 100}
    def rect(self, x, y, w, h, fill, r=0, stroke=None, sw=2, name=None, alpha=1.0):
        rect = {"size": [w, h], "roundness": r}
        if fill: rect["fillColor"] = hexc(fill, alpha)
        else: rect["fillEnabled"] = False; rect["fillColor"] = [0, 0, 0, 0]
        if stroke: rect.update(strokeEnabled=True, strokeColor=hexc(stroke), strokeWidth=sw)
        self.acts.append({"type": "createFxRectLayer", "compositionId": "main", "layerId": self._id(),
                          "name": name or f"Rect {self.n}", "activeRange": {"start": 0, "duration": 3000},
                          "transform": self._tf(x, y), "rect": rect, "insertIndex": {"type": "prepend"}})
    def text(self, x, y, w, s, size, wt="R", color=INK, align="left", h=None, lead=None, name=None, track=0):
        fam, sty, _ = FONTS[wt]
        s = keepall(s, w, size, wt)
        lines = s.count("\n") + 1
        lead = lead or round(size * 1.4)
        h = h or lead * lines + size
        doc = {"text": s, "fontFamily": fam, "fontStyle": sty, "fontSize": size, "fillColor": hexc(color),
               "strokeWidth": 0, "justification": align, "boxText": True, "boxPosition": [0, 0],
               "boxSize": [w, h], "leading": lead, "verticalAlign": "top", "tracking": track,
               "boxFirstBaseline": round(size * 0.95 + (lead - size) / 2)}
        self.acts.append({"type": "createFxTextLayer", "compositionId": "main", "layerId": self._id(),
                          "name": name or s.split("\n")[0][:30], "activeRange": {"start": 0, "duration": 3000},
                          "transform": self._tf(x, y), "sourceText": doc, "animators": [],
                          "insertIndex": {"type": "prepend"}})
        return lines
    # common chrome
    def header(self, title, kicker=None, page=None, dark=False):
        y = 92
        if kicker:
            self.text(120, 88, 1600, kicker, 26, "S", RAUSCH if not dark else "#FF5A7E"); y = 132
        self.text(120, y, 1680, title, 60, "B", "#FFFFFF" if dark else INK, lead=78)
        if page is not None:
            self.text(1600, 1012, 200, f"{page:02d}", 22, "S", MUTE, align="right")
            self.text(120, 1012, 900, "Airbnb Connect 2026 · 정리본", 22, "R", MUTE)
    def source(self, s, dark=False):
        self.text(120, 958, 1680, s, 21, "R", "#9A9AAE" if dark else MUTE, lead=30)

def build(slide, outdir):
    os.makedirs(outdir, exist_ok=True)
    proj = os.path.join(outdir, slide.name + ".tsrct")
    work = os.path.join(ROOT, ".tesseract-work")
    os.makedirs(work, exist_ok=True)
    if os.path.exists(proj): os.remove(proj)
    run = lambda *a: subprocess.run([T, *a], check=True, capture_output=True, text=True)
    run("project", "create", "--project", proj)
    lay = os.path.join(work, slide.name + ".layout.json")
    run("project", "checkout", "--project", proj, "--output", lay)
    d = json.load(open(lay)); d["dimensions"] = {"width": W, "height": H}
    json.dump(d, open(lay, "w")); run("project", "commit", "--project", proj, "--file", lay)
    for k in ("Regular", "SemiBold", "Bold", "ExtraBold"):
        run("project", "import-font", "--project", proj, "--file", os.path.join(ROOT, "fonts", f"Pretendard-{k}.otf"))
    for a in slide.extra_assets if hasattr(slide, "extra_assets") else []:
        run("project", "import-asset", "--project", proj, "--file", a[1], "--asset-id", a[0], "--kind", "image")
    acts = os.path.join(work, slide.name + ".actions.json")
    json.dump(slide.acts, open(acts, "w"), ensure_ascii=False)
    r = subprocess.run([T, "project", "apply", "--project", proj, "--actions", acts], capture_output=True, text=True)
    if r.returncode: print(r.stdout[-3000:], r.stderr[-3000:]); raise SystemExit(1)
    png = os.path.join(ROOT, "docs", "slides", slide.name + ".png")
    os.makedirs(os.path.dirname(png), exist_ok=True)
    run("preview", "--project", proj, "--time", "1", "--output", png)
    return png

# ---- images: pre-sized with ffmpeg, added through document JSON ----
def _image(self, x, y, w, h, path, r=20, name=None, fit="cover"):
    if not hasattr(self, "imgs"): self.imgs = []
    self.imgs.append((x, y, w, h, path, r, name or os.path.basename(path), fit))
Slide.image = _image

def _place_images(slide, proj, work):
    if not getattr(slide, "imgs", None): return
    run = lambda *a: subprocess.run([T, *a], check=True, capture_output=True, text=True)
    for i, (x, y, w, h, path, r, nm, fit) in enumerate(slide.imgs):
        out = os.path.join(work, f"{slide.name}-img{i}.jpg")
        if fit == "pad":
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-vf",
                f"scale={w-40}:{h-40}:force_original_aspect_ratio=decrease,pad={w}:{h}:(ow-iw)/2:(oh-ih)/2:color=white", "-q:v", "2", out], check=True)
        elif fit == "contain":
            fc = (f"[0]split[a][b];[a]scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h},boxblur=30:2,eq=brightness=-0.05[bg];"
                  f"[b]scale={w}:{h}:force_original_aspect_ratio=decrease[fg];[bg][fg]overlay=(W-w)/2:(H-h)/2")
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-filter_complex", fc, "-q:v", "2", out], check=True)
        else:
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", path, "-vf",
                        f"scale={w}:{h}:force_original_aspect_ratio=increase,crop={w}:{h}", "-q:v", "2", out], check=True)
        run("project", "import-asset", "--project", proj, "--file", out, "--asset-id", f"img{i}", "--kind", "image")
    lay = os.path.join(work, slide.name + ".layout.json")
    run("project", "checkout", "--project", proj, "--output", lay)
    d = json.load(open(lay)); L = d["composition"]["layers"]
    nid = max(l["id"] for l in L) + 1
    for i, (x, y, w, h, path, r, nm, fit) in enumerate(slide.imgs):
        L.insert(0, {"type": "Image", "id": nid + i, "name": nm, "blendMode": "normal",
                     "activeRange": {"start": 0, "duration": 3000}, "cornerRadius": round(r / (min(w, h) / 2), 4),
                     "transform": {"anchorPoint": [0, 0], "position": [x, y], "scale": [100, 100], "rotation": 0, "opacity": 100},
                     "source": {"assetId": f"img{i}", "fit": "stretch"}})
    json.dump(d, open(lay, "w")); run("project", "commit", "--project", proj, "--file", lay)

_orig_build = build
def build(slide, outdir):
    os.makedirs(outdir, exist_ok=True)
    proj = os.path.join(outdir, slide.name + ".tsrct"); work = os.path.join(ROOT, ".tesseract-work")
    if os.path.exists(proj): os.remove(proj)
    run = lambda *a: subprocess.run([T, *a], check=True, capture_output=True, text=True)
    run("project", "create", "--project", proj)
    lay = os.path.join(work, slide.name + ".layout.json")
    run("project", "checkout", "--project", proj, "--output", lay)
    d = json.load(open(lay)); d["dimensions"] = {"width": W, "height": H}
    json.dump(d, open(lay, "w")); run("project", "commit", "--project", proj, "--file", lay)
    for k in ("Regular", "SemiBold", "Bold", "ExtraBold"):
        run("project", "import-font", "--project", proj, "--file", os.path.join(ROOT, "fonts", f"Pretendard-{k}.otf"))
    acts = os.path.join(work, slide.name + ".actions.json")
    json.dump(slide.acts, open(acts, "w"), ensure_ascii=False)
    r = subprocess.run([T, "project", "apply", "--project", proj, "--actions", acts], capture_output=True, text=True)
    if r.returncode: print(r.stdout[-3000:], r.stderr[-3000:]); raise SystemExit(1)
    _place_images(slide, proj, work)
    png = os.path.join(ROOT, "docs", "slides", slide.name + ".png")
    os.makedirs(os.path.dirname(png), exist_ok=True)
    run("preview", "--project", proj, "--time", "1", "--output", png)
    return png
