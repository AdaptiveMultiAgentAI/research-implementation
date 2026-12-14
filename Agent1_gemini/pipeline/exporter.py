"""
exporter.py
-----------
Stage 8 of the pipeline.
Exports the validated DataFrame to:
  - CSV   (UTF-8 with BOM for Excel compatibility)
  - XLSX  (clean, formatted, immediately readable in Excel)

Also saves the validation_report.json.
"""

import os
import pandas as pd


def export(df: pd.DataFrame, output_dir: str,
           csv_name: str = "synthetic_dataset.csv",
           xlsx_name: str = "synthetic_dataset.xlsx"):
    """Export DataFrame to CSV and Excel. Returns (csv_path, xlsx_path)."""
    os.makedirs(output_dir, exist_ok=True)

    csv_path  = os.path.join(output_dir, csv_name)
    xlsx_path = os.path.join(output_dir, xlsx_name)

    # ── CSV (UTF-8-sig for Windows Excel auto-detection) ─────────────────────
    df.to_csv(csv_path, index=False, encoding="utf-8-sig")

    # ── Excel with basic formatting ───────────────────────────────────────────
    with pd.ExcelWriter(xlsx_path, engine="openpyxl") as writer:
        df.to_excel(writer, index=False, sheet_name="Synthetic Data")

        workbook  = writer.book
        worksheet = writer.sheets["Synthetic Data"]

        # ── Header style ─────────────────────────────────────────────────────
        from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
        from openpyxl.utils import get_column_letter

        header_font  = Font(name="Calibri", bold=True, color="FFFFFF", size=11)
        header_fill  = PatternFill(fill_type="solid", fgColor="2E4057")
        header_align = Alignment(horizontal="center", vertical="center", wrap_text=True)
        thin_border  = Border(
            left=Side(style="thin"),   right=Side(style="thin"),
            top=Side(style="thin"),    bottom=Side(style="thin"),
        )

        for col_idx, col_name in enumerate(df.columns, start=1):
            cell = worksheet.cell(row=1, column=col_idx)
            cell.font      = header_font
            cell.fill      = header_fill
            cell.alignment = header_align
            cell.border    = thin_border

        # ── Alternate row shading ─────────────────────────────────────────────
        alt_fill = PatternFill(fill_type="solid", fgColor="EBF5FB")
        for row_idx in range(2, len(df) + 2):
            if row_idx % 2 == 0:
                for col_idx in range(1, len(df.columns) + 1):
                    worksheet.cell(row=row_idx, column=col_idx).fill = alt_fill

        # ── Column widths ─────────────────────────────────────────────────────
        for col_idx, col_name in enumerate(df.columns, start=1):
            letter = get_column_letter(col_idx)
            # measure max content width
            max_len = max(
                len(str(col_name)),
                df[col_name].astype(str).str.len().max() if len(df) > 0 else 0,
            )
            worksheet.column_dimensions[letter].width = min(max_len + 4, 30)

        # ── Freeze top row ────────────────────────────────────────────────────
        worksheet.freeze_panes = "A2"

    return csv_path, xlsx_path
