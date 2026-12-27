#!/usr/bin/env python3
"""Draws the profile README's SVGs (dark + light) into assets/.

Every chart number comes from the committed results of
github.com/bhushankinge/laya-cuda-bench (REPORT.md sections 6.2, 6.3, 6.7, 6.9).
Logo paths in scripts/icons.json are from Simple Icons (CC0).
Run:  python3 scripts/build_assets.py
"""
import json
import math
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / "assets"
SANS = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,'Liberation Mono',monospace"

THEMES = {
    "dark": dict(surface="#0d1117", raised="#151b23", border="#30363d", grid="#21262d",
                 text="#e6edf3", muted="#9198a1", blue="#338ced", orange="#e76624",
                 aqua="#00a888", neutral="#7d8590", accent="#3fb950"),
    "light": dict(surface="#ffffff", raised="#f6f8fa", border="#d0d7de", grid="#eaeef2",
                  text="#1f2328", muted="#59636e", blue="#257de0", orange="#f47230",
                  aqua="#00b894", neutral="#818b98", accent="#1a7f37"),
}
W = 840
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}}"


def esc(s):
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def svg(h, t, body, css="", label=""):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {h}" width="{W}" height="{h}" '
            f'role="img" aria-label="{esc(label)}">\n<style>\n'
            f'.s{{font-family:{SANS}}}.m{{font-family:{MONO}}}\n'
            f'.t{{fill:{t["text"]}}}.d{{fill:{t["muted"]}}}\n{css}\n{REDUCED}\n</style>\n'
            f'<rect x="0.5" y="0.5" width="{W-1}" height="{h-1}" rx="12" fill="{t["surface"]}" stroke="{t["border"]}"/>\n'
            f'{body}\n</svg>\n')


# ---------------------------------------------------------------- hero
PHRASES = ["LLM serving on H100s with vLLM",
           "throughput under p99 latency SLOs",
           "RAG, hybrid retrieval and eval gates",
           "FastAPI · PostgreSQL · React · TypeScript"]


