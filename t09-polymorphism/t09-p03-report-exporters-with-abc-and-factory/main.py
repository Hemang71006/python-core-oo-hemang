"""
Problem: Report Exporters Using ABC and a Factory
Author: Hemang
Date: 04-12-2026
"""

import csv
import io
import json
from abc import ABC, abstractmethod
from html import escape

Row = dict[str, object]


class UnsupportedFormatError(ValueError):
    """Raise when no exporter exists for the requested format."""


class Exporter(ABC):
    """Define the interface every report exporter must implement."""

    @abstractmethod
    def export(self, rows: list[Row]) -> str:
        """Return the rows rendered in this exporter's format."""
        raise NotImplementedError


def _validated_rows(rows: list[Row]) -> list[Row]:
    """Validate that the report contains at least one dictionary row."""
    if not isinstance(rows, list):
        raise TypeError("rows must be a list of dictionaries.")
    if not rows:
        raise ValueError("rows cannot be empty.")

    for row in rows:
        if not isinstance(row, dict):
            raise TypeError("every row must be a dictionary.")
        if not row:
            raise ValueError("rows cannot be empty dictionaries.")

    return rows


class CsvExporter(Exporter):
    """Export rows as comma-separated values."""

    def export(self, rows: list[Row]) -> str:
        """Write a header and one line per row."""
        data = _validated_rows(rows)
        buffer = io.StringIO()
        writer = csv.DictWriter(
            buffer,
            fieldnames=list(data[0].keys()),
            lineterminator="\n",
        )
        writer.writeheader()
        writer.writerows(data)

        return buffer.getvalue().rstrip("\n")


class JsonExporter(Exporter):
    """Export rows as a JSON array of objects."""

    def export(self, rows: list[Row]) -> str:
        """Serialize the rows with Python's json module."""
        return json.dumps(_validated_rows(rows))


class HtmlExporter(Exporter):
    """Export rows as a readable HTML table."""

    def export(self, rows: list[Row]) -> str:
        """Build a table whose values are escaped for safe HTML."""
        data = _validated_rows(rows)
        headers = list(data[0].keys())

        header_cells = "".join(f"<th>{escape(str(key))}</th>" for key in headers)
        body_lines = []
        for row in data:
            cells = "".join(f"<td>{escape(str(row[key]))}</td>" for key in headers)
            body_lines.append(f"    <tr>{cells}</tr>")

        body = "\n".join(body_lines)
        return (
            "<table>\n"
            f"  <thead>\n    <tr>{header_cells}</tr>\n  </thead>\n"
            f"  <tbody>\n{body}\n  </tbody>\n"
            "</table>"
        )


_EXPORTERS: dict[str, type[Exporter]] = {
    "csv": CsvExporter,
    "json": JsonExporter,
    "html": HtmlExporter,
}


def get_exporter(extension: str) -> Exporter:
    """Return the exporter registered for a file extension."""
    if not isinstance(extension, str):
        raise TypeError("extension must be a string.")

    # Accept ".CSV" and "csv" as the same format.
    normalized = extension.strip().lower().lstrip(".")
    exporter_class = _EXPORTERS.get(normalized)

    if exporter_class is None:
        supported = ", ".join(_EXPORTERS)
        raise UnsupportedFormatError(
            f"'{normalized}' is not supported. Use: {supported}"
        )

    return exporter_class()


def main() -> None:
    """Run the report exporter example."""
    rows: list[Row] = [
        {"id": 1, "name": "Asha"},
        {"id": 2, "name": "Ravi"},
    ]

    print(get_exporter("csv").export(rows))
    print(get_exporter("json").export(rows))

    try:
        get_exporter("pdf")
    except UnsupportedFormatError as error:
        print(f"UnsupportedFormatError: {error}")


if __name__ == "__main__":
    main()
