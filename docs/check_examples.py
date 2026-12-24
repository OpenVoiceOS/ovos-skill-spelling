#!/usr/bin/env python3
"""Compare the tables and examples of the pages with the files of the repository.

Standard library only. It reads the source as text and never imports the skill.
Exits 1 on a difference.
"""
import itertools
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
LOCALE = ROOT / "locale"
LEADERS = ["pt-PT", "pt-BR", "es-CO", "fr-FR", "it-IT", "de-DE", "nl-NL",
           "da-DK", "kab", "hi-IN", "bn-IN", "mwr"]
MARK = "# machine translation from en-US, unvouched"

errors = []
counts = {}


def check(kind, ok, message):
    counts[kind] = counts.get(kind, 0) + 1
    if not ok:
        errors.append(f"{kind}: {message}")


def page(name):
    return (ROOT / name).read_text(encoding="utf-8")


def lines(path):
    stripped = (l.strip() for l in path.read_text(encoding="utf-8").splitlines())
    return [l for l in stripped if l and not l.startswith("#")]


def expand(template):
    """All sentences of a template with (a|b) and [x]."""
    parts = []
    for token in re.split(r"(\([^()]*\)|\[(?:[^\[\]()]|\([^()]*\))*\])", template):
        if token.startswith("("):
            parts.append(token[1:-1].split("|"))
        elif token.startswith("["):
            inner = token[1:-1]
            parts.append(["", *expand(inner)])
        else:
            parts.append([token])
    return {" ".join("".join(p).split()) for p in itertools.product(*parts)}


def one_word(sentence):
    """The {word} of an en-US sentence, or None when no template gives it."""
    for form in forms:
        match = re.fullmatch(re.escape(form).replace(re.escape("{word}"), r"(\S+)"), sentence)
        if match:
            return match.group(1)


def rows(text, header):
    """Cells of each row of the table that starts with `header`."""
    out, inside = [], False
    for line in text.splitlines():
        if line.startswith(header):
            inside = True
        elif inside and not line.startswith("|"):
            break
        elif inside and not line.startswith("| ---"):
            out.append([c.strip() for c in line.strip("|").split(" | ")])
    return out


def spelled(word):
    return "; ".join(word).upper()


readme = page("README.md")
commands = page("docs/voice-commands.md")
languages = page("docs/languages.md")
source = page("__init__.py")
en = LOCALE / "en-US"
templates = lines(en / "spell.intent")
forms = set().union(*(expand(t) for t in templates))
ask = lines(en / "dialog" / "what_word.dialog")
give_up = lines(en / "dialog" / "no_word.dialog")

with open(ROOT / "pyproject.toml", "rb") as f:
    project = tomllib.load(f)["project"]
skill_id, = project["entry-points"]["opm.skill"]
check("skill id", f"`{skill_id}`" in readme, f"README does not name {skill_id}")
check("package", f"--prerelease=allow {project['name']}\n" in readme, "install line")
check("spelling expression", "'; '.join(word).upper()" in source, "__init__.py spells in another way")

table = rows(readme, "| You say ")
check("what to say", len(table) == 3, f"{len(table)} rows")
for said, _result, answer in table:
    said = said.strip('"')
    word = one_word(said)
    check("sentence", word is not None, f"{said!r} is not a form of en-US spell.intent")
    if word is None:
        continue
    if answer.startswith("`"):
        check("answer", answer == f"`{spelled(word)}`", f"{said!r} gives {spelled(word)}")
    else:
        check("answer", re.findall(r'"([^"]+)"', answer) == ask, "what_word.dialog differs")
for said in re.findall(r'"([^"]+)"', readme.split("You can also say")[1].split("\n")[0]):
    check("sentence", one_word(said) is not None, f"{said!r} is not a form of en-US spell.intent")
for template, lang in re.findall(r"`([^`]+)` \((\w\w-\w\w)\)", readme):
    check("other language", template in lines(LOCALE / lang / "spell.intent"), f"{lang}: {template}")

block = re.search(r"```text\n(.*?)\n```", commands, re.S).group(1).splitlines()
check("templates", block == templates, "the block differs from en-US spell.intent")
listed = {p for row in rows(commands, "| Phrases ") for p in re.findall(r"`([^`]+)`", row[0])}
check("suppression", listed == set(lines(en / "spell.blacklist")), f"table lists {sorted(listed)}")
for line in ask + give_up:
    check("dialog", line in commands, f"voice-commands.md does not quote {line!r}")
for message, method in (("events.deactivate", "deactivate_mouth_events"), ("text", "mouth_text"),
                        ("events.activate", "activate_mouth_events"), ("reset", "mouth_reset")):
    check("face plate", f"`enclosure.mouth.{message}`" in commands and f"enclosure.{method}(" in source,
          method)

shipped = sorted(p.name for p in LOCALE.iterdir() if p.is_dir())
expected = LEADERS + [l for l in shipped if l not in LEADERS]
table = rows(languages, "| Language ")
check("language order", [r[0] for r in table] == expected, f"expected {expected}")
for row in table:
    lang = row[0]
    if lang not in shipped:
        check("language row", row[1] == "not supported", f"{lang} has no locale folder")
        continue
    folder = LOCALE / lang
    template = row[1].strip("`")
    check("language request", template in [" ".join(l.split()) for l in lines(folder / "spell.intent")],
          f"{lang}: {template!r} is not in spell.intent")
    marks = {MARK in d.read_text(encoding="utf-8") for d in folder.glob("dialog/*.dialog")}
    state = "machine translation" if marks == {True} else "no mark" if marks == {False} else "mixed"
    check("spoken lines", row[2] == state, f"{lang}: {state}")
    pronouns = "yes" if (folder / "word.blacklist").is_file() else "no"
    check("pronoun list", row[3].rstrip(" |") == pronouns, f"{lang}: {pronouns}")

print("compared: " + ", ".join(f"{k} {v}" for k, v in counts.items()))
for error in errors:
    print(error)
print(f"differences: {len(errors)}")
sys.exit(1 if errors else 0)
