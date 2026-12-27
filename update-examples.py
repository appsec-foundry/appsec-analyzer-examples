#!/usr/bin/env python3
"""Takes a run of the test suite over as an example and writes the examples into README.md.

  ./update-examples.py --results ../appsec-analyzer-test/results juice-shop
  ./update-examples.py --results ../appsec-analyzer-test/results juice-shop --run 20261227-163618
  ./update-examples.py                 only write the README again, from what is here

Without --run it takes the newest run of the analyzer branch dev or main that has both reports and a
verification of all findings. Each application has one run here; a new one replaces it, under the same file
names, so that links to the reports stay valid. Needs Python 3.11 or newer and nothing else.
"""

from __future__ import annotations

import argparse
import datetime
import html
import json
import os
import re
import shutil
import sys
import tomllib
from pathlib import Path
from urllib.parse import quote

ROOT = Path(__file__).resolve().parent
PAGES = "https://appsec-foundry.github.io/appsec-analyzer-examples"
DEPTH = "standard"
START, END = "<!-- examples:start -->", "<!-- examples:end -->"
FIGURES = ("figure1", "figure1b", "figure2")
# The report folds its finding cards; open, a link to a finding shows its text.
FOLDED_CARD = re.compile(rb'(<details class="card [a-z]+")>')
SEVERITIES = re.compile(r"(Critical|High|Medium|Low) (\d+)")
VERDICTS = re.compile(r"(\d+) (.+?)(?=(?:\s*·)?\s+\d+ |$)")
DOTS = {"Critical": "🔴", "High": "🟠", "Medium": "🟡", "Low": "🔵"}


class Problem(Exception):
    """Something the user has to change; shown without a traceback."""


def slug(app: str) -> str:
    return f"{app}-{DEPTH}"


def load(path: Path) -> dict:
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return {}
    return data if isinstance(data, dict) else {}


def summary(manifest: dict, label: str) -> str:
    """The text after "<label>: " in a manifest's summary, or nothing."""
    for line in manifest.get("summary") or []:
        if line.startswith(f"{label}: "):
            return line.partition(": ")[2]
    return ""


def cost(manifest: dict, label: str, pattern: str) -> float | None:
    match = re.search(pattern, summary(manifest, label))
    return float(match[1]) if match else None


# --- taking a run over ---------------------------------------------------------------------------------

def missing(run: Path, app: str) -> str:
    """Why a run cannot be an example, or nothing."""
    name = slug(app)
    for file in (f"run-{name}.json", f"run-verification-{name}.json", f"appsec-assessment-{name}.html",
                 f"appsec-assessment-{name}.annotated.html"):
        if not (run / file).is_file():
            return f"no {file}"
    if load(run / f"run-verification-{name}.json").get("selection"):
        return "only selected findings were verified"
    return ""


def choose(results: Path, app: str, wanted: str | None) -> Path:
    directory = results / app / DEPTH
    runs = sorted((path for path in directory.iterdir() if path.is_dir()), reverse=True) if directory.is_dir() else []
    if wanted:
        runs = [run for run in runs if run.name == wanted or run.name.startswith(f"{wanted}_")]
        if not runs:
            raise Problem(f"no run {wanted} in {directory}")
        if reason := missing(runs[0], app):
            raise Problem(f"{runs[0].name} cannot be an example: {reason}")
        return runs[0]
    for run in runs:
        branch = (load(run / f"run-{slug(app)}.json").get("analyzer") or {}).get("branch")
        if branch in ("dev", "main") and not missing(run, app):
            return run
    raise Problem(f"no run of dev or main with a full verification in {directory}")


def facts(run: Path, app: str) -> dict:
    """What the README shows of a run."""
    name = slug(app)
    assessment, verification = load(run / f"run-{name}.json"), load(run / f"run-verification-{name}.json")
    sbom = load(run / f"sbom-{name}.cdx.json").get("components")
    return {
        "run": run.name,
        "started": assessment["started"],
        "repository": assessment["target"]["repo"].removesuffix(".git"),
        "commit": assessment["target"]["commit"],
        "assessment": {
            "commit": assessment["analyzer"]["commit"],
            "seconds": assessment["duration_seconds"],
            "usd": cost(assessment, "Cost", r"USD (\d+(?:\.\d+)?)"),
            "findings": summary(assessment, "Findings"),
            "dependencies": summary(assessment, "Dependencies"),
            "packages": len(sbom) if isinstance(sbom, list) else None,
        },
        "verification": {
            "commit": verification["verifier"]["commit"],
            "seconds": verification["duration_seconds"],
            "usd": cost(verification, "Run", r"\$(\d+(?:\.\d+)?) of \$"),
            "verdicts": [[int(number), text] for number, text in VERDICTS.findall(summary(verification, "Verdicts"))],
            "verified": verification.get("verified") or [],
        },
    }


