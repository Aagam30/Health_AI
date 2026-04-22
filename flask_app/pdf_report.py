"""
pdf_report.py
=============
Generates a downloadable PDF health report containing:
  - Patient details
  - Vitals & symptoms reported
  - Top ML predictions
  - Full treatment plan for the top disease (medications, diet, exercise,
    lifestyle, precautions, red flags)

Uses ReportLab so we have no external system dependencies.
"""
from datetime import datetime
from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether,
)


# ---------------------------------------------------------------------------
# Styles
# ---------------------------------------------------------------------------
PRIMARY = colors.HexColor("#7c5cff")
ACCENT = colors.HexColor("#22c55e")
DANGER = colors.HexColor("#ef4444")
MUTED = colors.HexColor("#64748b")
LIGHT_BG = colors.HexColor("#f5f3ff")
DARK_TEXT = colors.HexColor("#0f172a")


def _styles():
    base = getSampleStyleSheet()
    return {
        "title": ParagraphStyle("title", parent=base["Title"],
                                fontSize=22, leading=28,
                                textColor=PRIMARY, spaceAfter=4),
        "subtitle": ParagraphStyle("subtitle", parent=base["Normal"],
                                   fontSize=10, textColor=MUTED, spaceAfter=10),
        "h2": ParagraphStyle("h2", parent=base["Heading2"],
                             fontSize=14, textColor=PRIMARY,
                             spaceBefore=12, spaceAfter=6),
        "h3": ParagraphStyle("h3", parent=base["Heading3"],
                             fontSize=11, textColor=DARK_TEXT,
                             spaceBefore=8, spaceAfter=4),
        "body": ParagraphStyle("body", parent=base["Normal"],
                               fontSize=10, leading=14, textColor=DARK_TEXT),
        "small": ParagraphStyle("small", parent=base["Normal"],
                                fontSize=9, leading=12, textColor=MUTED),
        "bullet": ParagraphStyle("bullet", parent=base["Normal"],
                                 fontSize=10, leading=14, leftIndent=12,
                                 bulletIndent=2, textColor=DARK_TEXT),
        "danger": ParagraphStyle("danger", parent=base["Normal"],
                                 fontSize=10, leading=14, leftIndent=12,
                                 textColor=DANGER),
    }


# ---------------------------------------------------------------------------
# Building blocks
# ---------------------------------------------------------------------------
def _info_table(rows, col_widths=(4.5 * cm, 12.5 * cm)):
    t = Table(rows, colWidths=col_widths)
    t.setStyle(TableStyle([
        ("FONTNAME", (0, 0), (-1, -1), "Helvetica"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("TEXTCOLOR", (0, 0), (0, -1), MUTED),
        ("TEXTCOLOR", (1, 0), (1, -1), DARK_TEXT),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 4),
        ("LINEBELOW", (0, 0), (-1, -1), 0.25, colors.HexColor("#e2e8f0")),
    ]))
    return t


def _bullets(items, style):
    if not items:
        return Paragraph("<i>None recorded.</i>", style)
    flow = []
    for item in items:
        flow.append(Paragraph(f"• {item}", style))
    return flow


