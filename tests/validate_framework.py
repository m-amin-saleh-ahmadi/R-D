#!/usr/bin/env python3
"""Structural quality gate for the M.A.S.A. RD research framework."""
from html.parser import HTMLParser
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "framework.html"
DOC = ROOT / "docs" / "FRAMEWORK_15_MODULES.md"

class Audit(HTMLParser):
    def __init__(self):
        super().__init__()
        self.modules = 0
        self.formulas = 0
        self.module_numbers = set()
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag == "article" and attrs.get("class") == "module":
            self.modules += 1
        if tag == "pre":
            self.formulas += 1
    def handle_data(self, data):
        if data.strip().isdigit() and len(data.strip()) == 2:
            self.module_numbers.add(data.strip())

def fail(message):
    print("FAIL:", message)
    sys.exit(1)

if not PAGE.is_file() or not DOC.is_file():
    fail("framework page or technical specification is missing")
html = PAGE.read_text(encoding="utf-8")
doc = DOC.read_text(encoding="utf-8")
audit = Audit()
audit.feed(html)
if audit.modules != 15:
    fail(f"expected exactly 15 rendered modules, found {audit.modules}")
if audit.formulas < 15:
    fail(f"expected at least 15 equation blocks, found {audit.formulas}")
for required in ("Methods &amp; analytical choices", "Core relation / equation",
                 "Reproducible workflow", "Illustrative worked example",
                 "Quality &amp; acceptance checks", "Validation strategy",
                 "Limitations &amp; prohibited inference"):
    if required not in html:
        fail(f"missing required scientific section: {required}")
for required in ("UNDRR", "IPCC", "OpenQuake", "CLIMADA", "Copernicus EMS"):
    if required not in html or required not in doc:
        fail(f"authoritative reference gateway missing: {required}")
if not (ROOT / "assets" / "css" / "masa-design-system.css").is_file():
    fail("shared design-system stylesheet is missing")
if not (ROOT / "engine" / "index.html").is_file():
    fail("MHRE engine entry point is missing")
if "EAL = ∫" not in html or "P(A∩B)" not in html:
    fail("key risk and dependence equations are missing")
if "Research integrity" not in html:
    fail("research integrity statement is missing")
if 'href="./index.html"' not in html or 'href="./engine/"' not in html:
    fail("framework navigation links are incomplete")
print(f"PASS: {audit.modules} rendered modules, {audit.formulas} equation blocks, required sections and reference gateways.")
