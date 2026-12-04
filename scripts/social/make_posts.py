"""Instagram drafts for @stokeranker, from the StokeRanker API.

Asks https://api.stokeranker.com/api/v1/social what to post (the service picks it from the stored
forecast: Original model, all-round surfer, never Shellys to Arrawarra), draws 4:5 slides and writes
them with a post.json to static/social/<date>-<kind>/, which the site serves at
https://stokeranker.com/social/... once pushed. Buffer needs public image URLs, and keeps the URLs,
so never delete a folder that a post may still use.

    python scripts/social/make_posts.py ride        # the best peel in the next few days
    python scripts/social/make_posts.py weekend     # one post per area: its best breaks for Sat and Sun
    ... --publish    commit and push the new folders to master, then wait until the images are live

Needs only Pillow (`pip install pillow`). A cloud routine runs it Mondays and Thursdays.
"""
from __future__ import annotations

import argparse
import hashlib
import io
import json
import os
import re
import subprocess
import sys
import time
import urllib.parse
import urllib.request
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SITE = HERE.parents[1]
OUT = SITE / "static" / "social"
ASSETS = HERE / "assets"
PUBLIC = "https://stokeranker.com/social"
API = os.environ.get("STOKERANKER_API", "https://api.stokeranker.com")
SYDNEY = ZoneInfo("Australia/Sydney")
UA = {"User-Agent": "Mozilla/5.0 (StokeRanker social posts)"}    # the hosts answer Python's default with 403

W, H = 1080, 1350
NAVY, DEEP = (8, 38, 72), (3, 20, 42)
WHITE, SOFT = (255, 255, 255), (176, 203, 230)
YELLOW = (240, 228, 66)      # Okabe-Ito yellow
FOOT, FOOT_NOTE = "stokeranker.com", "Free · no ads"


def get(url: str) -> bytes:
    with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=60) as r:
        return r.read()


def picks(kind: str) -> dict:
    return json.loads(get(f"{API}/api/v1/social?kind={kind}"))


def hashtag(name: str) -> str:
    """'North Breakwall (Hastings River)' -> 'northbreakwall'."""
    return re.sub(r"[^a-z0-9]", "", name.split("(")[0].lower())


def when_words(at: str) -> str:
    t = datetime.fromisoformat(at).astimezone(SYDNEY)
    return f"{t:%A} {t.hour % 12 or 12}{'am' if t.hour < 12 else 'pm'}"


# ---------------------------------------------------------------- drawing

def font(size, bold=True):
    return ImageFont.truetype(str(ASSETS / ("DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf")), size)


def background():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        d.line([(0, y), (W, y)], fill=tuple(int(NAVY[i] * (1 - t) + DEEP[i] * t) for i in range(3)))
    return img


def centred(d, text, y, f, fill):
    d.text(((W - d.textlength(text, font=f)) / 2, y), text, font=f, fill=fill)


def fit(d, text, size, width, bold=True):
    """The largest font no bigger than `size` that fits `text` in `width`."""
    while size > 24 and d.textlength(text, font=font(size, bold)) > width:
        size -= 2
    return font(size, bold)


def header(img, title, subtitle):
    d = ImageDraw.Draw(img)
    centred(d, title, 70, fit(d, title, 72, W - 100), WHITE)
    centred(d, subtitle, 170, fit(d, subtitle, 36, W - 100, bold=False), SOFT)
    footer(img)
    return d


def footer(img):
    """App icon + stokeranker.com + 'Free · no ads', centred: a reshared slide still says where it's from."""
    d = ImageDraw.Draw(img)
    size, gap, y = 64, 18, H - 100
    f1, f2 = font(38), font(28, bold=False)
    w1, w2 = d.textlength(FOOT, font=f1), d.textlength("  " + FOOT_NOTE, font=f2)
    x = (W - (size + gap + w1 + w2)) / 2
    icon = Image.open(ASSETS / "icon.png").convert("RGB").resize((size, size), Image.LANCZOS)
    mask = Image.new("L", (size, size), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, size, size), radius=14, fill=255)
    img.paste(icon, (int(x), y), mask)
    d.text((x + size + gap, y + 10), FOOT, font=f1, fill=YELLOW)
    d.text((x + size + gap + w1, y + 18), "  " + FOOT_NOTE, font=f2, fill=SOFT)


def map_card(img, picture: bytes, top=245, width=800):
    m = Image.open(io.BytesIO(picture)).convert("RGB")
    h = round(m.height * width / m.width)
    m = m.resize((width, h), Image.LANCZOS)
    x, pad = (W - width) // 2, 16
    ImageDraw.Draw(img).rounded_rectangle((x - pad, top - pad, x + width + pad, top + h + pad), radius=28, fill=WHITE)
    img.paste(m, (x, top))