# ---------------------------------------------------------------------------
# Public API
# ---------------------------------------------------------------------------
def build_health_report(patient: dict, vitals: dict, symptoms: list,
                        predictions: list, treatment_plan: dict,
                        treatment_disease: str,
                        description: str = "",
                        precautions: list | None = None) -> bytes:
    """
    Render the report and return PDF bytes ready for HTTP download.
    """
    buf = BytesIO()
    doc = SimpleDocTemplate(
        buf, pagesize=A4,
        leftMargin=1.8 * cm, rightMargin=1.8 * cm,
        topMargin=1.6 * cm, bottomMargin=1.6 * cm,
        title=f"HealthAI Report — {treatment_disease}",
        author="HealthAI",
    )
    s = _styles()
    story = []

    # --- Header ---
    story.append(Paragraph("HealthAI — Personal Health Report", s["title"]))
    story.append(Paragraph(
        f"Generated on {datetime.now().strftime('%B %d, %Y · %H:%M')}",
        s["subtitle"]))

    # --- Patient details ---
    story.append(Paragraph("Patient details", s["h2"]))
    story.append(_info_table([
        ["Name",  patient.get("name", "—")],
        ["Email", patient.get("email", "—")],
        ["Age",   str(vitals.get("age", "—"))],
        ["Height", f"{vitals.get('height', '—')} cm"],
        ["Weight", f"{vitals.get('weight', '—')} kg"],
        ["BMI",   str(vitals.get("bmi", "—"))],
        ["Blood pressure", f"{vitals.get('bp_systolic', '—')}/"
                            f"{vitals.get('bp_diastolic', '—')} mmHg"],
        ["Blood sugar", f"{vitals.get('blood_sugar', '—')} mg/dL"],
    ]))

    # --- Symptoms ---
    story.append(Paragraph("Reported symptoms", s["h2"]))
    if symptoms:
        story.append(Paragraph(", ".join(symptoms), s["body"]))
    else:
        story.append(Paragraph("No symptoms reported.", s["small"]))

    # --- Predictions ---
    story.append(Paragraph("AI predictions (Random Forest)", s["h2"]))
    if predictions:
        rows = [["#", "Disease", "Confidence", "Risk level"]]
        for i, p in enumerate(predictions, 1):
            rows.append([
                str(i),
                p["disease"],
                f"{p.get('risk_percentage', 0)}%",
                p.get("risk_level", "—").title(),
            ])
        t = Table(rows, colWidths=(1*cm, 8*cm, 3*cm, 4*cm))
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), PRIMARY),
            ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 10),
            ("ALIGN", (0, 0), (0, -1), "CENTER"),
            ("ALIGN", (2, 0), (3, -1), "CENTER"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1),
             [colors.white, LIGHT_BG]),
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
            ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#e2e8f0")),
        ]))
        story.append(t)
    else:
        story.append(Paragraph("No prediction was generated.", s["small"]))

    # --- Treatment plan ---
    story.append(PageBreak())
    story.append(Paragraph(f"Treatment plan: {treatment_disease}", s["h2"]))
    if description:
        story.append(Paragraph(description, s["body"]))
        story.append(Spacer(1, 6))

    # Medications
    story.append(Paragraph("Medications", s["h3"]))
    meds = treatment_plan.get("medicines", [])
    if meds:
        rows = [["Name", "Dose", "Purpose"]]
        for m in meds:
            rows.append([m.get("name", ""),
                         m.get("dose", ""),
                         m.get("purpose", "")])
        t = Table(rows, colWidths=(5.5*cm, 4.5*cm, 6*cm))
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ede9fe")),
            ("TEXTCOLOR", (0, 0), (-1, 0), PRIMARY),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, -1), 9),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOX", (0, 0), (-1, -1), 0.5, colors.HexColor("#cbd5e1")),
            ("INNERGRID", (0, 0), (-1, -1), 0.25, colors.HexColor("#e2e8f0")),
        ]))
        story.append(t)
    else:
        story.append(Paragraph("Consult your doctor for medication advice.",
                               s["small"]))

    # Diet
    diet = treatment_plan.get("diet", {})
    story.append(Paragraph("Diet plan", s["h3"]))
    if diet.get("recommended"):
        story.append(Paragraph("<b>Recommended foods:</b>", s["body"]))
        story.extend(_bullets(diet["recommended"], s["bullet"]))
    if diet.get("avoid"):
        story.append(Paragraph("<b>Foods to avoid:</b>", s["body"]))
        story.extend(_bullets(diet["avoid"], s["bullet"]))

    # Exercise
    story.append(Paragraph("Exercise & physical activity", s["h3"]))
    story.extend(_bullets(treatment_plan.get("exercise", []), s["bullet"]))

    # Lifestyle
    story.append(Paragraph("Lifestyle & home care", s["h3"]))
    story.extend(_bullets(treatment_plan.get("lifestyle", []), s["bullet"]))

    # Precautions
    if precautions:
        story.append(Paragraph("Precautions", s["h3"]))
        story.extend(_bullets(precautions, s["bullet"]))

    # Red flags
    story.append(Paragraph("When to see a doctor", s["h3"]))
    story.extend(_bullets(treatment_plan.get("when_to_see_doctor", []),
                          s["danger"]))

    # Disclaimer
    story.append(Spacer(1, 14))
    story.append(Paragraph(
        "<i>Disclaimer: This report is for educational use only and does not "
        "replace professional medical advice, diagnosis or treatment.</i>",
        s["small"]))

    doc.build(story, onFirstPage=_page_decoration,
              onLaterPages=_page_decoration)
    return buf.getvalue()


# ---------------------------------------------------------------------------
def _page_decoration(canvas, doc):
    """Light header bar + page number footer on every page."""
    canvas.saveState()
    width, height = A4
    # Top bar
    canvas.setFillColor(PRIMARY)
    canvas.rect(0, height - 0.6 * cm, width, 0.6 * cm, fill=1, stroke=0)
    # Footer
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(MUTED)
    canvas.drawString(1.8 * cm, 1 * cm,
                      "HealthAI · Generated automatically")
    canvas.drawRightString(width - 1.8 * cm, 1 * cm,
                           f"Page {doc.page}")
    canvas.restoreState()