def hero(t):
    h, cw, x0, slot = 300, 8.1, 58, 4
    cycle = slot * len(PHRASES)
    kt = [0, 0.085, 0.215, 0.245]          # type, hold, erase (fractions of the whole cycle)
    parts, cur_v, cur_k = [], [], []
    for i, p in enumerate(PHRASES):
        w = round(len(p) * cw, 1)
        parts.append(
            f'<clipPath id="c{i}"><rect x="{x0}" y="196" width="0" height="26">'
            f'<animate attributeName="width" values="0;{w};{w};0;0" keyTimes="0;{kt[1]};{kt[2]};{kt[3]};1" '
            f'dur="{cycle}s" begin="{i*slot}s" repeatCount="indefinite"/></rect></clipPath>'
            f'<text class="m t" x="{x0}" y="214" font-size="13.5" textLength="{w}" lengthAdjust="spacing" '
            f'clip-path="url(#c{i})">{esc(p)}</text>')
        base = i / len(PHRASES)
        cur_v += [x0, x0 + w, x0 + w, x0]
        cur_k += [round(base + k, 4) for k in kt]
    cur_v.append(x0); cur_k.append(1)
    cursor = (f'<rect class="blink" x="{x0}" y="201" width="7" height="16" fill="{t["accent"]}">'
              f'<animate attributeName="x" values="{";".join(map(str, cur_v))}" '
              f'keyTimes="{";".join(map(str, cur_k))}" dur="{cycle}s" repeatCount="indefinite"/></rect>')

    # right: request pipeline + latency distribution (illustrative shape, not data)
    nodes = [("requests", 500), ("batcher", 612), ("GPU", 724)]
    pipe = ""
    for name, x in nodes:
        pipe += (f'<rect x="{x}" y="46" width="76" height="30" rx="7" fill="{t["raised"]}" stroke="{t["border"]}"/>'
                 f'<text class="m t" x="{x+38}" y="65.5" font-size="11.5" text-anchor="middle">{name}</text>')
    for x in (576, 688):
        pipe += f'<line x1="{x}" y1="61" x2="{x+36}" y2="61" stroke="{t["border"]}" stroke-width="2"/>'
        for k in range(3):
            pipe += (f'<circle r="3" cx="{x}" cy="61" fill="{t["accent"]}"><animate attributeName="cx" from="{x}" to="{x+36}" '
                     f'dur="1.2s" begin="{k*0.4 + (0.2 if x == 688 else 0):.1f}s" repeatCount="indefinite"/></circle>')
    n, bw, pitch, base_y, top = 30, 7, 10, 236, 118
    mu, sig = math.log(8.0), 0.52
    dens = [math.exp(-((math.log(i + 1.5) - mu) ** 2) / (2 * sig * sig)) / (i + 1.5) for i in range(n)]
    mx = max(dens)
    p50, p99 = 7, 24
    bars = ""
    for i, dv in enumerate(dens):
        bh = max(4, dv / mx * (base_y - top))
        col = t["orange"] if i >= p99 else t["blue"]
        bars += (f'<rect class="bar" x="{500+i*pitch}" y="{base_y-bh:.1f}" width="{bw}" height="{bh:.1f}" rx="2" '
                 f'fill="{col}" style="animation-duration:{1.6+(i*7%5)*0.35:.2f}s;animation-delay:-{(i*3%7)*0.3:.1f}s"/>')
    marks = ""
    for lab, i in (("p50", p50), ("p99", p99)):
        x = 500 + i * pitch - 1.5
        marks += (f'<line x1="{x}" y1="104" x2="{x}" y2="{base_y}" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="6 4"/>'
                  f'<text class="m d" x="{x}" y="98" font-size="11" text-anchor="middle">{lab}</text>')
    axis = (f'<line x1="500" y1="{base_y+0.5}" x2="800" y2="{base_y+0.5}" stroke="{t["border"]}"/>'
            f'<text class="m d" x="500" y="258" font-size="11">request latency · illustration</text>'
            f'<text class="m d" x="800" y="258" font-size="11" text-anchor="end">the tail →</text>')

    def chip(x, w, s):
        return (f'<rect x="{x}" y="244" width="{w}" height="26" rx="13" fill="{t["raised"]}" stroke="{t["border"]}"/>'
                f'<text class="m d" x="{x+w/2}" y="261.5" font-size="11.5" text-anchor="middle">{s}</text>')

    body = f'''
<text class="m" x="40" y="60" font-size="12" letter-spacing="2.2" fill="{t["accent"]}">AI ENGINEER · INFERENCE · ML SYSTEMS</text>
<text class="s t" x="38" y="112" font-size="46" font-weight="700" letter-spacing="-1">Bhushan Kinge</text>
<text class="s d" x="40" y="146" font-size="16">I build AI systems end to end: serving, retrieval,</text>
<text class="s d" x="40" y="168" font-size="16">evaluation, and the software around them.</text>
<text class="m" x="40" y="214" font-size="13.5" fill="{t["accent"]}">$</text>
{"".join(parts)}
{cursor}
{chip(40, 104, "AI Engineer")}{chip(154, 216, "M.S. Computer Science · USC")}
{pipe}{marks}{bars}{axis}'''
    css = ('.blink{animation:blink 1s steps(1) infinite}@keyframes blink{50%{opacity:0}}\n'
           '.bar{transform-box:fill-box;transform-origin:50% 100%;animation:pulse 2s ease-in-out infinite alternate}'
           '@keyframes pulse{from{transform:scaleY(.78)}to{transform:scaleY(1)}}')
    return svg(h, t, body, css, "Bhushan Kinge. AI engineer working on inference and ML systems. I build AI systems end to end: "
               "serving, retrieval, evaluation, and the software around them. M.S. Computer Science, USC.")


