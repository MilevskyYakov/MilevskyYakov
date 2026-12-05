"""Generates neon SVG assets for the GitHub profile README.

Run: python3 build.py  -> writes assets/*.svg
Palette "Night City": acid yellow + cyan + red on near-black.
"""
from pathlib import Path
from textwrap import wrap
from xml.sax.saxutils import escape

OUT = Path(__file__).parent / "assets"

C = {
    "bg": "#0d0b03",
    "card": "#16130a",
    "tx": "#fff9d6",
    "mut": "#a39a5c",
    "y": "#fcee0a",
    "c": "#00f0ff",
    "r": "#ff003c",
}
FONT = "'JetBrains Mono','Fira Code',ui-monospace,SFMono-Regular,Menlo,Consolas,'DejaVu Sans Mono',monospace"
CHAR = 0.6  # monospace advance per font-size unit


def defs(w: int, h: int) -> str:
    return f"""<defs>
  <filter id="glow" x="-20%" y="-50%" width="140%" height="200%">
    <feGaussianBlur stdDeviation="3" result="b1"/><feGaussianBlur stdDeviation="8" result="b2"/>
    <feMerge><feMergeNode in="b2"/><feMergeNode in="b1"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <filter id="soft" x="-10%" y="-10%" width="120%" height="120%">
    <feGaussianBlur stdDeviation="2" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge>
  </filter>
  <pattern id="grid" width="24" height="24" patternUnits="userSpaceOnUse">
    <path d="M24 0H0V24" fill="none" stroke="{C['y']}" stroke-opacity=".07"/>
  </pattern>
  <pattern id="scan" width="4" height="3" patternUnits="userSpaceOnUse">
    <rect width="4" height="1" y="2" fill="#000" fill-opacity=".28"/>
  </pattern>
  <radialGradient id="g1" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate(0 0) scale({w*0.7} {h*1.2})">
    <stop stop-color="{C['y']}" stop-opacity=".16"/><stop offset="1" stop-color="{C['y']}" stop-opacity="0"/>
  </radialGradient>
  <radialGradient id="g2" cx="0" cy="0" r="1" gradientUnits="userSpaceOnUse" gradientTransform="translate({w} {h}) scale({w*0.6} {h*1.1})">
    <stop stop-color="{C['c']}" stop-opacity=".14"/><stop offset="1" stop-color="{C['c']}" stop-opacity="0"/>
  </radialGradient>
  <linearGradient id="bar" x1="0" x2="1"><stop stop-color="{C['y']}"/><stop offset=".5" stop-color="{C['c']}"/><stop offset="1" stop-color="{C['r']}"/></linearGradient>
</defs>"""


def frame(w: int, h: int, body: str, border: str = C["y"]) -> str:
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">
{defs(w, h)}
<rect width="{w}" height="{h}" rx="14" fill="{C['bg']}"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#grid)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#g1)"/>
<rect width="{w}" height="{h}" rx="14" fill="url(#g2)"/>
{body}
<rect width="{w}" height="{h}" rx="14" fill="url(#scan)"/>
<rect x=".5" y=".5" width="{w-1}" height="{h-1}" rx="13.5" fill="none" stroke="{border}" stroke-opacity=".55" filter="url(#soft)"/>
</svg>
"""


def write(name: str, svg: str) -> None:
    (OUT / name).write_text(svg, encoding="utf-8")


# ---------- header ----------
def header(lines: list[str], sub: str, name: str) -> str:
    w, h = 900, 230
    fs, x0, y0 = 54, 40, 100
    glitch = (
        '<animate attributeName="x" dur="4s" repeatCount="indefinite" '
        'keyTimes="0;0.86;0.88;0.9;0.92;0.94;1" values="{a};{a};{b};{a};{c};{a};{a}"/>'
    )
    title = escape("Yakov Milevsky")
    layers = (
        f'<text x="{x0+40-3}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["r"]}" opacity=".85">{title}'
        + glitch.format(a=x0 + 37, b=x0 + 29, c=x0 + 41) + "</text>"
        f'<text x="{x0+40+3}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["c"]}" opacity=".85">{title}'
        + glitch.format(a=x0 + 43, b=x0 + 51, c=x0 + 39) + "</text>"
        f'<text x="{x0+40}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["y"]}" filter="url(#glow)">{title}</text>'
    )
    prompt = f'<text x="{x0}" y="{y0}" font-size="{fs}" font-weight="800" fill="{C["c"]}" filter="url(#glow)">&gt;</text>'
    name_end = x0 + 40 + len("Yakov Milevsky") * fs * CHAR + 8
    cursor = (
        f'<rect x="{name_end:.0f}" y="{y0-fs*0.78:.0f}" width="{fs*0.5:.0f}" height="{fs*0.86:.0f}" fill="{C["r"]}" filter="url(#glow)">'
        '<animate attributeName="opacity" values="1;0;1" dur="1s" calcMode="discrete" repeatCount="indefinite"/></rect>'
    )

    # typing lines, cycled
    tfs, ty = 22, 152
    per = 3.6
    total = per * len(lines)
    typing = []
    for i, line in enumerate(lines):
        full = len("// " + line) * tfs * CHAR + 4
        start, end = i * per / total, (i + 1) * per / total
        typed = start + 1.4 / total
        hold = end - 0.4 / total
        kt = f"0;{start:.4f};{typed:.4f};{hold:.4f};{end:.4f};1"
        typing.append(f"""<clipPath id="t{i}"><rect x="{x0}" y="{ty-tfs}" height="{tfs+8}" width="0">
  <animate attributeName="width" dur="{total}s" repeatCount="indefinite" keyTimes="{kt}" values="0;0;{full:.0f};{full:.0f};0;0"/></rect></clipPath>
