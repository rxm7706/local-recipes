#!/usr/bin/env python3
"""
tokens-to-potx.py — emit a minimal .potx template from tokens.json.

Usage:
    python scripts/tokens-to-potx.py  tokens/tokens.json  out/brand.potx
    python scripts/tokens-to-potx.py  tokens/tokens.pptx.json  out/brand.potx

Accepts either the flat merged shape (keys like --accent, --font-sans) or
the PPT-idiomatic shape (clrScheme/fontScheme). Produces a PowerPoint
template containing: a theme1.xml with the 12 scheme colors + font pair,
one blank slideMaster, one blank slideLayout, a presentation.xml wiring
them together, and the minimal _rels/[Content_Types].xml skeleton.

The output opens in PowerPoint and Keynote; pick it as "Design → Theme"
and all slides adopt the palette. It is intentionally minimal — no
layout slides beyond a blank master. For a real design system you'll
extend this (title slide, content slide, etc.) but the theme XML alone
carries 100% of the color/font round-trip with Figma and the deck.

Zero external deps — stdlib zipfile only.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import zipfile
from pathlib import Path


# ── CSS → PPT reverse mapping ─────────────────────────────────────────
DEFAULT_CSS_TO_PPTX = {
    "--ink":         "tx1",
    "--ink2":        "tx2",
    "--muted":       "accent5",
    "--line":        "accent6",
    "--bg":          "bg1",
    "--paper":       "bg2",
    "--accent":      "accent1",
    "--green":       "accent2",
    "--red":         "accent3",
    "--amber":       "accent4",
}

HEX_RE = re.compile(r"#([0-9A-Fa-f]{6})")


def extract_first_family(stack: str) -> str:
    # "Inter", -apple-system, ...  → Inter
    first = stack.split(",", 1)[0].strip().strip('"').strip("'")
    return first or "Calibri"


def tokens_to_theme(tokens: dict, name: str) -> tuple[dict, dict]:
    """Return (clrScheme_dict, fontScheme_dict) normalised for XML output."""
    if "clrScheme" in tokens or "fontScheme" in tokens:
        clr = dict(tokens.get("clrScheme", {}))
        fnt = dict(tokens.get("fontScheme", {}))
    else:
        clr = {}
        for css_key, ppt_key in DEFAULT_CSS_TO_PPTX.items():
            val = tokens.get(css_key)
            if not val:
                continue
            m = HEX_RE.search(val)
            if m:
                clr[ppt_key] = m.group(1).upper()
        # Standard defaults for slots the deck doesn't expose.
        clr.setdefault("hlink", clr.get("accent1", "0563C1"))
        clr.setdefault("folHlink", clr.get("accent3", "954F72"))
        fnt = {
            "majorFont": {"latin": extract_first_family(tokens.get("--font-serif", "Calibri"))},
            "minorFont": {"latin": extract_first_family(tokens.get("--font-sans", "Calibri"))},
        }
    clr.setdefault("name", name)
    fnt.setdefault("name", name)
    return clr, fnt


# ── XML templates ────────────────────────────────────────────────────
# These are stable OOXML skeletons. The only dynamic bits are the theme
# values slotted into theme1.xml.

def render_theme_xml(clr: dict, fnt: dict, name: str) -> str:
    def c(key, hex_val):
        return f'<a:{key}><a:srgbClr val="{hex_val}"/></a:{key}>'
    major = fnt.get("majorFont", {}).get("latin", "Calibri")
    minor = fnt.get("minorFont", {}).get("latin", "Calibri")
    clr_name = clr.get("name", name)
    fnt_name = fnt.get("name", name)
    # OOXML ordering: dk1/lt1/dk2/lt2 then accent1..6 then hlink/folHlink.
    # We store tx/bg in the tokens; map back to dk/lt on write.
    color_xml = "".join([
        c("dk1", clr.get("tx1", "000000")),
        c("lt1", clr.get("bg1", "FFFFFF")),
        c("dk2", clr.get("tx2", "44546A")),
        c("lt2", clr.get("bg2", "E7E6E6")),
        c("accent1", clr.get("accent1", "4472C4")),
        c("accent2", clr.get("accent2", "ED7D31")),
        c("accent3", clr.get("accent3", "A5A5A5")),
        c("accent4", clr.get("accent4", "FFC000")),
        c("accent5", clr.get("accent5", "5B9BD5")),
        c("accent6", clr.get("accent6", "70AD47")),
        c("hlink",   clr.get("hlink",   "0563C1")),
        c("folHlink",clr.get("folHlink","954F72")),
    ])
    return f"""<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<a:theme xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" name="{name}">
  <a:themeElements>
    <a:clrScheme name="{clr_name}">{color_xml}</a:clrScheme>
    <a:fontScheme name="{fnt_name}">
      <a:majorFont>
        <a:latin typeface="{major}"/>
        <a:ea typeface=""/>
        <a:cs typeface=""/>
      </a:majorFont>
      <a:minorFont>
        <a:latin typeface="{minor}"/>
        <a:ea typeface=""/>
        <a:cs typeface=""/>
      </a:minorFont>
    </a:fontScheme>
    <a:fmtScheme name="Office">
      <a:fillStyleLst>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
      </a:fillStyleLst>
      <a:lnStyleLst>
        <a:ln w="6350" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
        <a:ln w="12700" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
        <a:ln w="19050" cap="flat" cmpd="sng" algn="ctr"><a:solidFill><a:schemeClr val="phClr"/></a:solidFill></a:ln>
      </a:lnStyleLst>
      <a:effectStyleLst>
        <a:effectStyle><a:effectLst/></a:effectStyle>
        <a:effectStyle><a:effectLst/></a:effectStyle>
        <a:effectStyle><a:effectLst/></a:effectStyle>
      </a:effectStyleLst>
      <a:bgFillStyleLst>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
        <a:solidFill><a:schemeClr val="phClr"/></a:solidFill>
      </a:bgFillStyleLst>
    </a:fmtScheme>
  </a:themeElements>
