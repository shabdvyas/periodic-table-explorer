#!/usr/bin/env python3
"""Periodic Table Explorer — look up elements by name, symbol or number.

Covers the first 40 elements with real atomic data (rounded).
Stdlib only. `python3 periodic_table_explorer.py --demo` for a demo.
"""
import argparse

# (number, symbol, name, atomic mass, group, category)
_RAW = [
    (1, "H", "Hydrogen", 1.008, 1, "Nonmetal"), (2, "He", "Helium", 4.003, 18, "Noble gas"),
    (3, "Li", "Lithium", 6.94, 1, "Alkali metal"), (4, "Be", "Beryllium", 9.012, 2, "Alkaline earth"),
    (5, "B", "Boron", 10.81, 13, "Metalloid"), (6, "C", "Carbon", 12.011, 14, "Nonmetal"),
    (7, "N", "Nitrogen", 14.007, 15, "Nonmetal"), (8, "O", "Oxygen", 15.999, 16, "Nonmetal"),
    (9, "F", "Fluorine", 18.998, 17, "Halogen"), (10, "Ne", "Neon", 20.180, 18, "Noble gas"),
    (11, "Na", "Sodium", 22.990, 1, "Alkali metal"), (12, "Mg", "Magnesium", 24.305, 2, "Alkaline earth"),
    (13, "Al", "Aluminium", 26.982, 13, "Post-transition metal"), (14, "Si", "Silicon", 28.085, 14, "Metalloid"),
    (15, "P", "Phosphorus", 30.974, 15, "Nonmetal"), (16, "S", "Sulfur", 32.06, 16, "Nonmetal"),
    (17, "Cl", "Chlorine", 35.45, 17, "Halogen"), (18, "Ar", "Argon", 39.948, 18, "Noble gas"),
    (19, "K", "Potassium", 39.098, 1, "Alkali metal"), (20, "Ca", "Calcium", 40.078, 2, "Alkaline earth"),
    (21, "Sc", "Scandium", 44.956, 3, "Transition metal"), (22, "Ti", "Titanium", 47.867, 4, "Transition metal"),
    (23, "V", "Vanadium", 50.942, 5, "Transition metal"), (24, "Cr", "Chromium", 51.996, 6, "Transition metal"),
    (25, "Mn", "Manganese", 54.938, 7, "Transition metal"), (26, "Fe", "Iron", 55.845, 8, "Transition metal"),
    (27, "Co", "Cobalt", 58.933, 9, "Transition metal"), (28, "Ni", "Nickel", 58.693, 10, "Transition metal"),
    (29, "Cu", "Copper", 63.546, 11, "Transition metal"), (30, "Zinc", "Zinc", 65.38, 12, "Transition metal"),
    (31, "Ga", "Gallium", 69.723, 13, "Post-transition metal"), (32, "Ge", "Germanium", 72.630, 14, "Metalloid"),
    (33, "As", "Arsenic", 74.922, 15, "Metalloid"), (34, "Se", "Selenium", 78.971, 16, "Nonmetal"),
    (35, "Br", "Bromine", 79.904, 17, "Halogen"), (36, "Kr", "Krypton", 83.798, 18, "Noble gas"),
    (37, "Rb", "Rubidium", 85.468, 1, "Alkali metal"), (38, "Sr", "Strontium", 87.62, 2, "Alkaline earth"),
    (39, "Y", "Yttrium", 88.906, 3, "Transition metal"), (40, "Zr", "Zirconium", 91.224, 4, "Transition metal"),
]
# Fix the Zn symbol typo in the raw table (kept readable above, corrected here).
_RAW[29] = (30, "Zn", "Zinc", 65.38, 12, "Transition metal")

ELEMENTS = [{"number": n, "symbol": s, "name": nm, "mass": m, "group": g, "category": c}
            for n, s, nm, m, g, c in _RAW]


def find(query):
    q = query.strip()
    if q.isdigit():
        return [e for e in ELEMENTS if e["number"] == int(q)]
    ql = q.lower()
    return [e for e in ELEMENTS if e["symbol"].lower() == ql or e["name"].lower() == ql
            or ql in e["name"].lower()]


def show(e):
    print(f"\n{e['name']} ({e['symbol']}) — atomic number {e['number']}")
    print(f"  Atomic mass : {e['mass']} u")
    print(f"  Group       : {e['group']}  |  Category: {e['category']}")
    print(f"  Protons     : {e['number']}  |  Electrons (neutral atom): {e['number']}")
    print(f"  Neutrons    : ~{round(e['mass']) - e['number']} (most common isotope)")


def by_category(category):
    return [e for e in ELEMENTS if category.lower() in e["category"].lower()]


def quiz_answer():
    import random
    random.seed(42)
    e = random.choice(ELEMENTS)
    return e


def demo():
    print("=== Periodic Table Explorer — Demo ===")
    print(f"Database: {len(ELEMENTS)} elements (atomic numbers 1–40)")
    for q in ("Fe", "8", "gold"):
        found = find(q)
        if found:
            show(found[0])
        else:
            print(f"\nNo element matches {q!r} in this 1–40 database.")
    print("\nNoble gases in the database:")
    for e in by_category("Noble gas"):
        print(f"  {e['number']:>2} {e['symbol']:<3} {e['name']}")
    e = quiz_answer()
    print(f"\nQuiz sample: which element has symbol {e['symbol']}? Answer: {e['name']} (#{e['number']})")


def main():
    ap = argparse.ArgumentParser(description="Look up chemical elements.")
    ap.add_argument("--find", help="Find by name, symbol or atomic number, e.g. Fe / 26 / iron")
    ap.add_argument("--category", help="List elements in a category, e.g. 'Noble gas'")
    ap.add_argument("--list", action="store_true", help="List all elements in the database")
    ap.add_argument("--demo", action="store_true", help="Run a non-interactive demo")
    args = ap.parse_args()
    if args.demo:
        demo()
    elif args.find:
        found = find(args.find)
        if not found:
            print(f"No element matches {args.find!r} (database covers atomic numbers 1–40).")
        for e in found:
            show(e)
    elif args.category:
        rows = by_category(args.category)
        if not rows:
            print(f"No elements in category {args.category!r}")
        for e in rows:
            print(f"{e['number']:>2} {e['symbol']:<3} {e['name']:<12} {e['mass']} u")
    elif args.list:
        for e in ELEMENTS:
            print(f"{e['number']:>2} {e['symbol']:<3} {e['name']:<12} {e['category']}")
    else:
        ap.print_help()
        print("\nTip: try --demo")


if __name__ == "__main__":
    main()