def score_box(d, x, y, score, size=100):
    fill, ink = ((12, 54, 104), WHITE) if score >= 70 else ((47, 111, 176), WHITE) if score >= 50 else ((201, 220, 240), NAVY)
    d.rounded_rectangle((x, y, x + size, y + size), radius=22, fill=fill)
    f = font(int(size * 0.46))
    t = str(score)
    d.text((x + (size - d.textlength(t, font=f)) / 2, y + size * 0.22), t, font=f, fill=ink)


def cta_slide() -> tuple[Image.Image, str]:
    """The app's board, cropped to its top three (northern) breaks: none of Rob's home beaches show."""
    img = background()
    header(img, "Where to surf, and why.", "Every North Coast break, scored hour by hour")
    shot = Image.open(ASSETS / "board.png").convert("RGB")
    mask = Image.new("L", shot.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, *shot.size), radius=40, fill=255)
    img.paste(shot, ((W - shot.width) // 2, 250), mask)
    return img, "The StokeRanker app's board: Brunswick Heads, Kingscliff and North Shore Beach ranked for a dawn session."


# ---------------------------------------------------------------- posts

def save(kind: str, slides, facts: dict, caption: str, tags: list[str]) -> Path:
    # never into an existing folder: Buffer serves a post's images from their URL until it goes out, so a second
    # run the same day gets <date>-<kind>-2 rather than replacing images a scheduled post still shows
    base = OUT / f"{datetime.now(SYDNEY).date().isoformat()}-{kind}"
    folder, n = base, 1
    while folder.exists():
        n += 1
        folder = base.with_name(f"{base.name}-{n}")
    folder.mkdir(parents=True)
    images = []
    for i, (img, alt) in enumerate(slides, 1):
        name = f"{i}.jpg"
        img.save(folder / name, quality=88, optimize=True)
        v = hashlib.sha1((folder / name).read_bytes()).hexdigest()[:8]    # a redraw gets a new URL: no stale caches
        images.append({"url": f"{PUBLIC}/{folder.name}/{name}?v={v}", "alt": alt})
    post = {"kind": kind, "created": datetime.now(SYDNEY).isoformat(timespec="minutes"), "facts": facts,
            "caption_draft": caption, "hashtags": tags, "images": images}
    (folder / "post.json").write_text(json.dumps(post, indent=2, ensure_ascii=False) + "\n")
    return folder


def post_ride() -> list[Path]:
    rides = picks("ride")["rides"]
    if not rides:
        print("no ride worth posting in the next 3 days")
        return []
    r = rides[0]
    when = when_words(r["at"])
    span = "weekend" if datetime.fromisoformat(r["at"]).weekday() >= 5 else "week"
    img = background()
    header(img, f"Best peel this {span}: {r['name']}", f"{r['hand'].capitalize()}s · {when} · scores {r['score']}")
    map_card(img, get(r["map_url"]))
    slides = [(img, f"Map of {r['name']} for {when}: {r['alt']}"), cta_slide()]
    facts = {"break": r["name"], "when": r["at"], "when_words": when, "hand": r["hand"], "ride_m": r["ride_m"],
             "score": r["score"], "set_face_m": r["set_face_m"], "closes_out_mostly": r["closes_out"],
             "area": r["area"],
             "runners_up": [{"break": x["name"], "ride_m": x["ride_m"], "hand": x["hand"],
                             "when_words": when_words(x["at"]), "score": x["score"]} for x in rides[1:4]]}
    caption = (f"Best peel this {span}: {r['name']}, with {r['hand']}s running down the line "
               f"on {when} (score {r['score']}, sets around {r['set_face_m']:.1f} m).\n\n"
               "The map is modelled from the LiDAR seabed: blue peels, orange closes out.\n\n"
               "Free, no ads. Link in bio 🤙")
    tags = list(dict.fromkeys(["surfforecast", "northcoastnsw", r["area_tag"], hashtag(r["name"]), "stokeranker"]))
    return [save("ride", slides, facts, caption, tags[:5])]


def post_weekend() -> list[Path]:
    answer = picks("weekend")
    if not answer["areas"]:
        print("no area reaches the weekend threshold")
    return [_area_post(a, date.fromisoformat(answer["saturday"])) for a in answer["areas"]]


def _area_post(a: dict, sat: date) -> Path:
    label, top = a["area"], a["pick"]
    sun = date.fromordinal(sat.toordinal() + 1)
    img = background()
    d = header(img, f"Weekend: {label}", f"Best session at each break · {sat:%a %-d}–{sun:%a %-d %b}")
    y = 260
    for day in a["days"]:
        d.text((90, y), f"{date.fromisoformat(day['date']):%A}", font=font(44), fill=YELLOW)
        y += 70
        for s in day["sessions"]:
            score_box(d, 90, y, s["score"])
            d.text((220, y + 4), s["name"], font=fit(d, s["name"], 42, 760), fill=WHITE)
            d.text((220, y + 58), f"{s['band']} · {when_words(s['at']).split()[1]} · sets {s['face_m'] or 0:.1f} m",
                   font=font(28, bold=False), fill=SOFT)
            y += 125
        y += 20
    alt = f"Weekend outlook for {label}: " + "; ".join(
        f"{date.fromisoformat(day['date']):%A}: " + ", ".join(f"{s['name']} {s['score']}" for s in day["sessions"])
        for day in a["days"])
    slides = [(img, alt)]
    facts = {"area": label, "days": [{"day": f"{date.fromisoformat(day['date']):%A %-d %b}", "sessions": [
        {"break": s["name"], "score": s["score"], "band": s["band"], "time": when_words(s["at"]).split()[1],
         "face_m": s["face_m"], "wind_kt": s["wind_kt"], "limiting": s["limiting"]} for s in day["sessions"]]}
        for day in a["days"]],
        "pick": {"break": top["name"], "when_words": when_words(top["at"]), "score": top["score"]}}
    if top.get("map_url"):          # a beach-break map makes no peel call: the service sends no map then
        mi = background()
        header(mi, f"Pick: {top['name']}", f"{when_words(top['at'])} · scores {top['score']}")
        map_card(mi, get(top["map_url"]))
        slides.append((mi, f"Map of {top['name']} for {when_words(top['at'])}: {top.get('alt', '')}"))
        facts["pick"]["map_headline"] = top.get("map_headline")
    slides.append(cta_slide())
    lines = [f"{x['day'].split()[0]}: " + ", ".join(f"{s['break']} ({s['score']})" for s in x["sessions"])
             for x in facts["days"] if x["sessions"]]
    caption = (f"Weekend outlook for {label} 🌊\n\n" + "\n".join(lines)
               + f"\n\nPick of the weekend: {top['name']}, {when_words(top['at'])}."
               "\n\nScores out of 100 for an all-round surfer. Free, no ads. Link in bio 🤙")
    tags = list(dict.fromkeys(["surfforecast", "northcoastnsw", a["area_tag"], hashtag(top["name"]), "stokeranker"]))
    return save(f"weekend-{a['area_tag']}", slides, facts, caption, tags[:5])


# ---------------------------------------------------------------- publishing

def publish(folders: list[Path], timeout_s: int = 300) -> None:
    """Commit and push only these folders to master, then wait until the site serves the new images."""
    git = ["git", "-C", str(SITE)]
    rels = [str(f.relative_to(SITE)) for f in folders]
    subprocess.run(git + ["add", "--", *rels], check=True)
    if subprocess.run(git + ["diff", "--cached", "--quiet", "--", *rels]).returncode:
        subprocess.run(git + ["commit", "-m", "Social: " + ", ".join(f.name for f in folders), "--", *rels], check=True)
    env = dict(os.environ)
    if sys.platform == "darwin":    # on Rob's Mac, git over ssh needs the launchd agent
        sock = subprocess.run(["launchctl", "getenv", "SSH_AUTH_SOCK"], capture_output=True, text=True).stdout.strip()
        env.update({"SSH_AUTH_SOCK": sock} if sock else {})
    subprocess.run(git + ["push", "origin", "HEAD:master"], check=True, env=env)
    deadline = time.time() + timeout_s
    for folder in folders:
        url = json.loads((folder / "post.json").read_text())["images"][0]["url"]
        want = (folder / urllib.parse.urlparse(url).path.rsplit("/", 1)[1]).read_bytes()
        while True:
            try:
                if get(url) == want:            # live only when the new bytes are served
                    print(f"live: {url}", flush=True)
                    break
                print("old version still served; checking again in 15 s", flush=True)
            except Exception as e:
                print(f"not live yet ({e}); checking again in 15 s", flush=True)
            if time.time() > deadline:
                sys.exit(f"pushed, but {url} was not live after {timeout_s} s")
            time.sleep(15)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("kind", choices=["ride", "weekend"])
    ap.add_argument("--publish", action="store_true", help="commit, push and wait until the images are live")
    args = ap.parse_args()
    folders = post_ride() if args.kind == "ride" else post_weekend()
    for folder in folders:
        print(folder / "post.json")
    if args.publish and folders:
        publish(folders)


if __name__ == "__main__":
    main()
