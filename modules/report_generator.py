import os
import html
from datetime import datetime

from reportlab.lib import colors
from reportlab.lib.colors import HexColor
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak,
    LongTable,
    Image
)


# ============================================================
# ZENTRIX THEME
# ============================================================

BG = HexColor("#050B18")
PANEL = HexColor("#0B1729")
PANEL2 = HexColor("#10243A")

CYAN = HexColor("#00D9F5")
TEAL = HexColor("#00E6B8")
GREEN = HexColor("#27E6A5")
BLUE = HexColor("#39A9FF")
RED = HexColor("#FF526B")
AMBER = HexColor("#FFB52E")
PURPLE = HexColor("#A77BFF")

WHITE = HexColor("#EAF7FF")
MUTED = HexColor("#91A9C0")
GRID = HexColor("#1A4057")

PAGE_WIDTH, PAGE_HEIGHT = A4

LEFT_MARGIN = 16 * mm
RIGHT_MARGIN = 16 * mm
TOP_MARGIN = 22 * mm
BOTTOM_MARGIN = 20 * mm

CONTENT_WIDTH = PAGE_WIDTH - LEFT_MARGIN - RIGHT_MARGIN


# ============================================================
# GENERAL HELPERS
# ============================================================

def clean(value):
    """Safely convert values into printable PDF text."""

    if value is None:
        return "-"

    if isinstance(value, bytes):
        value = value.decode("utf-8", errors="replace")

    if isinstance(value, datetime):
        value = value.strftime("%Y-%m-%d %H:%M:%S")

    return html.escape(str(value))


def get_records(value):
    """Convert database rows and other values into a list."""

    if value is None:
        return []

    if hasattr(value, "keys"):
        return [dict(value)]

    if isinstance(value, (list, tuple)):
        records = []

        for item in value:
            if hasattr(item, "keys"):
                records.append(dict(item))
            else:
                records.append(item)

        return records

    try:
        return list(value)
    except TypeError:
        return [value]


def get_value(record, key, default="-"):
    """Read a field from a dictionary or database record."""

    if isinstance(record, dict):
        return record.get(key, default)

    if hasattr(record, "keys"):
        try:
            return record[key]
        except (KeyError, IndexError):
            return default

    return default


def format_timestamp(value):
    """Format timestamps for PDF display."""

    if value is None:
        return "-"

    if isinstance(value, datetime):
        return value.strftime("%Y-%m-%d %H:%M:%S")

    return str(value)


def get_severity_color(value):
    """Return a color based on severity."""

    severity = str(value).upper()

    if severity in ("CRITICAL", "HIGH"):
        return RED

    if severity in ("MEDIUM", "WARNING"):
        return AMBER

    if severity in ("LOW", "INFO"):
        return GREEN

    return CYAN


def make_paragraph(value, style):
    return Paragraph(clean(value), style)


# ============================================================
# PDF STYLES
# ============================================================

def build_styles():

    styles = getSampleStyleSheet()

    styles.add(
        ParagraphStyle(
            name="ZTitle",
            parent=styles["Title"],
            fontName="Helvetica-Bold",
            fontSize=27,
            leading=33,
            textColor=CYAN,
            alignment=TA_CENTER,
            spaceAfter=8
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZSubtitle",
            fontName="Helvetica",
            fontSize=10,
            leading=15,
            textColor=MUTED,
            alignment=TA_CENTER,
            spaceAfter=10
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZSection",
            fontName="Helvetica-Bold",
            fontSize=15,
            leading=19,
            textColor=CYAN,
            spaceBefore=5,
            spaceAfter=10
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZBody",
            fontName="Helvetica",
            fontSize=8,
            leading=12,
            textColor=WHITE
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZSmall",
            fontName="Helvetica",
            fontSize=7,
            leading=10,
            textColor=MUTED
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZTableHeader",
            fontName="Helvetica-Bold",
            fontSize=7,
            leading=9,
            textColor=CYAN
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZTableCell",
            fontName="Helvetica",
            fontSize=7,
            leading=9,
            textColor=WHITE,
            wordWrap="CJK"
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZCenter",
            fontName="Helvetica",
            fontSize=8,
            leading=11,
            textColor=WHITE,
            alignment=TA_CENTER
        )
    )

    styles.add(
        ParagraphStyle(
            name="ZClosing",
            fontName="Helvetica-Bold",
            fontSize=18,
            leading=25,
            textColor=CYAN,
            alignment=TA_CENTER
        )
    )

    return styles