<g clip-path="url(#t{i})"><text x="{x0}" y="{ty}" font-size="{tfs}" fill="{C['mut']}">//<tspan fill="{C['y']}" filter="url(#soft)"> {escape(line)}</tspan></text></g>""")

    subline = f'<text x="{x0}" y="{ty+40}" font-size="15" fill="{C["mut"]}">{escape(sub)}</text>'
    bar = f'<rect x="{x0}" y="{h-18}" width="{w-2*x0}" height="3" rx="1.5" fill="url(#bar)" filter="url(#glow)"/>'
    return frame(w, h, prompt + layers + cursor + "".join(typing) + subline + bar)


# ---------- about (code card) ----------
def about(fields: list[tuple[str, str]], comment: str, filename: str) -> str:
    w, fs, lh = 900, 17, 30
    h = 92 + lh * (len(fields) + 2) + 10
    x = 40
    rows = [
        f'<text x="{x}" y="{96}" font-size="{fs}" fill="{C["tx"]}"><tspan fill="{C["c"]}" filter="url(#soft)">const</tspan> yakov = {{</text>'
    ]
    pad = max(len(k) for k, _ in fields)
    for i, (k, v) in enumerate(fields):
        y = 96 + lh * (i + 1)
        rows.append(
            f'<text x="{x+34}" y="{y}" font-size="{fs}" xml:space="preserve" fill="{C["tx"]}">'
            f'{escape(k)}:{" " * (pad - len(k) + 1)}{v},</text>'
        )
    y = 96 + lh * (len(fields) + 1)
    rows.append(
        f'<text x="{x}" y="{y}" font-size="{fs}" fill="{C["tx"]}">}}; <tspan fill="{C["mut"]}">// {escape(comment)}</tspan></text>'
    )
    bar = (
        f'<rect x="1" y="1" width="{w-2}" height="44" rx="13" fill="{C["card"]}"/>'
        f'<rect x="1" y="44" width="{w-2}" height="1" fill="{C["c"]}" opacity=".35"/>'
        + "".join(
            f'<circle cx="{30+i*22}" cy="23" r="6" fill="{col}" filter="url(#soft)"/>'
            for i, col in enumerate([C["r"], C["y"], C["c"]])
        )
        + f'<text x="{w/2}" y="28" font-size="14" text-anchor="middle" fill="{C["mut"]}">{escape(filename)}</text>'
    )
    return frame(w, h, bar + "".join(rows), border=C["c"])


def s(v: str) -> str:
    return f'<tspan fill="{C["y"]}">"{escape(v)}"</tspan>'


def arr(items: list[str]) -> str:
    return "[" + ", ".join(s(i) for i in items) + "]"


# ---------- project card ----------
def card(title: str, status: str, desc: str, tech: str, link: str, accent: str) -> str:
    w, h = 440, 200
    lines = wrap(desc, 44)[:4]
    body = [
        f'<rect x="24" y="24" width="4" height="30" fill="{accent}" filter="url(#glow)"/>',
        f'<text x="40" y="48" font-size="24" font-weight="800" fill="{accent}" filter="url(#glow)">{escape(title)}</text>',
    ]
    sw = len(status) * 11 * CHAR + 18
    body.append(
        f'<rect x="{w-24-sw:.0f}" y="28" width="{sw:.0f}" height="22" rx="4" fill="none" stroke="{accent}" filter="url(#soft)"/>'
        f'<text x="{w-24-sw/2:.0f}" y="43" font-size="11" font-weight="700" text-anchor="middle" fill="{accent}">{escape(status)}</text>'
    )
    for i, ln in enumerate(lines):
        body.append(f'<text x="24" y="{84+i*20}" font-size="13" fill="{C["tx"]}">{escape(ln)}</text>')
    body.append(f'<text x="24" y="{h-40}" font-size="12" fill="{C["c"]}">{escape(tech)}</text>')
    body.append(f'<text x="24" y="{h-18}" font-size="12" fill="{C["mut"]}">↗ {escape(link)}</text>')
    return frame(w, h, "".join(body), border=accent)


