"""Build the Power BI project from the notebook's defence CSV exports."""

import base64
import csv
import json
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROJECT = ROOT / "powerbi"
NAME = "Beyond Grades"
REPORT = PROJECT / f"{NAME}.Report"
MODEL = PROJECT / f"{NAME}.SemanticModel"
SCHEMA = "https://developer.microsoft.com/json-schemas/fabric"
PBIR = "item/report/definition"


def write_json(path, value, schema=None):
    path.parent.mkdir(parents=True, exist_ok=True)
    if schema:
        value = {"$schema": f"{SCHEMA}/{schema}/schema.json", **value}
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def import_table(name, filename, fields):
    with (ROOT / "tables" / filename).open(encoding="utf-8-sig", newline="") as file:
        rows = [[row[source] for source, _, _ in fields] for row in csv.DictReader(file)]
    compressor = zlib.compressobj(wbits=-zlib.MAX_WBITS)
    compressed = compressor.compress(json.dumps(rows).encode()) + compressor.flush()
    payload = base64.b64encode(compressed).decode()
    names = json.dumps([label for _, label, _ in fields], ensure_ascii=False)
    m_types = {"string": "type text", "int64": "Int64.Type", "double": "type number"}
    conversions = ", ".join(f'{{"{label}", {m_types[dtype]}}}' for _, label, dtype in fields)
    columns = [
        {"name": label, "dataType": dtype, "sourceColumn": label, "summarizeBy": "none",
         **({"formatString": "0.00"} if dtype == "double" else {})}
        for _, label, dtype in fields
    ]
    return {"name": name, "columns": columns, "partitions": [{
        "name": name, "mode": "import", "source": {"type": "m", "expression": [
            "let",
            f'    Rows = Json.Document(Binary.Decompress(Binary.FromText("{payload}", '
            "BinaryEncoding.Base64), Compression.Deflate)),",
            f"    Source = Table.FromRows(Rows, {{{names[1:-1]}}}),",
            f'    Typed = Table.TransformColumnTypes(Source, {{{conversions}}}, "en-US")',
            "in Typed",
        ]},
    }]}


def column(table, name, aggregate=False):
    field = {"Column": {"Expression": {"SourceRef": {"Entity": table}}, "Property": name}}
    if aggregate:
        return {
            "field": {"Aggregation": {"Expression": field, "Function": 0}},
            "queryRef": f"Sum({table}.{name})", "nativeQueryRef": f"Sum of {name}",
        }
    return {"field": field, "queryRef": f"{table}.{name}", "nativeQueryRef": name, "active": True}


def literal(value):
    return {"expr": {"Literal": {"Value": value}}}


def visual(page, name, kind, title, roles, box, *, labels=False, sort=None):
    x, y, width, height = box
    order = 1000 if y >= 400 else 0
    query = {"queryState": {role: {"projections": projections} for role, projections in roles.items()}}
    if sort:
        query["sortDefinition"] = {"sort": [{"field": sort["field"], "direction": "Descending"}]}
    spec = {
        "visualType": kind, "query": query, "drillFilterOtherVisuals": True,
        "visualContainerObjects": {"title": [{"properties": {
            "show": literal("true"), "text": literal(f"'{title}'"), "fontSize": literal("17D"),
        }}]},
    }
    if labels:
        spec["objects"] = {"labels": [{"properties": {"show": literal("true")}}]}
    write_json(page / "visuals" / name / "visual.json", {
        "name": name,
        "position": {"x": x, "y": y, "z": order, "width": width, "height": height, "tabOrder": order},
        "visual": spec,
    }, f"{PBIR}/visualContainer/2.9.0")