# ============================================================
# PAGE BACKGROUND, HEADER AND FOOTER
# ============================================================

def draw_page(canvas, doc):

    canvas.saveState()

    width, height = A4

    # Background
    canvas.setFillColor(BG)
    canvas.rect(0, 0, width, height, fill=1, stroke=0)

    # Border
    canvas.setStrokeColor(GRID)
    canvas.setLineWidth(0.7)

    canvas.roundRect(
        7 * mm,
        7 * mm,
        width - 14 * mm,
        height - 14 * mm,
        3 * mm,
        fill=0,
        stroke=1
    )

    # Decorative top line
    canvas.setStrokeColor(CYAN)
    canvas.setLineWidth(1.2)

    canvas.line(
        15 * mm,
        height - 20 * mm,
        width - 15 * mm,
        height - 20 * mm
    )

    # --------------------------------------------------------
    # HEADER: LOGO IMAGE + ZENTRIX TEXT
    # --------------------------------------------------------

    if doc.page > 1:

        project_root = os.path.dirname(
            os.path.dirname(os.path.abspath(__file__))
        )

        logo_path = os.path.join(
            project_root,
            "static",
            "logo.png"
        )

        if os.path.exists(logo_path):

            canvas.drawImage(
                logo_path,
                15 * mm,
                height - 17 * mm,
                width=7 * mm,
                height=7 * mm,
                preserveAspectRatio=True,
                mask="auto"
            )

        canvas.setFont("Helvetica-Bold", 8)
        canvas.setFillColor(CYAN)

        canvas.drawString(
            24 * mm,
            height - 12 * mm,
            "ZENTRIX"
        )

    # --------------------------------------------------------
    # FOOTER
    # --------------------------------------------------------

    canvas.setStrokeColor(GRID)
    canvas.setLineWidth(0.5)

    canvas.line(
        15 * mm,
        14 * mm,
        width - 15 * mm,
        14 * mm
    )

    canvas.setFont("Helvetica", 6)
    canvas.setFillColor(MUTED)

    canvas.drawString(
        15 * mm,
        9 * mm,
        "ZENTRIX | SMART CYBERSECURITY & THREAT DETECTION"
    )

    canvas.drawRightString(
        width - 15 * mm,
        9 * mm,
        f"PAGE {doc.page}"
    )

    canvas.restoreState()


# ============================================================
# SECTION HEADER
# ============================================================

def section_header(title, styles):

    heading = Paragraph(
        clean(title),
        styles["ZSection"]
    )

    line = Table(
        [[""]],
        colWidths=[CONTENT_WIDTH],
        rowHeights=[1]
    )

    line.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), GRID),
            ("LINEBELOW", (0, 0), (-1, -1), 1, CYAN)
        ])
    )

    return [
        heading,
        line,
        Spacer(1, 8)
    ]


# ============================================================
# KPI CARDS
# ============================================================

def create_kpi_cards(stats, styles):

    if hasattr(stats, "keys"):
        stats = dict(stats)
    elif not isinstance(stats, dict):
        stats = {}

    if not stats:
        return [
            Paragraph(
                "No dashboard statistics available.",
                styles["ZSmall"]
            ),
            Spacer(1, 8)
        ]

    preferred_keys = [
        "total_scans",
        "total_packets",
        "total_threats",
        "total_alerts",
        "total_logs",
        "total_files"
    ]

    selected = []

    for key in preferred_keys:
        if key in stats:
            selected.append((key, stats[key]))

    if not selected:
        selected = list(stats.items())[:6]

    cards = []

    for key, value in selected:

        label = str(key).replace("_", " ").upper()

        card = [
            Paragraph(
                clean(label),
                ParagraphStyle(
                    "KpiLabel",
                    fontName="Helvetica-Bold",
                    fontSize=6,
                    textColor=MUTED,
                    alignment=TA_CENTER
                )
            ),
            Spacer(1, 5),
            Paragraph(
                clean(value),
                ParagraphStyle(
                    "KpiValue",
                    fontName="Helvetica-Bold",
                    fontSize=16,
                    textColor=CYAN,
                    alignment=TA_CENTER
                )
            )
        ]

        cards.append(card)

    if not cards:
        return []

    table = Table(
        [cards],
        colWidths=[CONTENT_WIDTH / len(cards)] * len(cards),
        rowHeights=[25 * mm]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), PANEL),
            ("BOX", (0, 0), (-1, -1), 0.7, GRID),
            ("INNERGRID", (0, 0), (-1, -1), 0.5, GRID),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 5),
            ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
        ])
    )

    return [
        table,
        Spacer(1, 12)
    ]