def take(run: Path, app: str) -> None:
    """Replace the example of an application by this run."""
    name, target = slug(app), ROOT / app
    data = facts(run, app)  # before anything is deleted
    if target.exists():
        shutil.rmtree(target)
    (target / "diagrams").mkdir(parents=True)

    prefix = f"appsec-assessment-{name}."
    wanted = [prefix + suffix for suffix in ("html", "annotated.html", "yaml", "sarif.json")]
    wanted += [f"{prefix}{figure}{mode}.svg" for figure in FIGURES for mode in ("", "-dark")]
    wanted.append(f"sbom-{name}.cdx.json")
    files = [run / file for file in wanted]
    diagrams = sorted((run / "diagrams").glob("*.svg")) if (run / "diagrams").is_dir() else []
    for source in files + diagrams:
        if source.is_symlink() or not source.is_file():
            continue
        copy = target / source.relative_to(run)
        if source.suffix == ".html":
            copy.write_bytes(FOLDED_CARD.sub(rb"\1 open>", source.read_bytes()))
        else:
            shutil.copyfile(source, copy)
    (target / "run.json").write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


# --- writing the pages ---------------------------------------------------------------------------------

def text(value: str) -> str:
    """Text from a run for a Markdown table: shown as it is, never read as markup."""
    value = html.escape(" ".join(str(value).split()), quote=False)
    return re.sub(r"([\\`*_\[\]{}|~$@#])", lambda found: f"&#{ord(found[0])};", value)


def duration(seconds: float) -> str:
    minutes = round(seconds / 60)
    return f"{minutes // 60} h {minutes % 60:02d} min" if minutes >= 60 else f"{minutes} min"


def effort(part: dict) -> str:
    return duration(part["seconds"]) + (f"<br>${part['usd']:,.2f}" if part["usd"] is not None else "")


def picture(directory: str, name: str, alt: str) -> str:
    """An SVG with its variant for dark mode, where there is one."""
    light, dark = f"{name}.svg", f"{name}-dark.svg"
    folder = ROOT / directory
    base = f"{quote(directory)}/" if directory else ""
    source = (f'<source media="(prefers-color-scheme: dark)" srcset="{base}{quote(dark)}">'
              if (folder / dark).is_file() else "")
    return f'<picture>{source}<img src="{base}{quote(light)}" alt="{html.escape(alt)}"></picture>'


def diagram_title(name: str) -> str:
    """data-flow-F-004: Data flow F-004; abuse-case-AC-B-001_F-030: Abuse case AC-B-001 · F-030."""
    name = re.sub(r"^(data-flow|abuse-case)-", lambda m: m[1].replace("-", " ").capitalize() + " ", name)
    return name.replace("_", " · ")


def write_diagrams(app: str, title: str) -> int:
    """diagrams/README.md, which GitHub shows with the folder; the number of diagrams."""
    folder, prefix = ROOT / app / "diagrams", f"appsec-assessment-{slug(app)}."
    names = sorted(path.stem for path in folder.glob("*.svg") if not path.stem.endswith("-dark"))
    if not names:
        return 0
    report = f"{PAGES}/{app}/{prefix}annotated.html"
    parts = [f"# {title}: diagrams", "",
             f"Data flows of findings and abuse cases from the [report]({report}). [All examples](../../README.md)"]
    for name in names:
        heading = diagram_title(name.removeprefix(prefix))
        parts += ["", f"### {heading}", "", f'<img src="{quote(name)}.svg" alt="{html.escape(heading)}">']
    (folder / "README.md").write_text("\n".join(parts) + "\n", encoding="utf-8")
    return len(names)


