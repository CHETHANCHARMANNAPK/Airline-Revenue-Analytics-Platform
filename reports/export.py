"""
reports/export.py — PDF and CSV export generator
"""

import sys
import io
from pathlib import Path
from datetime import datetime
from typing import Optional

import pandas as pd

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from config import EXPORT_DIR


def export_to_csv(df: pd.DataFrame, filename: str) -> Path:
    """Save DataFrame to CSV in the exports directory."""
    path = EXPORT_DIR / filename
    df.to_csv(path, index=False)
    return path


def export_to_csv_bytes(df: pd.DataFrame) -> bytes:
    """Return DataFrame as CSV bytes (for Streamlit download_button)."""
    return df.to_csv(index=False).encode("utf-8")


def export_to_pdf(
    title: str,
    kpis: dict,
    sections: Optional[list[dict]] = None,
    filename: Optional[str] = None,
) -> bytes:
    """
    Generate a PDF report using fpdf2.
    sections: list of {"heading": str, "dataframe": pd.DataFrame}
    Returns PDF as bytes.
    """
    try:
        from fpdf import FPDF, XPos, YPos
    except ImportError:
        raise ImportError("fpdf2 is required: pip install fpdf2")

    if filename is None:
        ts = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"airline_report_{ts}.pdf"

    class PDF(FPDF):
        def header(self):
            self.set_fill_color(15, 17, 23)
            self.rect(0, 0, 210, 30, "F")
            self.set_font("Helvetica", "B", 16)
            self.set_text_color(255, 255, 255)
            self.cell(0, 20, "✈  Airline Revenue Analytics Report", align="C",
                      new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.set_text_color(160, 174, 192)
            self.set_font("Helvetica", "", 9)
            self.cell(0, 6, f"Generated: {datetime.now().strftime('%Y-%m-%d %H:%M')}",
                      align="C", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            self.ln(4)

        def footer(self):
            self.set_y(-15)
            self.set_font("Helvetica", "I", 8)
            self.set_text_color(128)
            self.cell(0, 10, f"Page {self.page_no()}", align="C")

    pdf = PDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # Title
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(108, 99, 255)
    pdf.ln(8)
    pdf.cell(0, 12, title, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
    pdf.set_draw_color(108, 99, 255)
    pdf.line(pdf.get_x(), pdf.get_y(), 200, pdf.get_y())
    pdf.ln(6)

    # KPI section
    if kpis:
        pdf.set_font("Helvetica", "B", 13)
        pdf.set_text_color(0, 212, 170)
        pdf.cell(0, 8, "Key Performance Indicators", new_x=XPos.LMARGIN, new_y=YPos.NEXT)
        pdf.ln(3)

        kpi_labels = {
            "total_revenue":    "Total Revenue",
            "total_bookings":   "Total Bookings",
            "avg_load_factor":  "Avg Load Factor",
            "total_rpk":        "Total RPK",
            "avg_yield":        "Avg Yield (USD/km)",
            "avg_prask":        "Avg PRASK (USD/km)",
            "overall_avg_fare": "Overall Avg Fare",
            "active_routes":    "Active Routes",
            "active_airlines":  "Active Airlines",
        }

        pdf.set_font("Helvetica", "", 10)
        for key, label in kpi_labels.items():
            if key in kpis:
                val = kpis[key]
                if isinstance(val, float):
                    if "factor" in key:
                        val_str = f"{val*100:.1f}%"
                    elif "revenue" in key or "fare" in key or "yield" in key or "prask" in key:
                        val_str = f"${val:,.2f}"
                    elif "rpk" in key or "ask" in key:
                        val_str = f"{val:,.0f}"
                    else:
                        val_str = f"{val:.4f}"
                else:
                    val_str = f"{val:,}" if isinstance(val, int) else str(val)

                pdf.set_text_color(226, 232, 240)
                pdf.cell(80, 7, f"  {label}:", new_x=XPos.RIGHT)
                pdf.set_text_color(108, 99, 255)
                pdf.cell(60, 7, val_str, new_x=XPos.LMARGIN, new_y=YPos.NEXT)

    pdf.ln(6)

    # Data sections
    if sections:
        for section in sections:
            heading = section.get("heading", "Data")
            df      = section.get("dataframe")

            if df is None or df.empty:
                continue

            pdf.set_font("Helvetica", "B", 13)
            pdf.set_text_color(0, 212, 170)
            pdf.cell(0, 8, heading, new_x=XPos.LMARGIN, new_y=YPos.NEXT)
            pdf.ln(2)

            # Table header
            cols     = df.columns.tolist()
            col_w    = min(40, int(190 / len(cols)))
            pdf.set_font("Helvetica", "B", 8)
            pdf.set_fill_color(26, 29, 46)
            pdf.set_text_color(160, 174, 192)

            for col in cols:
                pdf.cell(col_w, 7, str(col)[:14], border=1, fill=True)
            pdf.ln()

            # Table rows (max 30 rows per section)
            pdf.set_font("Helvetica", "", 8)
            pdf.set_text_color(226, 232, 240)
            for _, row in df.head(30).iterrows():
                pdf.set_fill_color(15, 17, 23)
                for col in cols:
                    val = row[col]
                    if isinstance(val, float):
                        val_str = f"{val:,.2f}"
                    else:
                        val_str = str(val)[:14]
                    pdf.cell(col_w, 6, val_str, border=1, fill=True)
                pdf.ln()
            pdf.ln(4)

    # Output as bytes
    pdf_bytes = pdf.output()
    if isinstance(pdf_bytes, str):
        pdf_bytes = pdf_bytes.encode("latin-1")

    # Save to disk too
    out_path = EXPORT_DIR / filename
    with open(out_path, "wb") as f:
        f.write(pdf_bytes)

    return pdf_bytes
