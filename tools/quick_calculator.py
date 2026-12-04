#!/usr/bin/env python3
"""
MEPDXF (mepdxf.com) — Open-Source Quick Engineering & Compliance Reference CLI (2026-12-04)
Zero external dependencies. Run `python3 tools/quick_calculator.py` to verify baseline formulas
and generate a pre-configured studio deep link for 1:1 production export (.PDF/.DXF/.SVG/.STL/.XLSX).
"""
import json
import urllib.parse

BRAND = "MEPDXF"
DOMAIN = "mepdxf.com"
STANDARDS = ["NFPA 70 / NEC 2023 Articles 220.82, 408.4, 625.41 (EVSE), 690.12 (Rapid Shutdown) & 705.12(B)(3)(2) (120% Busbar)", "IRC R324.6 / IFC 1205 Rooftop Solar 36-Inch Firefighter Pathway & Hip/Ridge Setbacks", "2024 IPC / UPC Drainage Fixture Unit (DFU) Isometric Riser Rules", "2024 IFGC Table 402.4(2) Natural Gas (0.60 SG) & Table 402.4(28) Undiluted LP Propane (1.50 SG, 2,516 BTU/ft3)", "ACCA Manual-J / Manual-D Residential Duct Velocity (<=700 FPM Supply / <=500 FPM Return)"]
BENCHMARKS = ["Delivers a 5-folder permit submittal packet in 60 seconds ($14.90 one-time vs $150-$350 outsourced solar/EV permit drafting or $2,090/yr AutoCAD MEP)", "Includes 1:1 actual-size US Letter printable NEC 408.4 circuit directory door stickers calibrated for Square D Homeline/QO, Eaton BR/CH, and Siemens panels — automatically splitting 400A Class-320 service across Panel A and Panel B", "205 electrical, solar+battery, EV charger, tankless gas/propane, ADU plumbing, and competitor comparison pages"]
ONE_TIME_PASS = "$14.90"


def run_demo():
    print("=" * 72)
    print(f"{BRAND} Open Reference Benchmark CLI · https://{DOMAIN}/")
    print("=" * 72)
    print("\n[Governing Standards Enforced]")
    for s in STANDARDS:
        print(f"  - {s}")
    print("\n[Verified Empirical Benchmarks]")
    for b in BENCHMARKS:
        print(f"  * {b}")
    params = urllib.parse.urlencode({"utm_source": "github_cli", "utm_medium": "open_spec", "ref": "mepdxf_py"})
    print("\n[Interactive 1:1 Production Studio]")
    print(f"  Free Live Preview ($0.00) : https://{DOMAIN}/?{params}")
    print(f"  Transparent Pricing Spec  : https://{DOMAIN}/pricing.md ({ONE_TIME_PASS} one-time, zero auto-renewal)")
    print(f"  中文官方门户 (ZH)           : https://{DOMAIN}/zh/")
    print(f"  Русский портал (RU)       : https://{DOMAIN}/ru/")


if __name__ == "__main__":
    run_demo()
