# Periodic Table Explorer

![Python](https://img.shields.io/badge/Python-3.8%2B-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Platform](https://img.shields.io/badge/Platform-Terminal-lightgrey)

Look up chemical elements by name, symbol or atomic number — with atomic mass, group, category and neutron count.

## Features

- 40 elements (atomic numbers 1–40) with real atomic data
- Search by name, symbol or atomic number
- List elements by category (e.g. Noble gas, Halogen, Alkali metal)
- Full list view and a sample quiz question in demo mode

## How to Run

```bash
python3 periodic_table_explorer.py --demo
python3 periodic_table_explorer.py --find Fe
python3 periodic_table_explorer.py --find 8
python3 periodic_table_explorer.py --category "Noble gas"
python3 periodic_table_explorer.py --list
```

## Example Output

```
=== Periodic Table Explorer — Demo ===
Database: 40 elements (atomic numbers 1–40)

Iron (Fe) — atomic number 26
  Atomic mass : 55.845 u
  Group       : 8  |  Category: Transition metal
  Protons     : 26  |  Electrons (neutral atom): 26
  Neutrons    : ~30 (most common isotope)

Noble gases in the database:
  2 He  Helium
  10 Ne Neon
  18 Ar Argon
  36 Kr Krypton
```

## Author

**Shabd Vyas** — Junior AI Engineer
