# T09-P03: Report Exporters Using ABC and a Factory

## Difficulty

Hard

## Industry Scenario

A reporting service must export the same rows as CSV, JSON or HTML depending on
what the client requests. New formats are requested every quarter, so the
reporting code cannot keep growing a chain of format checks.

## Problem Statement

Define an abstract `Exporter` with `export(rows) -> str` and implement
`CsvExporter`, `JsonExporter` and `HtmlExporter`. Write `get_exporter()` to
return the exporter for a file extension, and raise `UnsupportedFormatError`
for anything else.

## Requirements

- `Exporter` is an abstract base class and cannot be instantiated directly.
- Every concrete exporter implements `export(rows)`.
- CSV output uses `csv.DictWriter` and includes a header row.
- JSON output uses Python's `json` module and matches the compact one-line
  format.
- HTML output builds a readable table with safely escaped values.
- `get_exporter()` supports `csv`, `json` and `html`.
- Extensions are matched case-insensitively and an optional leading dot is
  ignored.
- Unsupported formats raise `UnsupportedFormatError` with the list of supported
  formats in the message.

## Concepts Learned

- Abstract base classes with `abc.ABC` and `@abstractmethod`
- Enforcing an interface at object creation time
- Factory functions that return the correct implementation
- Extension-by-registration instead of `if/elif` chains
- Generating CSV, JSON and HTML with the standard library

## Implementation Explanation

`Exporter` declares the abstract `export()` method. Because it inherits from
`ABC`, Python refuses to instantiate it, and any subclass that forgets
`export()` also stays abstract. All three concrete exporters therefore expose
exactly the same interface.

`get_exporter()` is a factory. It normalizes the extension and looks the class
up in a dictionary:

```python
_EXPORTERS = {"csv": CsvExporter, "json": JsonExporter, "html": HtmlExporter}
```

The factory never knows how export works; it only chooses which object to
create. `main()` then calls `export()` through the abstract interface:

```python
get_exporter("csv").export(rows)
```

`CsvExporter` uses `csv.DictWriter` with `lineterminator="\n"` so the output has
clean line breaks on every platform. `JsonExporter` uses `json.dumps()` with
its default compact separators. `HtmlExporter` escapes every header and cell
with `html.escape()` before placing it in the table, which prevents injected
markup from breaking the page.

Because the exporters live in one dictionary, a new PDF exporter means adding
one class and one dictionary entry. The factory logic itself does not change.

## Sample Input

```python
rows = [
    {"id": 1, "name": "Asha"},
    {"id": 2, "name": "Ravi"},
]

get_exporter("csv").export(rows)
get_exporter("json").export(rows)
get_exporter("pdf")
```

## Sample Output

```text
id,name
1,Asha
2,Ravi
[{"id": 1, "name": "Asha"}, {"id": 2, "name": "Ravi"}]
UnsupportedFormatError: 'pdf' is not supported. Use: csv, json, html
```

The HTML exporter is also available through `get_exporter("html")` and returns
a `<table>` with a header row and one row per record.

## How to Run

From this problem folder:

```powershell
python main.py
```