def example(app: str, entry: dict) -> str:
    data = load(ROOT / app / "run.json")
    static, dynamic = data["assessment"], data["verification"]
    prefix = f"appsec-assessment-{slug(app)}."
    report, annotated = (f"{PAGES}/{app}/{prefix}{suffix}" for suffix in ("html", "annotated.html"))
    diagrams = write_diagrams(app, entry["title"])

    def files(*items: tuple[str, str]) -> list[str]:
        return [f"[{label}]({app}/{file})" for label, file in items if (ROOT / app / file).is_file()]

    count = next((number for number, verdict in dynamic["verdicts"] if verdict == "verified"), 0)
    rest = " · ".join(f"{number} {text(verdict)}" for number, verdict in dynamic["verdicts"] if verdict != "verified")
    total = static["findings"].partition(" ")[0]
    levels = " · ".join(f"{DOTS[level]} {number} {level}" for level, number in SEVERITIES.findall(static["findings"]))
    day = datetime.datetime.fromisoformat(data["started"])
    more = files(("YAML", f"{prefix}yaml"), ("SARIF", f"{prefix}sarif.json"))
    if diagrams:
        more.insert(0, f"[Diagrams ({diagrams})]({app}/diagrams/README.md)")

    lines = [
        f"### {entry['title']}", "",
        f"{entry['about']} {entry['stack']}. [Source]({data['repository']}/tree/{data['commit']}) at "
        f"`{data['commit'][:8]}`, assessed on {day:%B} {day.day}, {day.year}.", "",
        "| | Result | Runtime, cost | Open |", "|---|---|---|---|",
        f"| **Dynamic verification**<br>AppSec Verifier `{dynamic['commit'][:8]}` | **{count} verified**<br>{rest} "
        f"| {effort(dynamic)} | **[Report with test results]({annotated})** |",
        f"| **Static assessment**<br>AppSec Analyzer `{static['commit'][:8]}` | **{total} findings**<br>{levels} "
        f"| {effort(static)} | **[Report]({report})**<br>{' · '.join(more)} |",
    ]
    if static["dependencies"]:
        packages = f"**{static['packages']:,} package versions**<br>" if static["packages"] is not None else ""
        note = re.sub(r"\bF-\d+\b", lambda found: f"[{found[0]}]({report}#{found[0].lower()})", text(static["dependencies"]))
        sbom = "".join(files(("SBOM", f"sbom-{slug(app)}.cdx.json")))
        lines.append(f"| **Dependencies**<br>OSV-Scanner | {packages}{note} | | {sbom} |")

    if dynamic["verified"]:
        lines += ["", f"<details><summary><b>Verified findings ({len(dynamic['verified'])})</b></summary>", "",
                  "| Finding | Severity | Weakness |", "|---|---|---|"]
        for finding in dynamic["verified"]:
            identifier, severity = finding["id"], finding["severity"]
            dot = DOTS.get(severity.split()[-1], "")
            # The report shows T-007 as F-007 and keeps t-007 as the address.
            lines.append(f"| [{identifier.replace('T-', 'F-', 1)}]({annotated}#{identifier.lower()}) "
                         f"| {dot} {text(severity)} | {text(finding['title'])} |")
        lines += ["", "</details>"]
    if (ROOT / app / f"{prefix}figure1.svg").is_file():
        alt = f"{entry['title']}: architecture and threats"
        lines += ["", "<details><summary><b>Architecture and threats</b></summary>", "",
                  picture(app, f"{prefix}figure1", alt), "", "</details>"]
    return "\n".join(lines)


def write_readme(entries: dict) -> None:
    path = ROOT / "README.md"
    before, start, tail = path.read_text(encoding="utf-8").partition(START)
    _, end, after = tail.partition(END)
    if not start or not end:
        raise Problem(f"README.md needs the lines {START} and {END}")
    ready = [app for app in entries if (ROOT / app / "run.json").is_file()]
    for app in entries.keys() - ready:
        print(f"{app} is left out of the README: no run taken over yet")
    body = "\n\n".join(example(app, entries[app]) for app in ready)
    path.write_text(f"{before}{START}\n\n{body}\n\n{END}{after}", encoding="utf-8")


def headline(data: dict) -> str:
    if not data:
        return "none"
    verdicts = " · ".join(f"{number} {verdict}" for number, verdict in data["verification"]["verdicts"])
    return f"{data['run']}: {data['assessment']['findings']} | {verdicts}"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("app", nargs="?", help="application from examples.toml")
    parser.add_argument("--results", type=Path, help="results/ of a checkout of appsec-analyzer-test")
    parser.add_argument("--run", help="start time or directory name of the run, e.g. 20261227-163618")
    options = parser.parse_args()
    try:
        entries = tomllib.loads((ROOT / "examples.toml").read_text(encoding="utf-8"))
        if options.app:
            if options.app not in entries:
                raise Problem(f"{options.app} is not in examples.toml ({', '.join(entries)})")
            if not options.results:
                raise Problem("--results is missing")
            run = choose(options.results, options.app, options.run)
            before = load(ROOT / options.app / "run.json")
            take(run, options.app)
            print(f"{options.app}\n  before  {headline(before)}\n  now     {headline(load(ROOT / options.app / 'run.json'))}")
            if output := os.environ.get("GITHUB_OUTPUT"):
                with open(output, "a", encoding="utf-8") as file:
                    file.write(f"run={run.name}\n")
        elif options.run or options.results:
            raise Problem("name the application")
        write_readme(entries)
    except Problem as problem:
        print(f"error: {problem}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