# ============================================================
# GENERAL DATA TABLE
# ============================================================

def create_data_table(records, styles, empty_message="No records available."):

    records = get_records(records)

    if not records:

        # Always return a list: callers use story.extend(...)
        return [
            Paragraph(
                clean(empty_message),
                styles["ZSmall"]
            ),
            Spacer(1, 8)
        ]

    # Determine table columns
    keys = []

    for record in records:

        if isinstance(record, dict):

            for key in record.keys():

                if key not in keys:
                    keys.append(key)

        elif "Record" not in keys:

            keys.append("Record")

    if not keys:
        keys = ["Record"]

    # Use up to five columns in the main table
    main_keys = keys[:5]
    extra_keys = keys[5:]

    header = [
        Paragraph(
            clean(key.replace("_", " ").upper()),
            styles["ZTableHeader"]
        )
        for key in main_keys
    ]

    data = [header]

    for record in records:

        row = []

        for key in main_keys:

            if key == "Record" and not isinstance(record, dict):
                value = record
            else:
                value = get_value(record, key)

            if key.lower() in (
                "timestamp",
                "created_at",
                "updated_at",
                "detected_at",
                "captured_at"
            ):
                value = format_timestamp(value)

            row.append(
                Paragraph(
                    clean(value),
                    styles["ZTableCell"]
                )
            )

        data.append(row)

    column_width = CONTENT_WIDTH / len(main_keys)

    table = LongTable(
        data,
        colWidths=[column_width] * len(main_keys),
        repeatRows=1,
        hAlign="LEFT"
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), PANEL2),
            ("BACKGROUND", (0, 1), (-1, -1), PANEL),
            ("TEXTCOLOR", (0, 0), (-1, 0), CYAN),
            ("GRID", (0, 0), (-1, -1), 0.4, GRID),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 6),
            ("RIGHTPADDING", (0, 0), (-1, -1), 6),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 6)
        ])
    )

    elements = [table]

    # Show remaining columns in a separate details table
    if extra_keys:

        elements.append(Spacer(1, 8))

        elements.append(
            Paragraph(
                "ADDITIONAL DETAILS",
                styles["ZTableHeader"]
            )
        )

        elements.append(Spacer(1, 5))

        for record in records:

            detail_data = [
                [
                    Paragraph(
                        clean(key.replace("_", " ").upper()),
                        styles["ZTableHeader"]
                    ),
                    Paragraph(
                        clean(get_value(record, key)),
                        styles["ZTableCell"]
                    )
                ]
                for key in extra_keys
            ]

            detail_table = Table(
                detail_data,
                colWidths=[
                    CONTENT_WIDTH * 0.30,
                    CONTENT_WIDTH * 0.70
                ]
            )

            detail_table.setStyle(
                TableStyle([
                    ("BACKGROUND", (0, 0), (-1, -1), PANEL),
                    ("GRID", (0, 0), (-1, -1), 0.4, GRID),
                    ("VALIGN", (0, 0), (-1, -1), "TOP"),
                    ("LEFTPADDING", (0, 0), (-1, -1), 6),
                    ("RIGHTPADDING", (0, 0), (-1, -1), 6),
                    ("TOPPADDING", (0, 0), (-1, -1), 5),
                    ("BOTTOMPADDING", (0, 0), (-1, -1), 5)
                ])
            )

            elements.append(detail_table)
            elements.append(Spacer(1, 7))

    return elements


# ============================================================
# SIMPLE KEY-VALUE SUMMARY
# ============================================================

def create_summary_table(data, styles):

    if hasattr(data, "keys"):
        data = dict(data)
    elif not isinstance(data, dict):
        data = {}

    if not data:
        return Paragraph(
            "No summary information available.",
            styles["ZSmall"]
        )

    rows = []

    for key, value in data.items():

        rows.append([
            Paragraph(
                clean(str(key).replace("_", " ").upper()),
                styles["ZTableHeader"]
            ),
            Paragraph(
                clean(value),
                styles["ZTableCell"]
            )
        ])

    table = Table(
        rows,
        colWidths=[
            CONTENT_WIDTH * 0.35,
            CONTENT_WIDTH * 0.65
        ]
    )

    table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), PANEL),
            ("GRID", (0, 0), (-1, -1), 0.4, GRID),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("LEFTPADDING", (0, 0), (-1, -1), 7),
            ("RIGHTPADDING", (0, 0), (-1, -1), 7),
            ("TOPPADDING", (0, 0), (-1, -1), 7),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 7)
        ])
    )

    return table