# ---------------------------------------------------------------- headline numbers
def tiles(t):
    h = 112
    data = [("175", "decisions/s", "on one H100 with p99 ≤ 130 ms", "TensorRT FP16"),
            ("$0.66", "per million", "self-hosted on one workstation", "GPU, inside the same SLO"),
            ("10M", "per day", "replayed on a single card:", "0 errors, p99 111 ms"),
            ("74 / 74", "parity runs", "every backend and precision", "matches the FP32 reference")]
    tw, gap = 186, 16
    x0 = (W - (4 * tw + 3 * gap)) / 2
    body = ""
    for i, (v, u, l1, l2) in enumerate(data):
        x = x0 + i * (tw + gap)
        body += (f'<g class="tile" style="animation-delay:{i*0.12:.2f}s">'
                 f'<text class="s t" x="{x}" y="46" font-size="28" font-weight="700" letter-spacing="-0.5">{esc(v)}'
                 f'<tspan class="s d" font-size="13" font-weight="400" letter-spacing="0" dx="6">{esc(u)}</tspan></text>'
                 f'<text class="s d" x="{x}" y="70" font-size="12">{esc(l1)}</text>'
                 f'<text class="s d" x="{x}" y="87" font-size="12">{esc(l2)}</text></g>')
        if i:
            body += f'<line x1="{x-gap/2}" y1="24" x2="{x-gap/2}" y2="92" stroke="{t["grid"]}"/>'
    css = '.tile{animation:rise .6s ease-out both}@keyframes rise{from{opacity:0;transform:translateY(6px)}}'
    return svg(h, t, body, css, "Headline results: 175 decisions per second on one H100 with p99 under 130 ms; "
               "$0.66 per million decisions self-hosted; 10 million decisions a day replayed on a single card with "
               "zero errors; 74 of 74 parity runs match the FP32 reference.")


# ---------------------------------------------------------------- chart: the knee
# achieved requests/s -> p99 ms, from the open-loop Poisson sweeps (REPORT.md 6.3); 1 request = 3 decisions
SWEEPS = [
    ("RTX PRO 5000 laptop · TensorRT", "blue",
     [(5.0, 45.3), (6.7, 60.6), (9.8, 61.1), (13.9, 113.1), (18.8, 135.3), (27.8, 628.5)], 3, "42/s", (-10, 4.5, "end")),
    ("H100 · eager FP16", "orange",
     [(13.1, 38.8), (15.9, 88.7), (19.6, 95.0), (25.4, 124.0), (31.1, 100.3), (34.9, 135.3), (48.6, 199.6),
      (69.6, 327.7), (97.3, 842.0)], 4, "93/s", (8, 18, "start")),
    ("H100 · TensorRT FP16", "aqua",
     [(34.9, 46.1), (43.7, 52.6), (48.6, 63.7), (58.2, 91.1), (69.6, 135.9), (97.7, 707.0)], 3, "175/s", (8, 18, "start")),
]
LLM = (200, 1060)   # Qwen3.5-35B-A3B-FP8, vLLM guided JSON, H100, concurrency 64 (REPORT.md 6.7)


