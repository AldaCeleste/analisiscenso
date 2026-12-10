"""Exporta las tablas de la planilla a una estructura JS para el tablero local."""

from __future__ import annotations

import json
from pathlib import Path

from openpyxl import load_workbook


BASE_DIR = Path(__file__).resolve().parent
SOURCE = BASE_DIR / "datos_censo_2022.xlsx"
OUTPUT = BASE_DIR / "censo_data.js"
SECTION_KEYS = (
    "inicio",
    "totales",
    "provincias",
    "cocina",
    "servicios",
    "catamarcaPais",
    "densidadInternet",
    "censos",
    "mayores65",
    "saludSexo",
    "educacion",
    "nivelEducativo",
    "edades",
    "departamentos",
)


def find_header(rows: list[tuple[object, ...]], sheet_name: str) -> int:
    """Encuentra la primera fila tabular con encabezados de texto."""
    for index, row in enumerate(rows[:12]):
        values = [value for value in row if value is not None]
        if len(values) < 2 or not all(isinstance(value, str) for value in values):
            continue
        first = values[0].strip().lower()
        if first.startswith(("fuente", "nota", "gráficos", "datos para", "hoja")):
            continue
        return index
    raise ValueError(f"No se encontró la fila de encabezados en {sheet_name!r}")


def main() -> None:
    workbook = load_workbook(SOURCE, data_only=True, read_only=True)
    if len(workbook.worksheets) != len(SECTION_KEYS):
        raise ValueError(
            f"Se esperaban {len(SECTION_KEYS)} hojas y se encontraron "
            f"{len(workbook.worksheets)}"
        )

    data: dict[str, dict[str, object]] = {}
    for sheet_index, worksheet in enumerate(workbook.worksheets):
        rows = list(worksheet.iter_rows(values_only=True))
        title = next(
            (str(row[0]).strip() for row in rows if row and row[0] is not None),
            "",
        )
        section: dict[str, object] = {
            "title": title,
            "headers": [],
            "rows": [],
            "source": "",
            "note": "",
        }

        for row in rows:
            if not row or row[0] is None:
                continue
            first = str(row[0]).strip()
            if first.lower().startswith("fuente:"):
                section["source"] = first[7:].strip()
            elif first.lower().startswith("nota:"):
                section["note"] = first[5:].strip()

        if sheet_index:
            header_index = find_header(rows, worksheet.title)
            headers = [
                str(value).strip() if value is not None else ""
                for value in rows[header_index]
            ]
            section["headers"] = headers
            records = []
            for row in rows[header_index + 1 :]:
                if not row or row[0] is None:
                    continue
                records.append(
                    {
                        header: row[column]
                        for column, header in enumerate(headers)
                        if header
                    }
                )
            section["rows"] = records

        data[SECTION_KEYS[sheet_index]] = section

    workbook.close()
    output = "window.CENSO_DATA = " + json.dumps(
        data, ensure_ascii=False, separators=(",", ":")
    ) + ";\n"
    OUTPUT.write_text(output, encoding="utf-8", newline="\n")
    print(f"Actualizado: {OUTPUT.name} ({OUTPUT.stat().st_size:,} bytes)")


if __name__ == "__main__":
    main()
