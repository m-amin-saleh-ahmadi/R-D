#!/usr/bin/env python3
"""Structural quality gate for the M.A.S.A. RD research framework."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
PAGE = ROOT / "framework.html"
DOC = ROOT / "docs" / "FRAMEWORK_15_MODULES.md"

def fail(message):
    print("FAIL:", message)
    sys.exit(1)

if not PAGE.is_file() or not DOC.is_file():
    fail("framework page or technical specification is missing")
html = PAGE.read_text(encoding="utf-8")
doc = DOC.read_text(encoding="utf-8")
# The module cards are generated from a JavaScript data array, so inspect its source.
module_ids = re.findall(r'\{n:"(\d{2})",title:', html)
equations = re.findall(r'eq:"', html)
if len(module_ids) != 15 or len(set(module_ids)) != 15:
    fail(f"expected 15 unique module records, found {len(module_ids)}")
if len(equations) != 15:
    fail(f"expected 15 module equation records, found {len(equations)}")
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
print(f"PASS: {len(module_ids)} unique modules, {len(equations)} equations, required sections and reference gateways.")