</a:theme>
"""


CONTENT_TYPES_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/ppt/presentation.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.template.main+xml"/>
  <Override PartName="/ppt/slideMasters/slideMaster1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideMaster+xml"/>
  <Override PartName="/ppt/slideLayouts/slideLayout1.xml" ContentType="application/vnd.openxmlformats-officedocument.presentationml.slideLayout+xml"/>
  <Override PartName="/ppt/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
</Types>
"""

ROOT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="ppt/presentation.xml"/>
</Relationships>
"""

PRESENTATION_XML = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:presentation xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
                xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
                xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
                saveSubsetFonts="1">
  <p:sldMasterIdLst><p:sldMasterId id="2147483648" r:id="rId1"/></p:sldMasterIdLst>
  <p:sldIdLst/>
  <p:sldSz cx="12192000" cy="6858000" type="screen16x9"/>
  <p:notesSz cx="6858000" cy="9144000"/>
</p:presentation>
"""

PRESENTATION_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="slideMasters/slideMaster1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="theme/theme1.xml"/>
</Relationships>
"""

SLIDE_MASTER = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldMaster xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:cSld>
    <p:bg><p:bgRef idx="1001"><a:schemeClr val="bg1"/></p:bgRef></p:bg>
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    </p:spTree>
  </p:cSld>
  <p:clrMap bg1="lt1" tx1="dk1" bg2="lt2" tx2="dk2" accent1="accent1" accent2="accent2" accent3="accent3" accent4="accent4" accent5="accent5" accent6="accent6" hlink="hlink" folHlink="folHlink"/>
  <p:sldLayoutIdLst><p:sldLayoutId id="2147483649" r:id="rId1"/></p:sldLayoutIdLst>
  <p:txStyles/>
</p:sldMaster>
"""

SLIDE_MASTER_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideLayout" Target="../slideLayouts/slideLayout1.xml"/>
  <Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme" Target="../theme/theme1.xml"/>
</Relationships>
"""

SLIDE_LAYOUT = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<p:sldLayout xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
             xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main"
             type="blank" preserve="1">
  <p:cSld name="Blank">
    <p:spTree>
      <p:nvGrpSpPr><p:cNvPr id="1" name=""/><p:cNvGrpSpPr/><p:nvPr/></p:nvGrpSpPr>
      <p:grpSpPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="0" cy="0"/><a:chOff x="0" y="0"/><a:chExt cx="0" cy="0"/></a:xfrm></p:grpSpPr>
    </p:spTree>
  </p:cSld>
  <p:clrMapOvr><a:masterClrMapping/></p:clrMapOvr>
</p:sldLayout>
"""

SLIDE_LAYOUT_RELS = """<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/slideMaster" Target="../slideMasters/slideMaster1.xml"/>
</Relationships>
"""


def build_potx(tokens: dict, out_path: Path, name: str) -> None:
    clr, fnt = tokens_to_theme(tokens, name)
    theme_xml = render_theme_xml(clr, fnt, name)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out_path, "w", zipfile.ZIP_DEFLATED) as z:
        z.writestr("[Content_Types].xml", CONTENT_TYPES_XML)
        z.writestr("_rels/.rels", ROOT_RELS)
        z.writestr("ppt/presentation.xml", PRESENTATION_XML)
        z.writestr("ppt/_rels/presentation.xml.rels", PRESENTATION_RELS)
        z.writestr("ppt/theme/theme1.xml", theme_xml)
        z.writestr("ppt/slideMasters/slideMaster1.xml", SLIDE_MASTER)
        z.writestr("ppt/slideMasters/_rels/slideMaster1.xml.rels", SLIDE_MASTER_RELS)
        z.writestr("ppt/slideLayouts/slideLayout1.xml", SLIDE_LAYOUT)
        z.writestr("ppt/slideLayouts/_rels/slideLayout1.xml.rels", SLIDE_LAYOUT_RELS)


def main(argv: list[str]) -> int:
    ap = argparse.ArgumentParser(description="Emit a .potx template from tokens.json.")
    ap.add_argument("tokens", type=Path, help="Input tokens.json (flat or PPT shape)")
    ap.add_argument("out", type=Path, help="Output .potx path")
    ap.add_argument("--name", default=None, help="Theme name (default: derived from file)")
    args = ap.parse_args(argv)

    if not args.tokens.exists():
        print(f"error: {args.tokens} does not exist", file=sys.stderr)
        return 2
    tokens = json.loads(args.tokens.read_text(encoding="utf-8"))
    name = args.name or (tokens.get("_meta", {}).get("name") or args.tokens.stem)
    build_potx(tokens, args.out, name)
    print(f"wrote {args.out}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