def knee(t):
    h, L, R, T, B = 420, 66, 790, 112, 356
    xmax, ymin, ymax = 300, 30, 2000

    def X(v): return L + v / xmax * (R - L)
    def Y(v): return B - (math.log10(v) - math.log10(ymin)) / (math.log10(ymax) - math.log10(ymin)) * (B - T)

    g = ""
    for v in (50, 100, 200, 500, 1000, 2000):
        g += (f'<line x1="{L}" y1="{Y(v):.1f}" x2="{R}" y2="{Y(v):.1f}" stroke="{t["grid"]}"/>'
              f'<text class="s d" x="{L-10}" y="{Y(v)+4:.1f}" font-size="12" text-anchor="end">{v:,}</text>')
    for v in range(0, 301, 50):
        g += f'<text class="s d" x="{X(v):.1f}" y="{B+20}" font-size="12" text-anchor="middle">{v}</text>'
    g += (f'<line x1="{L}" y1="{B+0.5}" x2="{R}" y2="{B+0.5}" stroke="{t["border"]}"/>'
          f'<text class="s d" x="{(L+R)/2}" y="{B+44}" font-size="12" text-anchor="middle">achieved decisions per second</text>'
          f'<text class="s d" x="{L-48}" y="{T-12}" font-size="12">p99 latency, ms (log scale)</text>')
    for v, lab in ((130, "SLO: p99 ≤ 130 ms"), (50, "SLO: p99 ≤ 50 ms")):
        g += (f'<line x1="{L}" y1="{Y(v):.1f}" x2="{R}" y2="{Y(v):.1f}" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="6 4"/>'
              f'<text class="s d" x="{R}" y="{Y(v)-6:.1f}" font-size="12" text-anchor="end">{lab}</text>')

    lines, dots, legend = "", "", ""
    lx = L
    for i, (name, col, pts, cap_i, cap, (ox, oy, anchor)) in enumerate(SWEEPS):
        c = t[col]
        xy = [(X(q * 3), Y(p)) for q, p in pts]
        d = "M" + " L".join(f"{x:.1f},{y:.1f}" for x, y in xy)
        lines += (f'<path class="ln" d="{d}" pathLength="1" fill="none" stroke="{c}" stroke-width="2" '
                  f'stroke-linejoin="round" stroke-linecap="round" style="animation-delay:{i*0.25:.2f}s"/>')
        cx, cy = xy[cap_i]
        dots += (f'<g class="pt" style="animation-delay:{1.2+i*0.25:.2f}s">'
                 f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="5" fill="{c}" stroke="{t["surface"]}" stroke-width="2"/>'
                 f'<text class="s t" x="{cx+ox:.1f}" y="{cy+oy:.1f}" font-size="12.5" font-weight="600" text-anchor="{anchor}" paint-order="stroke" stroke="{t["surface"]}" stroke-width="5" stroke-linejoin="round">{cap}</text></g>')
        legend += (f'<line x1="{lx}" y1="78" x2="{lx+18}" y2="78" stroke="{c}" stroke-width="2" stroke-linecap="round"/>'
                   f'<circle cx="{lx+9}" cy="78" r="3.5" fill="{c}"/>'
                   f'<text class="s t" x="{lx+25}" y="82" font-size="12.5">{esc(name)}</text>')
        lx += 25 + len(name) * 6.6 + 22
    legend += (f'<circle cx="{lx+5}" cy="78" r="4.5" fill="{t["neutral"]}"/>'
               f'<text class="s t" x="{lx+16}" y="82" font-size="12.5">35B LLM · vLLM</text>')
    llx, lly = X(LLM[0]), Y(LLM[1])
    dots += (f'<g class="pt" style="animation-delay:2.1s">'
             f'<circle cx="{llx:.1f}" cy="{lly:.1f}" r="5.5" fill="{t["neutral"]}" stroke="{t["surface"]}" stroke-width="2"/>'
             f'<text class="s t" x="{llx-12:.1f}" y="{lly+4:.1f}" font-size="12.5" text-anchor="end">'
             f'same throughput, but p99 ≈ 1.06 s</text></g>')
    body = (f'<text class="s t" x="{L-48}" y="38" font-size="17" font-weight="600">Capacity is where the tail breaks, not where the GPU fills</text>'
            f'<text class="s d" x="{L-48}" y="58" font-size="12.5">Open-loop Poisson load on a dynamic-batching server · 421M-parameter encoder · real document length mix</text>'
            f'{legend}{g}{lines}{dots}')
    css = ('.ln{stroke-dasharray:1;stroke-dashoffset:0;animation:draw 1.5s ease-out both}@keyframes draw{from{stroke-dashoffset:1}}\n'
           '.pt{animation:fade .5s ease-out both}@keyframes fade{from{opacity:0}}')
    return svg(h, t, body, css,
               "Line chart of p99 latency against achieved decisions per second. Largest load that holds p99 under "
               "130 ms: 42 decisions/s on an RTX PRO 5000 laptop with TensorRT, 93 on an H100 with eager FP16, 175 on "
               "the same H100 with TensorRT FP16. Past that point p99 jumps to 600-850 ms within one load step. A 35B "
               "LLM served by vLLM reaches 200 decisions/s but at p99 of about 1.06 seconds.")


# ---------------------------------------------------------------- chart: backends
# decisions/s at batch 64, 400-472 token inputs, median of 3 fresh-process repeats (REPORT.md 6.2)
BACKENDS = ["torch.compile FP16", "TensorRT FP16", "ONNX Runtime CUDA FP16", "eager FP32"]
GPUS = [("RTX PRO 5000 laptop · 24 GB", 72, [103, 97, 51, 27]),
        ("RTX PRO 6000 · 96 GB", 216, [305, 260, 171, 103]),
        ("H100 NVL · 94 GB", 291, [460, 346, 215, 69])]


