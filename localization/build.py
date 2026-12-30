"""Compile the 1.2 Chinese overlay from line numbers, translations and markup."""
import json
import re
import shutil
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCAL = ROOT.parent / ".local"
TAGS = re.compile(r"\{[^}]+\}|\[[^]]+\]")

# The newspaper, chat and magazine overlays quote these lines from the story.
PRINT = (2460, 2462, 18989, 18990, 42133, 42135, 54836, 54837, 54838, 54839, 54842,
         87308, 87404, 87405, 87407, 87409, 87410, 87412, 87415, 87416, 87417,
         90703, 90711, 90719, 90732, 90739, 90751, 90760, 90771,
         90839, 90852, 90863, 90872, 90882)


def anchors(name):
    return json.loads((ROOT / "anchors" / f"{name}.json").read_text(encoding="utf-8"))


def translations(markup):
    catalog = {}
    for lane in "ABCD":
        next_id = 1
        for path in sorted((ROOT / "parts" / lane).glob("*.txt")):
            if int(path.stem) != next_id:
                raise ValueError(f"{path.name}: expected {lane}{next_id:05}")
            for line in path.read_text(encoding="utf-8-sig").splitlines():
                key = f"{lane}{next_id:05}"
                head, tail, tags = markup.get(key, ("", "", []))
                value = head + line + tail
                if not line.strip() or TAGS.findall(value) != tags:
                    raise ValueError(f"Empty translation or changed markup: {key}")
                catalog[key] = value
                next_id += 1
    return catalog


def story_data():
    markup = anchors("markup")
    catalog = translations(markup)
    overrides = {}
    for file in sorted((ROOT / "edits").glob("*.tsv")):
        for row in file.read_text(encoding="utf-8-sig").splitlines():
            if not row or row.startswith("#"):
                continue
            name, ln, zh = row.split("\t")
            key = name, int(ln)
            if key in overrides or not zh.strip():
                raise ValueError(f"Duplicate or empty edit: {key}")
            overrides[key] = zh

    used = set()
    result = {"script": {}, "dlc": {}}
    for name, data in result.items():
        for line, ref in anchors(name).items():
            ln = int(line)
            # Choices share the line of their parent menu in Ren'Py's runtime.
            key, menu = ref if isinstance(ref, list) else (ref, None)
            used.add(key)
            text = overrides.pop((name, ln), catalog[key])
            if TAGS.findall(text) != markup.get(key, ("", "", []))[2]:
                raise ValueError(f"{name}:{line}: changed markup")
            if "%" in text.replace("%%", ""):
                raise ValueError(f"{name}:{line}: escape literal percent signs as %%")
            if menu is None:
                data[ln] = text
            else:
                data.setdefault(menu, []).append(text)
        counts = (sum(isinstance(x, str) for x in data.values()),
                  sum(isinstance(x, list) for x in data.values()),
                  sum(len(x) for x in data.values() if isinstance(x, list)))
        expected = {"script": (111960, 848, 2055), "dlc": (1598, 24, 49)}
        if counts != expected[name]:
            raise ValueError(f"{name}: unexpected dialogue/menu/choice counts {counts}")
        print(name, *counts)
    if overrides or used != catalog.keys() or not markup.keys() <= used:
        raise ValueError("Unbound edits, translations or markup in v1.2")
    return result


def build():
    story = story_data()
    lines = {n: story["script"][n].strip("“”") for n in PRINT}
    stage = LOCAL / "release"
    target = stage / "game" / "gggb_zh"
    target.mkdir(exist_ok=True, parents=True)
    (target / "story.json").write_text(
        json.dumps(story, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    (target / "print.json").write_text(json.dumps(lines, ensure_ascii=False), encoding="utf-8")
    files = [target / "story.json", target / "print.json"]
    sources = [ROOT / "interface.json", ROOT / "assets/NotoSansSC-Regular.ttf", ROOT / "assets/OFL.txt"]
    sources.extend(ROOT / "patch" / name for name in ("gggb.rpy", "interface.rpy", "print.rpy"))
    for src in sources:
        dest = target / src.name
        shutil.copyfile(src, dest)
        files.append(dest)
    for src, rel in ((ROOT / "assets/zh_boot.png", "game/presplash.png"),
                     (ROOT / "使用说明.txt", "使用说明.txt"), (ROOT.parent / "LICENSE", "LICENSE")):
        dest = stage / rel
        shutil.copyfile(src, dest)
        files.append(dest)
    archive = LOCAL / "GoodGirlGoneBad-1.2-zh_CN.zip"
    with zipfile.ZipFile(archive, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as z:
        for path in files:
            z.write(path, path.relative_to(stage).as_posix())
    print(archive)


if __name__ == "__main__":
    build()