# ============================================================
# MAIN REPORT GENERATOR
# ============================================================

def generate_security_report(report_folder, report_context):

    """
    Generate a ZENTRIX cybersecurity PDF report.

    Parameters:
        report_folder: Folder where the PDF will be saved.
        report_context: Dictionary containing report data.

    Returns:
        filename, output_path
    """

    os.makedirs(report_folder, exist_ok=True)

    if not isinstance(report_context, dict):
        report_context = {}

    context = report_context

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

    filename = f"ZENTRIX_report_{timestamp}.pdf"

    output_path = os.path.join(
        report_folder,
        filename
    )

    styles = build_styles()

    # --------------------------------------------------------
    # DOCUMENT CONFIGURATION
    # --------------------------------------------------------

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        rightMargin=RIGHT_MARGIN,
        leftMargin=LEFT_MARGIN,
        topMargin=TOP_MARGIN,
        bottomMargin=BOTTOM_MARGIN,
        title="ZENTRIX Security Report",
        author="ZENTRIX"
    )

    story = []

    # --------------------------------------------------------
    # PROJECT LOGO PATH
    # --------------------------------------------------------

    project_root = os.path.dirname(
        os.path.dirname(os.path.abspath(__file__))
    )

    logo_path = os.path.join(
        project_root,
        "static",
        "logo.png"
    )

    # --------------------------------------------------------
    # COVER PAGE
    # --------------------------------------------------------

    story.append(Spacer(1, 17 * mm))

    if os.path.exists(logo_path):

        try:

            logo = Image(
                logo_path,
                width=38 * mm,
                height=38 * mm,
                kind="proportional"
            )

            logo.hAlign = "CENTER"

            story.append(logo)
            story.append(Spacer(1, 8 * mm))

        except Exception:
            pass

    story.append(
        Paragraph(
            "ZENTRIX",
            styles["ZTitle"]
        )
    )

    story.append(
        Paragraph(
            "SMART CYBERSECURITY &amp; THREAT DETECTION",
            styles["ZSubtitle"]
        )
    )

    story.append(Spacer(1, 5 * mm))

    story.append(
        Paragraph(
            "SECURITY INTELLIGENCE REPORT",
            ParagraphStyle(
                "CoverLabel",
                fontName="Helvetica-Bold",
                fontSize=10,
                textColor=TEAL,
                alignment=TA_CENTER,
                spaceAfter=10
            )
        )
    )

    story.append(
        Paragraph(
            "SEE THREATS. STOP ATTACKS. STAY SECURE.",
            ParagraphStyle(
                "CoverTagline",
                fontName="Helvetica-Bold",
                fontSize=9,
                textColor=MUTED,
                alignment=TA_CENTER
            )
        )
    )

    story.append(Spacer(1, 17 * mm))

    cover_info = [
        [
            Paragraph("REPORT NAME", styles["ZTableHeader"]),
            Paragraph("ZENTRIX SECURITY REPORT", styles["ZTableCell"])
        ],
        [
            Paragraph("GENERATED ON", styles["ZTableHeader"]),
            Paragraph(
                datetime.now().strftime("%d %B %Y, %I:%M %p"),
                styles["ZTableCell"]
            )
        ],
        [
            Paragraph("REPORT TYPE", styles["ZTableHeader"]),
            Paragraph("Cybersecurity Analysis", styles["ZTableCell"])
        ],
        [
            Paragraph("PLATFORM", styles["ZTableHeader"]),
            Paragraph("ZENTRIX Security Intelligence", styles["ZTableCell"])
        ]
    ]

    cover_table = Table(
        cover_info,
        colWidths=[
            CONTENT_WIDTH * 0.35,
            CONTENT_WIDTH * 0.65
        ]
    )

    cover_table.setStyle(
        TableStyle([
            ("BACKGROUND", (0, 0), (-1, -1), PANEL),
            ("GRID", (0, 0), (-1, -1), 0.5, GRID),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LEFTPADDING", (0, 0), (-1, -1), 10),
            ("RIGHTPADDING", (0, 0), (-1, -1), 10),
            ("TOPPADDING", (0, 0), (-1, -1), 10),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 10)
        ])
    )

    story.append(cover_table)

    story.append(Spacer(1, 20 * mm))

    story.append(
        Paragraph(
            "CONFIDENTIAL SECURITY ANALYSIS",
            ParagraphStyle(
                "Confidential",
                fontName="Helvetica-Bold",
                fontSize=8,
                textColor=RED,
                alignment=TA_CENTER
            )
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 1. DASHBOARD SUMMARY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "01 | DASHBOARD SUMMARY",
            styles
        )
    )

    stats = context.get("stats", {})

    story.extend(
        create_kpi_cards(
            stats,
            styles
        )
    )

    if hasattr(stats, "keys"):
        stats = dict(stats)
    elif not isinstance(stats, dict):
        stats = {}

    if stats:

        story.append(
            Paragraph(
                "Dashboard Statistics",
                styles["ZBody"]
            )
        )

        story.append(Spacer(1, 6))

        story.append(
            create_summary_table(
                stats,
                styles
            )
        )

    else:

        story.append(
            Paragraph(
                "No dashboard statistics were supplied.",
                styles["ZSmall"]
            )
        )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 2. PORT SCAN RESULTS
    # --------------------------------------------------------

    story.extend(
        section_header(
            "02 | PORT SCAN RESULTS",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("port_scans", []),
            styles,
            "No port scan records available."
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 3. PACKET CAPTURE SUMMARY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "03 | PACKET CAPTURE SUMMARY",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("packets", []),
            styles,
            "No packet capture records available."
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 4. LOG ANALYZER SUMMARY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "04 | LOG ANALYZER SUMMARY",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("log_files", []),
            styles,
            "No log analyzer records available."
        )
    )

    if context.get("log_findings"):

        story.append(Spacer(1, 10))

        story.append(
            Paragraph(
                "Detected Log Findings",
                styles["ZBody"]
            )
        )

        story.append(Spacer(1, 6))

        story.extend(
            create_data_table(
                context.get("log_findings"),
                styles
            )
        )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 5. FILE INTEGRITY SUMMARY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "05 | FILE INTEGRITY SUMMARY",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("integrity_events", []),
            styles,
            "No file integrity events available."
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 6. THREAT DETECTION SUMMARY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "06 | THREAT DETECTION SUMMARY",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("threats", []),
            styles,
            "No threat records available."
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 7. ALERT MANAGER SUMMARY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "07 | ALERT MANAGER SUMMARY",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("alerts", []),
            styles,
            "No alert records available."
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # 8. SCAN HISTORY
    # --------------------------------------------------------

    story.extend(
        section_header(
            "08 | SCAN HISTORY",
            styles
        )
    )

    story.extend(
        create_data_table(
            context.get("history", []),
            styles,
            "No scan history available."
        )
    )

    story.append(PageBreak())

    # --------------------------------------------------------
    # FINAL PAGE
    # --------------------------------------------------------

    story.append(Spacer(1, 35 * mm))

    if os.path.exists(logo_path):

        try:

            logo = Image(
                logo_path,
                width=30 * mm,
                height=30 * mm,
                kind="proportional"
            )

            logo.hAlign = "CENTER"

            story.append(logo)
            story.append(Spacer(1, 10 * mm))

        except Exception:
            pass

    story.append(
        Paragraph(
            "ZENTRIX",
            styles["ZTitle"]
        )
    )

    story.append(
        Paragraph(
            "SEE THREATS. STOP ATTACKS. STAY SECURE.",
            styles["ZClosing"]
        )
    )

    story.append(Spacer(1, 12 * mm))

    story.append(
        Paragraph(
            "This report provides a summary of the security "
            "activities and findings recorded by the ZENTRIX "
            "cybersecurity monitoring application.",
            ParagraphStyle(
                "FinalText",
                fontName="Helvetica",
                fontSize=9,
                leading=15,
                textColor=MUTED,
                alignment=TA_CENTER
            )
        )
    )

    story.append(Spacer(1, 15 * mm))

    story.append(
        Paragraph(
            "END OF REPORT",
            ParagraphStyle(
                "EndReport",
                fontName="Helvetica-Bold",
                fontSize=10,
                textColor=TEAL,
                alignment=TA_CENTER
            )
        )
    )

    # --------------------------------------------------------
    # BUILD PDF
    # --------------------------------------------------------

    doc.build(
        story,
        onFirstPage=draw_page,
        onLaterPages=draw_page
    )

    return filename, output_path