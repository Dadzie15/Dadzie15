"""Builds README.md for the New Year period, then restores the normal README.

Phases (Accra time = GMT/UTC):
  before 1 Jan 2027 00:00  -> goodbye 2026 + countdown
  1 Jan 2027               -> Happy New Year 2027
  from 2 Jan 2027 00:00    -> README.normal.md, unchanged

Prints the phase so the workflow knows when to switch itself off.
Set FORCE_PHASE=countdown|newyear|normal to preview a phase.
"""
import datetime as dt
import os
from urllib.parse import quote

UTC = dt.timezone.utc
NEW_YEAR = dt.datetime(2027, 1, 1, tzinfo=UTC)
BACK_TO_NORMAL = dt.datetime(2027, 1, 2, tzinfo=UTC)
YEAR_START = dt.datetime(2026, 1, 1, tzinfo=UTC)

now = dt.datetime.now(UTC)
if os.environ.get("NOW"):  # e.g. NOW=2026-12-31T23:40 for testing
    now = dt.datetime.fromisoformat(os.environ["NOW"]).replace(tzinfo=UTC)

with open("README.normal.md", encoding="utf-8") as f:
    normal = f.read()

phase = os.environ.get("FORCE_PHASE") or (
    "countdown" if now < NEW_YEAR else "newyear" if now < BACK_TO_NORMAL else "normal"
)

# Everything from the socials row down is reused from the normal README.
marker = "<!-- ============ SOCIALS ============ -->"
rest = normal[normal.index(marker):] if marker in normal else normal

VISITORS = (
    '<p align="right">\n'
    '  <img src="https://komarev.com/ghpvc/?username=Dadzie15&label=Visitors&color=0e75b6&style=flat" alt="visitors" />\n'
    "</p>\n"
)


def banner(text):
    return (
        '<p align="center">\n'
        f'  <img width="100%" src="https://capsule-render.vercel.app/api?type=waving&color=0:A855F7,100:F75C7E'
        f'&height=200&section=header&text={quote(text)}&fontSize=48&fontColor=ffffff&animation=fadeIn&fontAlignY=38" alt="{text}" />\n'
        "</p>\n"
    )


BALLOONS = (
    '<p align="center">\n'
    '  <img width="100%" src="assets/balloons.svg" alt="Balloons popping" />\n'
    "</p>\n"
)


def typing(lines):
    joined = ";".join(quote(l).replace("%20", "+") for l in lines)
    return (
        '<p align="center">\n'
        "  <img src=\"https://readme-typing-svg.demolab.com?font=Fira+Code&weight=500&size=22&pause=1000"
        f'&color=F75C7E&center=true&vCenter=true&width=600&lines={joined}" alt="Typing SVG" />\n'
        "</p>\n"
    )


def progress_bar(fraction, width=24):
    filled = min(width, int(round(fraction * width)))
    return "█" * filled + "░" * (width - filled)


def stamp():
    return f'<p align="center"><sub>Last updated {now:%d %b, %H:%M} GMT · Accra, Ghana 🇬🇭</sub></p>\n'


if phase == "countdown":
    left = max(NEW_YEAR - now, dt.timedelta(0))
    hours, minutes = divmod(int(left.total_seconds()) // 60, 60)
    if hours >= 1:
        countdown = f"{hours} hour{'s' * (hours != 1)} {minutes} min"
    else:
        countdown = f"{minutes} minute{'s' * (minutes != 1)}"
    done = (now - YEAR_START) / (NEW_YEAR - YEAR_START)
    badge = quote(countdown.replace(" ", "_"))

    festive = (
        VISITORS
        + banner("Goodbye 2026")
        + BALLOONS
        + typing(["Thank you, 2026 👋", "2027 is almost here ✨", "New year, new builds 🚀"])
        + f'\n<h2 align="center">⏳ {countdown} until 2027</h2>\n\n'
        + '<p align="center">\n'
        + f'  <img src="https://img.shields.io/badge/2027_in-{badge}-A855F7?style=for-the-badge&logo=clockify&logoColor=white" alt="countdown" />\n'
        + "</p>\n"
        + f'<p align="center"><code>2026 {progress_bar(done)} {done * 100:.1f}%</code></p>\n'
        + stamp()
        + "\n### 🎞️ My 2026 in a nutshell\n\n"
        "- ☕ Built **[FlowlyCof](https://flowlycof.vercel.app)**, a coffee brand homepage in Next.js\n"
        "- ⚙️ Started building **[Jeovely](https://github.com/Dadzie15/jeovely)**, a full-stack SaaS workflow automation platform\n"
        "- 🎨 Designed and shipped **[Sam's Coffee House](https://sams-coffee-house.netlify.app)**\n"
        "- 🎓 Kept learning and building as an IT student at the University of Ghana\n"
        "\n### 🎯 Into 2027\n\n"
        "- 🚀 Ship Jeovely\n"
        "- 🖌️ Design and build more in public\n"
        "- 🤝 Collaborate on more open-source projects\n"
        "\n---\n\n"
    )
    readme = festive + rest

elif phase == "newyear":
    done = (now - NEW_YEAR) / (dt.datetime(2028, 1, 1, tzinfo=UTC) - NEW_YEAR)
    festive = (
        VISITORS
        + banner("Happy New Year 2027")
        + BALLOONS
        + typing(["Happy New Year! 🎉", "Welcome, 2027 🥂", "Let's build something great 🚀"])
        + '\n<h2 align="center">🎆 Happy New Year from Accra! 🎆</h2>\n\n'
        + '<p align="center">Thank you for following my journey in 2026.<br/>'
        "Here's to more designing, building and learning in 2027 🥂</p>\n\n"
        + f'<p align="center"><code>2027 {progress_bar(done)} {done * 100:.1f}%</code> &nbsp;let\'s go!</p>\n'
        + stamp()
        + "\n---\n\n"
    )
    readme = festive + rest

else:
    readme = normal

with open("README.md", "w", encoding="utf-8") as f:
    f.write(readme)

print(phase)
