# officeparser joins numbers stacked in a PDF table cell

When a PDF table cell holds numbers drawn on separate lines, officeparser 8.9.0 joins them into one number. A cell showing `14`, `13` and `13` on three lines comes out as `141313`, both in `cell.text` and in the text and chunks generators. The paragraph inside the cell still has three runs with their own baselines, so the line breaks are known when the cell text is assembled. Numbers drawn on one line are fine.

## Reproduction

```sh
npm install
npm run repro
```

Output:

```text
| Subject | Questions |
| Physics Chemistry Biology | 141313 |
| Same line | 123456 |
Cell: "141313"
Runs: [ [ '14', 79 ], [ '13', 90.5 ], [ '13', 102 ] ]
```

`stacked-counts.pdf` is a 948-byte synthetic page with one ruled table. `python3 make-fixture.py` writes it again.

## Expected

```text
| Physics Chemistry Biology | 14 13 13 |
| Same line | 123456 |
```

Or the three numbers one per line.

## Actual

The cell's paragraph text is the runs concatenated with nothing between them, even though their baselines differ by 11.5 pt. The same happens with `ignorePageGeometry: true`.

A real case: the question-count tables on page 50 of the [2025 YKS candidate guide](https://dokuman.osym.gov.tr/pdfdokuman/2025/YKS/kilavuz11062025.pdf) read `141313`, `1111126`, `24106` and `40 5555 40 776` instead of 14/13/13, 11/11/12/6, 24/10/6 and 5/5/5/5, 7/7/6.

## Environment

officeparser 8.9.0 (latest), Node 24.22 and 26, macOS arm64.

Reported upstream: https://github.com/harshankur/officeParser/issues/170
