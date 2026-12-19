"""Draw the picture on the profile page, for GitHub's light and dark theme.

Usage: python build.py
The trace is lead I of a real ECG bundled with Ektara (PTB-XL 1.0.3, CC BY 4.0).
"""

from pathlib import Path

import numpy as np

HERE = Path(__file__).parent
THEMES = {
    "light": dict(bg="#ECEADD", ink="#1b1714", dim="#6b635a", line="#cdc8b6", hot="#8a0f12"),
    "dark": dict(bg="#15110f", ink="#ECEADD", dim="#a79d90", line="#3a322d", hot="#e5484d"),
}
SANS = "-apple-system,'Segoe UI',Helvetica,Arial,sans-serif"


def hero(c: dict, trace: np.ndarray) -> str:
    xs = np.linspace(0, 840, len(trace))
    ys = 222 - trace / np.abs(trace).max() * 84
    d = "M" + "L".join(f"{x:.1f} {y:.1f}" for x, y in zip(xs, ys, strict=True))
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 290" role="img" aria-label="Akhilesh Nanda, above a beating heartbeat line">
<style>.p{{stroke-dasharray:150 1000;animation:run 5s linear infinite}}@keyframes run{{from{{stroke-dashoffset:150}}to{{stroke-dashoffset:-1000}}}}@media(prefers-reduced-motion:reduce){{.p{{animation:none;stroke-dasharray:none}}}}</style>
<rect width="840" height="290" rx="14" fill="{c["bg"]}"/>
<text x="48" y="98" font-family="{SANS}" font-size="66" font-weight="800" letter-spacing="-2" fill="{c["ink"]}">Akhilesh Nanda</text>
<path d="{d}" fill="none" stroke="{c["hot"]}" stroke-opacity=".38" stroke-width="2" stroke-linejoin="round"/>
<path class="p" pathLength="1000" d="{d}" fill="none" stroke="{c["hot"]}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>
</svg>"""


def main() -> None:
    x = np.load(HERE.parent / "ektara/demo/examples.npz")["x"][0, 0, :420]
    for name, c in THEMES.items():
        (HERE / f"assets/heartbeat-{name}.svg").write_text(
            hero(c, x - np.median(x)), encoding="utf-8"
        )


if __name__ == "__main__":
    main()