def build():
    attendance, adjusted, blocks = "Attendance", "Adjusted associations", "Block contribution"
    tables = [
        import_table(attendance, "defence_attendance.csv", [
            ("Point", "Point", "int64"), ("Attendance", "Attendance (%)", "int64"),
            ("Exam_Score", "Exam score (points)", "int64"), ("Student_Count", "Records per point", "int64"),
        ]),
        import_table(adjusted, "defence_contrasts.csv", [
            ("Contrast", "Contrast", "string"), ("coef", "Estimate (points)", "double"),
            ("ci_low", "95% CI lower", "double"), ("ci_high", "95% CI upper", "double"),
        ]),
        import_table(blocks, "defence_blocks.csv", [
            ("Block", "Factor group", "string"), ("R2_Loss_PP", "R² loss (percentage points)", "double"),
        ]),
    ]
    write_json(PROJECT / f"{NAME}.pbip", {
        "version": "1.0", "artifacts": [{"report": {"path": REPORT.name}}],
        "settings": {"enableAutoRecovery": True},
    }, "pbip/pbipProperties/1.0.0")
    write_json(REPORT / "definition.pbir", {
        "version": "4.0", "datasetReference": {"byPath": {"path": f"../{MODEL.name}"}},
    }, "item/report/definitionProperties/2.0.0")
    write_json(MODEL / "definition.pbism", {"version": "1.0"}, "item/semanticModel/definitionProperties/1.0.0")
    write_json(MODEL / "model.bim", {
        "name": NAME, "compatibilityLevel": 1601, "model": {
            "culture": "en-US", "sourceQueryCulture": "en-US", "defaultPowerBIDataSourceVersion": "powerBI_V3",
            "tables": tables,
        },
    })

    definition = REPORT / "definition"
    theme = "CY26SU07"
    write_json(definition / "report.json", {
        "themeCollection": {"baseTheme": {
            "name": theme, "type": "SharedResources",
            "reportVersionAtImport": {"visual": "2.9.0", "page": "2.1.0", "report": "3.0.0"},
        }},
        "resourcePackages": [{
            "name": "SharedResources", "type": "SharedResources",
            "items": [{"name": theme, "path": f"BaseThemes/{theme}.json", "type": "BaseTheme"}],
        }],
    }, f"{PBIR}/report/3.0.0")
    write_json(definition / "version.json", {"version": "2.0.0"}, f"{PBIR}/versionMetadata/1.0.0")
    pages = definition / "pages"
    page_ids = ["454cd3852db544aab042", "8dd518d5d6f9487a84ce", "b875676f736144fe8338"]
    write_json(pages / "pages.json", {"pageOrder": page_ids, "activePageName": page_ids[0]},
               f"{PBIR}/pagesMetadata/1.1.0")
    for page, title in zip(page_ids, [attendance, adjusted, blocks]):
        write_json(pages / page / "page.json", {
            "name": page, "displayName": title, "displayOption": "FitToPage", "width": 1280, "height": 720,
        }, f"{PBIR}/page/2.1.0")
    first, second, third = [pages / page for page in page_ids]
    visual(first, "545141096a604e12921b", "scatterChart", "Attendance and exam scores", {
        "Category": [column(attendance, "Point")], "X": [column(attendance, "Attendance (%)", True)],
        "Y": [column(attendance, "Exam score (points)", True)],
        "Size": [column(attendance, "Records per point", True)],
    }, (40, 28, 1200, 660))
    estimate = column(adjusted, "Estimate (points)", True)
    intervals = [column(adjusted, label, True) for label in ("95% CI lower", "95% CI upper")]
    visual(second, "b4b275f6aa594a7ea520", "clusteredBarChart",
           "Adjusted differences in exam score | Contrasts use different units", {
        "Category": [column(adjusted, "Contrast")], "Y": [estimate], "Tooltips": intervals,
    }, (40, 28, 1200, 400), labels=True, sort=estimate)
    visual(second, "3151eb32341b48768532", "tableEx", "OLS estimates and 95% HC3 intervals", {
        "Values": [column(adjusted, "Contrast"), estimate, *intervals],
    }, (40, 444, 1200, 244), sort=estimate)
    loss = column(blocks, "R² loss (percentage points)", True)
    visual(third, "434c90287fc14eb9b949", "clusteredBarChart", "Omitting study habits produces the largest drop in fit", {
        "Category": [column(blocks, "Factor group")], "Y": [loss],
    }, (40, 28, 1200, 660), labels=True, sort=loss)


if __name__ == "__main__":
    build()
