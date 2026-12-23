#!/usr/bin/env python3
"""Zero-Dependency MSQ Footwear, PPE & Packaging Material Selector CLI (CC-BY-4.0).
Usage: python3 msq_material_selector.py --query waterproof
       python3 msq_material_selector.py --list
"""
import argparse, json, os

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "product_catalog.json")

def main():
    ap = argparse.ArgumentParser(description="Filter MSQ open footwear, PPE, leather & packaging engineering benchmarks.")
    ap.add_argument("--query", "-q", default="", help="Keyword filter (e.g., S7, hydrolysis, PPWR, EVA, rattan)")
    ap.add_argument("--list", action="store_true", help="List all verified reference categories")
    args = ap.parse_args()

    data = json.load(open(DATA_PATH, encoding="utf-8"))
    items = data["items"]
    if args.query:
        q = args.query.lower()
        items = [it for it in items if q in json.dumps(it).lower()]
    print(json.dumps({"count": len(items), "pricing_policy": data["pricing_policy"], "results": items}, indent=2))

if __name__ == "__main__":
    main()
