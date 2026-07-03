#!/usr/bin/env python3
"""Validate the dependency-free MPSG-Control website before publication."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse


ROOT = Path(__file__).resolve().parents[1]
PAGES = [ROOT / "index.html", ROOT / "zh" / "index.html"]
REQUIRED_IDS = {"overview", "method", "experiments", "demos", "results", "code", "reproduce"}
FORBIDDEN = {
    "Firstname Lastname",
    "e-mail@e-mail.com",
    "10.3390/xxxxx",
    "FOR PEER REVIEW",
    ".pdf",
}
EXPECTED_FACTS = {"73.8%", "100%", "80%", "87.2%", "75.9%"}
EXPECTED_BRAND = "MPSG-Control"
EXPECTED_COPY = {
    "index.html": {
        "Structured motor phases for robust long-horizon manipulation.",
        (
            "MPSG-Control decomposes multimodal robot interaction into physically grounded phases, "
            "organizes reusable skills as a perception-conditioned graph, and compiles language "
            "instructions into execution-time topology constraints."
        ),
    },
    "zh/index.html": {
        "以结构化运动阶段实现鲁棒长时程操作。",
        (
            "MPSG-Control 将多模态机器人交互分解为具有物理一致性的阶段，将可复用技能组织为感知条件化图，"
            "并把语言指令编译为运行时拓扑约束。"
        ),
    },
}


class PageParser(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids = set()
        self.refs = []
        self.images_without_alt = []
        self.html_lang = ""
        self.has_main = False
        self.has_h1 = False
        self.has_icon = False

    def handle_starttag(self, tag, attrs):
        values = dict(attrs)
        if tag == "html":
            self.html_lang = values.get("lang", "")
        if tag == "main":
            self.has_main = True
        if tag == "h1":
            self.has_h1 = True
        if tag == "link" and "icon" in values.get("rel", "").split():
            self.has_icon = True
        if "id" in values:
            self.ids.add(values["id"])
        if tag in {"a", "link"} and values.get("href"):
            self.refs.append(values["href"])
        if tag in {"img", "script", "video", "source"} and values.get("src"):
            self.refs.append(values["src"])
        if tag == "img" and not values.get("alt", "").strip():
            self.images_without_alt.append(values.get("src", "<unknown>"))


def local_target(page, ref):
    parsed = urlparse(ref)
    if parsed.scheme or ref.startswith("#") or ref.startswith("mailto:"):
        return None
    target = (page.parent / parsed.path).resolve()
    if parsed.path.endswith("/"):
        target = target / "index.html"
    return target


def validate_page(page):
    failures = []
    if not page.exists():
        return [f"missing page: {page.relative_to(ROOT)}"]

    text = page.read_text(encoding="utf-8")
    parser = PageParser()
    parser.feed(text)

    missing_ids = REQUIRED_IDS - parser.ids
    if missing_ids:
        failures.append(f"{page.relative_to(ROOT)}: missing ids {sorted(missing_ids)}")
    if not parser.html_lang:
        failures.append(f"{page.relative_to(ROOT)}: missing html lang")
    if not parser.has_main or not parser.has_h1:
        failures.append(f"{page.relative_to(ROOT)}: requires main and h1")
    if not parser.has_icon:
        failures.append(f"{page.relative_to(ROOT)}: missing favicon")
    for fact in EXPECTED_FACTS:
        if fact not in text:
            failures.append(f"{page.relative_to(ROOT)}: missing result {fact}")
    if EXPECTED_BRAND not in text:
        failures.append(f"{page.relative_to(ROOT)}: missing brand {EXPECTED_BRAND}")
    if "PhaseAct" in text:
        failures.append(f"{page.relative_to(ROOT)}: contains legacy brand PhaseAct")
    for copy in EXPECTED_COPY[str(page.relative_to(ROOT))]:
        if copy not in text:
            failures.append(f"{page.relative_to(ROOT)}: missing approved branding copy")
    for token in FORBIDDEN:
        if token.lower() in text.lower():
            failures.append(f"{page.relative_to(ROOT)}: forbidden token {token}")
    for image in parser.images_without_alt:
        failures.append(f"{page.relative_to(ROOT)}: image without alt {image}")
    for ref in parser.refs:
        target = local_target(page, ref)
        if target and not target.exists():
            failures.append(f"{page.relative_to(ROOT)}: broken local ref {ref}")
    return failures


def main():
    failures = []
    for page in PAGES:
        failures.extend(validate_page(page))
    if failures:
        raise SystemExit("\n".join(failures))
    print("site validation passed")


if __name__ == "__main__":
    main()
