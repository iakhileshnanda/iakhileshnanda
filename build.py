"""Draw the two pictures on the profile page, each for GitHub's light and dark theme.

Usage, from the ektara folder: uv run python ../github-profile/build.py
The trace is lead I of a real ECG bundled with Ektara (PTB-XL 1.0.3, CC BY 4.0).
"""

from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
THEMES = {
    "light": dict(bg="#ECEADD", ink="#1b1714", dim="#6b635a", line="#cdc8b6", hot="#8a0f12"),
    "dark": dict(bg="#15110f", ink="#ECEADD", dim="#a79d90", line="#3a322d", hot="#e5484d"),
}
MONO = "ui-monospace,SFMono-Regular,Menlo,Consolas,monospace"
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"
SCORES = [(12, 0.935), (6, 0.901), (4, 0.923), (3, 0.922), (2, 0.901), (1, 0.836)]


def hero(c: dict, trace: np.ndarray) -> str:
    xs = np.linspace(0, 840, len(trace))
    ys = 222 - trace / np.abs(trace).max() * 84
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in zip(xs, ys, strict=True))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 290" role="img" aria-label="Akhilesh Nanda, above a single vibrating string that carries a heartbeat">
<style>.p{{stroke-dasharray:150 1000;animation:run 5s linear infinite}}@keyframes run{{from{{stroke-dashoffset:150}}to{{stroke-dashoffset:-1000}}}}@media(prefers-reduced-motion:reduce){{.p{{animation:none;stroke-dasharray:none}}}}</style>
<rect width="840" height="290" rx="14" fill="{c["bg"]}"/>
<text x="48" y="98" font-family="{SANS}" font-size="66" font-weight="800" letter-spacing="-2" fill="{c["ink"]}">Akhilesh Nanda</text>
<path d="{d}" fill="none" stroke="{c["hot"]}" stroke-opacity=".38" stroke-width="2" stroke-linejoin="round"/>
<path class="p" pathLength="1000" d="{d}" fill="none" stroke="{c["hot"]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
</svg>"""


def scores(c: dict) -> str:
    """Bars start at 0.5, which is guessing, so their lengths show real skill."""
    rows = []
    for i, (k, s) in enumerate(SCORES):
        y, w = 84 + i * 54, (s - 0.5) / 0.5 * 500
        last = k == 1
        rows.append(
            f'<text x="172" y="{y + 27}" text-anchor="end" font-family="{MONO}" font-size="27" fill="{c["ink"]}">{k} lead{"s" if k > 1 else ""}</text>'
            f'<rect x="194" y="{y}" width="500" height="36" rx="3" fill="{c["line"]}" opacity=".45"/>'
            f'<rect x="194" y="{y}" width="{w:.1f}" height="36" rx="3" fill="{c["hot"]}"{"" if last else " opacity=" + chr(34) + ".72" + chr(34)}/>'
            f'<text x="710" y="{y + 28}" font-family="{MONO}" font-size="28" font-weight="{700 if last else 400}" fill="{c["ink"]}">{s:.3f}</text>'
        )
    label = ", ".join(f"{k} lead{'s' if k > 1 else ''} {s:.3f}" for k, s in SCORES)
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 455" role="img" aria-label="Ektara test scores by number of leads: {label}. 0.5 is guessing, 1.0 is perfect.">
<rect width="840" height="455" rx="14" fill="{c["bg"]}"/>
<text x="48" y="52" font-family="{SANS}" font-size="30" font-weight="700" fill="{c["ink"]}">One model, fewer and fewer leads</text>
{"".join(rows)}
<text x="194" y="434" font-family="{MONO}" font-size="22" fill="{c["dim"]}">0.5 guessing</text>
<text x="694" y="434" text-anchor="end" font-family="{MONO}" font-size="22" fill="{c["dim"]}">1.0 perfect</text>
</svg>"""


def main() -> None:
    x = np.load(HERE.parent / "ektara/demo/examples.npz")["x"][0, 0, :420]
    x = x - np.median(x)
    for name, c in THEMES.items():
        (HERE / f"assets/hero-{name}.svg").write_text(hero(c, x), encoding="utf-8")
        (HERE / f"assets/ektara-{name}.svg").write_text(scores(c), encoding="utf-8")


if __name__ == "__main__":
    main()
