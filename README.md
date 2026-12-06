# Book Wise — requirements-based starter

This is a fresh copy of the original procedural-menu starter. It intentionally
leaves algorithm and data-structure selection to the student. TODO comments
specify expected behaviour, not how to implement it. Brute-force baselines
are retained because the assessment requires comparison against them.

## Run the starter

1. Extract the archive.
2. Place your existing `best_books.csv` beside `main.py`.
3. Open the BookWise folder in VS Code and run `python main.py`.

The starter loads up to 20 records and displays the menu. Search and
recommendation methods are unfinished. Numerical conversion, publication
year extraction, data preparation and validation are also unfinished.
Use the full dataset when testing at scale.

## Development tasks

| TODO | Area |
| --- | --- |
| 01–03 | Book data and CSV loading |
| 04–07 | Exact-match queries and book ID lookup |
| 08–12 | Numerical range queries |
| 13–16 | Similarity recommendations and Top-K results |
| 17–20 | Performance measurement and comparison |
| 21–24 | Application integration and user interaction |
| 25–28 | Testing and result verification |

The preparation and helper methods are optional structural placeholders.
Adapt, combine or remove them as appropriate for your own chosen design.
The menu-facing `search`, `recommend` and loader interfaces are retained.

## Documentation

Independently evaluate alternatives, justify your algorithm and data-structure
choices, analyse time and space complexity, and report measured performance.
Document usage, testing, limitations and AI assistance in accordance with
the assessment brief. Do not treat this starter as a completed solution.

The original CSV and Git history are not included. Keep your existing working
project separate; this archive is a starter, not an update to your current code.