def backends(t):
    h, lab_w, pw, gap, top, pitch, bar_h = 300, 196, 176, 26, 118, 38, 18
    x_first = 18 + lab_w
    scale = 132 / 1.75                       # px per 1.0x; leaves room for the value label
    body = (f'<text class="s t" x="18" y="38" font-size="17" font-weight="600">The compiler matters as much as the card</text>'
            f'<text class="s d" x="18" y="58" font-size="12.5">Static throughput relative to eager FP16 (= 1.0×) · batch 64 · 400–472-token inputs · median of 3 runs</text>')
    for r, name in enumerate(BACKENDS):
        body += f'<text class="s t" x="18" y="{top + r*pitch + bar_h/2 + 4.5}" font-size="13">{esc(name)}</text>'
    for p, (gpu, base, vals) in enumerate(GPUS):
        x = x_first + p * (pw + gap)
        bottom = top + len(BACKENDS) * pitch - (pitch - bar_h) + 8
        body += f'<text class="s t" x="{x}" y="92" font-size="12.5" font-weight="600">{esc(gpu)}</text>'
        body += f'<line x1="{x+0.5}" y1="{top-8}" x2="{x+0.5}" y2="{bottom}" stroke="{t["border"]}"/>'
        rx = x + scale
        body += (f'<line x1="{rx:.1f}" y1="{top-8}" x2="{rx:.1f}" y2="{bottom}" stroke="{t["muted"]}" stroke-width="1.5" stroke-dasharray="6 4"/>'
                 f'<text class="s d" x="{rx:.1f}" y="{bottom+17}" font-size="11.5" text-anchor="middle">1.0× = {base}/s</text>')
        for r, v in enumerate(vals):
            ratio = v / base
            bw = ratio * scale
            y = top + r * pitch
            body += (f'<path class="bar" style="animation-delay:{(p*4+r)*0.05:.2f}s" fill="{t["blue"]}" '
                     f'd="M{x+1},{y} h{bw-5:.1f} a4,4 0 0 1 4,4 v{bar_h-8} a4,4 0 0 1 -4,4 h-{bw-5:.1f} z"/>'
                     f'<text class="s t" x="{x+1+bw+7:.1f}" y="{y+bar_h/2+4.5}" font-size="12.5" font-weight="600" paint-order="stroke" stroke="{t["surface"]}" stroke-width="5" stroke-linejoin="round">{ratio:.2f}×</text>')
    css = ('.bar{transform-box:fill-box;transform-origin:0 50%;animation:grow .7s ease-out both}'
           '@keyframes grow{from{transform:scaleX(0)}}')
    return svg(h, t, body, css,
               "Bar charts of static throughput relative to eager FP16 on three GPUs. torch.compile FP16: 1.43x, 1.41x, "
               "1.58x. TensorRT FP16: 1.35x, 1.20x, 1.19x. ONNX Runtime CUDA FP16: 0.71x, 0.79x, 0.74x. Eager FP32: "
               "0.38x, 0.48x, 0.24x. Order of GPUs: RTX PRO 5000 laptop, RTX PRO 6000, H100 NVL.")


