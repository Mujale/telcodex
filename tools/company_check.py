#!/usr/bin/env python3
"""Scan site files for company/vendor names and for embedded or hotlinked images.

Scans *.html, *.md, *.svg, *.json, *.xml, *.js, *.css, *.toml, *.txt under the site root
(skipping tools/, .agents/, .kiro/, .git/, working files and the Google verification file).
Allowed: 'Google AdSense', 'Google Funding Choices', 'Google Analytics', 'Google Tag',
'Google Search', 'Google Fonts', Netlify, GitHub (infrastructure / ad-network mentions).
Note: the source features files list companies as proposers; those names must never be copied.

Image checks: no <img>/markdown image/CSS url()/SVG <image> with an http(s) or data: source,
and no raster files in images/ other than the site's own logo/OG assets.
Exit 1 on any finding.
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMES = [
    "Ericsson", "Nokia", "Huawei", "Qualcomm", "Samsung", "ZTE", "Vodafone", "Intel", "LG",
    "Apple", "China Mobile", "China Unicom", "China Telecom", "NTT", "DOCOMO", "Orange",
    "Deutsche Telekom", "Telefonica", "Telef\u00f3nica", "Verizon", "AT&T", "T-Mobile", "KDDI", "SoftBank",
    "SK Telecom", "KT Corp", "Xiaomi", "OPPO", "vivo", "Lenovo", "Motorola", "MediaTek", "Sony",
    "Interdigital", "InterDigital", "CATT", "CMCC", "Fraunhofer", "Sharp", "Panasonic", "Cisco",
    "Ciena", "Rakuten", "Telstra", "Orange", "Bosch", "Philips", "Sierra Wireless", "Thales", "Airbus",
    "Spreadtrum", "UNISOC", "Honor", "Tencent", "Alibaba", "Microsoft", "Amazon", "Meta Platforms",
    "Facebook", "Dell", "HPE", "Juniper", "NEC", "Fujitsu", "Hitachi", "Toyota", "Ford", "BMW",
    "Volkswagen", "Mavenir", "Viavi", "Keysight", "Rohde", "Anritsu", "Ofinno", "Lenovo", "Google",
]
CASE_SENSITIVE_ONLY = {"LG", "Apple", "Orange", "Intel", "Meta Platforms", "Sharp", "Honor", "vivo",
                       "Dell", "Ford", "Sony", "Philips", "Bosch", "NEC", "Amazon", "Microsoft"}
ALLOW = re.compile(r"Google (AdSense|Funding Choices|Analytics|Tag Manager|Search|Fonts|Consent Mode|Ads)", re.I)
AD_DISCLOSURE = {"privacypolicy.md", "cookiepolicy.md", "termsandconditions.md"}
SKIP_DIRS = {"tools", ".agents", ".kiro", ".git", "node_modules", "__pycache__"}
SKIP_FILES = {"ad_supported_website_policies.md", "prompts.txt", "backlog.xlsx", "ads.txt", "netlify.toml",
              "robots.txt"}  # robots.txt must name vendor crawler tokens (Google-Extended etc.)
EXTS = (".html", ".md", ".svg", ".json", ".xml", ".js", ".css", ".txt", ".toml", ".webmanifest")
RASTER_OK = re.compile(r"(logo|og-|og_|favicon|apple-touch|icon)", re.I)


def files():
    for dp, dn, fn in os.walk(ROOT):
        dn[:] = [d for d in dn if d not in SKIP_DIRS]
        for f in fn:
            if f in SKIP_FILES or f.startswith("google04"):
                continue
            yield os.path.join(dp, f)


def strip_code(path, t):
    # script/style bodies in html are code; vendor names there (e.g. AdSense) are checked too, keep them
    return t


def main():
    pats = []
    for n in sorted(set(NAMES), key=len, reverse=True):
        flag = 0 if n in CASE_SENSITIVE_ONLY or n.isupper() else re.I
        if n in ("Google",):
            flag = 0
        pats.append((n, re.compile(r"(?<![A-Za-z0-9])" + re.escape(n) + r"(?![A-Za-z0-9])", flag)))
    findings = []
    n_files = 0
    for p in files():
        rel = os.path.relpath(p, ROOT)
        low = p.lower()
        if low.endswith((".png", ".jpg", ".jpeg", ".gif", ".webp", ".bmp", ".ico")) and not RASTER_OK.search(os.path.basename(p)):
            findings.append(f"{rel}: unexpected raster image (possible copied figure)")
        if not low.endswith(EXTS):
            continue
        n_files += 1
        try:
            t = open(p, encoding="utf-8", errors="replace").read()
        except OSError:
            continue
        t_ok = ALLOW.sub("", t)
        for name, rx in pats:
            # AdSense requires the privacy/cookie policies to name Google as the third-party ad vendor
            if name == "Google" and os.path.basename(p) in AD_DISCLOSURE:
                continue
            for m in rx.finditer(t_ok):
                ctx = t_ok[max(0, m.start() - 40):m.end() + 40].replace("\n", " ")
                findings.append(f"{rel}: company name '{name}' ... {ctx}")
                break
        if low.endswith((".html", ".md", ".svg", ".css")):
            for u in re.findall(r"<img\b[^>]*\bsrc=\"([^\"]+)\"", t) + re.findall(r"!\[[^\]]*\]\(([^)\s]+)", t) \
                    + re.findall(r"url\(\s*['\"]?([^)'\"]+)", t) + re.findall(r"<image\b[^>]*href=\"([^\"]+)\"", t):
                if re.match(r"^(https?:)?//", u) or u.startswith("data:"):
                    findings.append(f"{rel}: external/embedded image source {u[:80]}")
            if low.endswith(".svg") and re.search(r"<image\b", t):
                findings.append(f"{rel}: SVG contains <image>")
    for f in findings:
        print("  " + f)
    print(f"company_check: {n_files} text files scanned, {len(findings)} finding(s)")
    sys.exit(1 if findings else 0)


if __name__ == "__main__":
    main()