# ---------- compact case card ----------
def case_card(title: str, tag: str, desc: str, result: str, accent: str) -> str:
    w, h = 290, 176
    tw = len(tag) * 10 * CHAR + 14
    body = [
        f'<rect x="18" y="16" width="{tw:.0f}" height="18" rx="3" fill="{accent}" fill-opacity=".12" stroke="{accent}" stroke-opacity=".8"/>'
        f'<text x="{18+tw/2:.0f}" y="29" font-size="10" font-weight="700" text-anchor="middle" fill="{accent}">{escape(tag)}</text>',
        f'<text x="18" y="60" font-size="16" font-weight="800" fill="{accent}" filter="url(#glow)">{escape(title)}</text>',
    ]
    for i, ln in enumerate(wrap(desc, 36)[:4]):
        body.append(f'<text x="18" y="{84+i*17}" font-size="11.5" fill="{C["tx"]}">{escape(ln)}</text>')
    body.append(f'<text x="18" y="{h-14}" font-size="11" font-weight="700" fill="{C["c"]}">→ {escape(result)}</text>')
    return frame(w, h, "".join(body), border=accent)


# ---------- section title ----------
def section(label: str) -> str:
    w, h = 900, 56
    tw = len(label) * 20 * CHAR
    body = (
        f'<text x="20" y="36" font-size="20" font-weight="800" fill="{C["y"]}" filter="url(#glow)">'
        f'<tspan fill="{C["c"]}">&gt;_ </tspan>{escape(label)}</text>'
        f'<rect x="{20+tw+60:.0f}" y="28" width="{w-tw-100:.0f}" height="2" fill="url(#bar)" opacity=".8" filter="url(#soft)"/>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">{defs(w, h)}{body}</svg>\n"""


# ---------- stack ----------
def stack(groups: list[tuple[str, list[str]]]) -> str:
    w, fs = 900, 14
    cols = [C["y"], C["c"], C["r"]]
    out, y = [], 46
    for gi, (label, items) in enumerate(groups):
        col = cols[gi % 3]
        out.append(f'<text x="30" y="{y}" font-size="13" fill="{C["mut"]}">// {escape(label)}</text>')
        x, y = 30, y + 16
        for it in items:
            bw = len(it) * fs * CHAR + 26
            if x + bw > w - 30:
                x, y = 30, y + 42
            out.append(
                f'<rect x="{x:.0f}" y="{y}" width="{bw:.0f}" height="30" rx="5" fill="{col}" fill-opacity=".08" stroke="{col}" filter="url(#soft)"/>'
                f'<text x="{x+bw/2:.0f}" y="{y+20}" font-size="{fs}" font-weight="700" text-anchor="middle" fill="{col}">{escape(it)}</text>'
            )
            x += bw + 10
        y += 72
    h = y - 20
    return frame(w, h, "".join(out))


# ---------- toggle button ----------
def button(text: str) -> str:
    w, h = 300, 44
    body = (
        f'<rect x="1" y="1" width="{w-2}" height="{h-2}" rx="8" fill="{C["r"]}" fill-opacity=".1" stroke="{C["r"]}" filter="url(#soft)"/>'
        f'<text x="{w/2}" y="28" font-size="15" font-weight="800" text-anchor="middle" fill="{C["r"]}" filter="url(#glow)">{escape(text)}</text>'
    )
    return f"""<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="{FONT}">{defs(w, h)}{body}</svg>\n"""


from cases_data import CLIENT, PRODUCTS as CASE_PRODUCTS

ACCENTS = [C["y"], C["c"], C["r"]]

PROJECTS = {
    "en": [
        ("Tasca", "LIVE", "Tasks for you and your team inside Telegram: Mini App plus an MCP interface for AI agents. Partners use it regularly.", "TypeScript · PostgreSQL · MCP", "tasca.kairos-ai.ru", C["y"]),
        ("Mnema", "RELEASED", "Local-first macOS transcription: speech recognition, speaker diarization, summaries and exports. Signed Tauri updates.", "Python · Tauri · ASR", "github.com/MilevskyYakov/Mnema", C["c"]),
        ("Boby", "IN DEV", "Finance workflows: multi-currency and onboarding. Tasks are delegated to AI agents and validated on staging.", "AI agents · staging QA", "finbean.ru", C["r"]),
        ("AI for business", "7 CASES", "7 AI implementations at kAIros: sales, support, legal, call analytics, RAG agents. All cases below.", "RAG · LLM agents · automation", "kairos-ai.ru", C["y"]),
    ],
    "ru": [
        ("Tasca", "В ПРОДЕ", "Задачи для себя и команды прямо в Telegram: Mini App и MCP-интерфейс для AI-агентов. Партнёры пользуются регулярно.", "TypeScript · PostgreSQL · MCP", "tasca.kairos-ai.ru", C["y"]),
        ("Mnema", "РЕЛИЗ", "Локальная транскрибация для macOS: распознавание речи, разметка спикеров, саммари и экспорт. Подписанные обновления.", "Python · Tauri · ASR", "github.com/MilevskyYakov/Mnema", C["c"]),
        ("Boby", "В РАБОТЕ", "Финансовые процессы: мультивалютность и онбординг. Задачи делегирую AI-агентам и проверяю на тестовом стенде.", "AI-агенты · тестовый стенд", "finbean.ru", C["r"]),
        ("AI для бизнеса", "7 КЕЙСОВ", "7 AI-внедрений в kAIros: продажи, поддержка, юристы, аналитика звонков, RAG-агенты. Все кейсы ниже.", "RAG · LLM-агенты · автоматизация", "kairos-ai.ru", C["y"]),
    ],
}


def main() -> None:
    OUT.mkdir(exist_ok=True)
    write("header.svg", header(
        ["AI Product Builder", "idea → prod with AI agents", "co-founder @ kAIros"],
        "Da Nang, Vietnam · UTC+7 · open to remote", "en"))
    write("about-en.svg", about([
        ("role", s("AI Product Builder")),
        ("company", s("co-founder @ kAIros")),
        ("builds", arr(["AI agents", "Telegram apps", "desktop tools"])),
        ("workflow", arr(["Claude Code", "Codex", "Hermes", "MCP"])),
        ("shipped", s("7 AI implementations for business")),
        ("location", s("Da Nang, Vietnam · remote")),
    ], "idea → prod", "yakov.ts"))
    write("about-ru.svg", about([
        ("role", s("AI Product Builder")),
        ("company", s("сооснователь kAIros")),
        ("builds", arr(["AI-агенты", "Telegram-приложения", "десктоп"])),
        ("workflow", arr(["Claude Code", "Codex", "Hermes", "MCP"])),
        ("shipped", s("7 AI-внедрений для бизнеса")),
        ("location", s("Дананг, Вьетнам · удалённо")),
    ], "от идеи до продакшена", "yakov.ts"))
    for lang, items in PROJECTS.items():
        for i, p in enumerate(items, 1):
            write(f"project-{i}-{lang}.svg", card(*p))
    write("sec-projects-en.svg", section("PROJECTS"))
    write("sec-projects-ru.svg", section("ПРОЕКТЫ"))
    for group, prefix in ((CLIENT, "case"), (CASE_PRODUCTS, "prod")):
        for i, (slug, _, langs) in enumerate(group):
            for lang, data in langs.items():
                write(f"{prefix}-{slug}-{lang}.svg", case_card(*data, ACCENTS[i % 3]))
    write("sec-cases-en.svg", section("CLIENT CASES"))
    write("sec-cases-ru.svg", section("КЕЙСЫ КЛИЕНТОВ"))
    write("sec-products-en.svg", section("PRODUCTS & TOOLS"))
    write("sec-products-ru.svg", section("ПРОДУКТЫ И ИНСТРУМЕНТЫ"))
    write("sec-stack.svg", section("STACK"))
    write("sec-stats.svg", section("ACTIVITY"))
    write("btn-ru.svg", button("[ RU ] Читать по-русски ▾"))
    write("stack.svg", stack([
        ("languages & runtime", ["Python", "TypeScript", "Node.js", "Tauri", "PostgreSQL", "Docker"]),
        ("ai workflow", ["Claude Code", "Codex", "Hermes", "MCP", "RAG", "Playwright"]),
        ("product", ["Telegram Mini Apps", "MVP", "User flows", "Acceptance criteria"]),
    ]))


if __name__ == "__main__":
    main()