# ---------------------------------------------------------------- skills board
ICONS = json.loads((Path(__file__).resolve().parent / "icons.json").read_text())
# (label, simple-icons slug or None, colour or (dark, light) or "text")
SKILLS = [
    ("INFERENCE + GPUS", [
        ("vLLM", None, None), ("PyTorch", "pytorch", "#EE4C2C"), ("TensorRT", "nvidia", "#76B900"),
        ("CUDA", "nvidia", "#76B900"), ("ONNX Runtime", "onnx", ("#6BA5FF", "#005CED")), ("KServe", None, None),
        ("FP8 serving", None, None), ("KV + prefix caching", None, None), ("MIG", None, None),
        ("Transformers", "huggingface", ("#FFD21E", "#B88600"))]),
    ("RETRIEVAL + EVALS", [
        ("RAG", None, None), ("hybrid search", None, None), ("reranking", None, None), ("pgvector", None, None),
        ("structured output", None, None), ("golden sets", None, None), ("LLM-as-judge", None, None),
        ("eval gates", None, None)]),
    ("LANGUAGES + FRAMEWORKS", [
        ("Python", "python", ("#FFD43B", "#3776AB")), ("TypeScript", "typescript", ("#4D9BE6", "#3178C6")),
        ("JavaScript", "javascript", ("#F7DF1E", "#B59B00")), ("Go", "go", ("#00ADD8", "#0090B5")),
        ("SQL", None, None), ("FastAPI", "fastapi", "#009688"), ("Celery", "celery", ("#5DB075", "#37814A")),
        ("React", "react", ("#61DAFB", "#0E8FB5")), ("Node.js", "nodedotjs", "#5FA04E"),
        ("Express", "express", "text"), ("Flask", "flask", "text")]),
    ("ML + DATA", [
        ("XGBoost", None, None), ("scikit-learn", "scikitlearn", "#F7931E"), ("TensorFlow", "tensorflow", "#FF6F00"),
        ("Keras", "keras", ("#F0524B", "#D00000")), ("NumPy", "numpy", "#4DABCF"),
        ("pandas", "pandas", ("#E70488", "#150458")), ("Jupyter", "jupyter", "#F37626")]),
    ("INFRASTRUCTURE", [
        ("Linux", "linux", "text"), ("Docker", "docker", "#2496ED"), ("Kubernetes", "kubernetes", ("#5B8DEF", "#326CE5")),
        ("GitHub Actions", "githubactions", "#2088FF"), ("PostgreSQL", "postgresql", ("#6C8EEF", "#4169E1")),
        ("Redis", "redis", "#FF4438"), ("MongoDB", "mongodb", "#47A248"), ("MinIO", "minio", ("#E0526C", "#C72E49")),
        ("nginx", "nginx", "#009639"), ("Proxmox", "proxmox", "#E57000"), ("AWS", None, None),
        ("Bash", "gnubash", "#4EAA25")]),
]


def toolbox(t):
    mode = "dark" if t is THEMES["dark"] else "light"
    x_lab, x0, x1 = 18, 214, W - 18
    ch, gap, cw = 30, 8, 7.2
    y, body, n = 20, "", 0
    for gi, (group, items) in enumerate(SKILLS):
        if gi:
            body += f'<line x1="18" y1="{y-10}" x2="{W-18}" y2="{y-10}" stroke="{t["grid"]}"/>'
        body += (f'<text class="m d" x="{x_lab}" y="{y+ch/2+4}" font-size="11" letter-spacing="1.1">{esc(group)}</text>')
        x = x0
        for label, slug, col in items:
            tw = round(len(label) * cw, 1)
            w = (10 + 14 + 7 + tw + 11) if slug else (12 + tw + 12)
            if x + w > x1:
                x, y = x0, y + ch + gap
            tx = x + 31 if slug else x + 12
            if isinstance(col, tuple):
                col = col[0] if mode == "dark" else col[1]
            if col == "text":
                col = t["text"]
            if slug:
                mark = f'<path transform="translate({x+10},{y+8}) scale({14/24:.4f})" fill="{col}" d="{ICONS[slug]}"/>'
            else:
                mark = ""
            body += (f'<g class="chip" style="animation-delay:{n*0.025:.3f}s">'
                     f'<rect x="{x}" y="{y}" width="{w:.1f}" height="{ch}" rx="8" fill="{t["raised"]}" stroke="{t["border"]}"/>'
                     f'{mark}<text class="m t" x="{tx}" y="{y+ch/2+4.2}" font-size="12" textLength="{tw}" '
                     f'lengthAdjust="spacing">{esc(label)}</text></g>')
            x += w + gap
            n += 1
        y += ch + 20
    css = '.chip{animation:pop .45s ease-out both}@keyframes pop{from{opacity:0;transform:translateY(4px)}}'
    alt = "Skills. " + " ".join(f"{g.title()}: {', '.join(i[0] for i in items)}." for g, items in SKILLS)
    return svg(y, t, body, css, alt)


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for name, fn in (("hero", hero), ("numbers", tiles), ("knee", knee), ("backends", backends), ("toolbox", toolbox)):
        for mode, theme in THEMES.items():
            (OUT / f"{name}-{mode}.svg").write_text(fn(theme), encoding="utf-8")
            print("wrote", f"assets/{name}-{mode}.svg")
