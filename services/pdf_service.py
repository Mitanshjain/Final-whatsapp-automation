# import os
# from datetime import datetime
# from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, HRFlowable
# from reportlab.lib import colors
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.units import inch
# from reportlab.lib.pagesizes import A4
# from services.chart_service import generate_chart

# styles = getSampleStyleSheet()

# def _style(name, parent_key='Normal', **kw):
#     return ParagraphStyle(name, parent=styles[parent_key], **kw)

# def _table(rows, widths, cmds):
#     t = Table(rows, colWidths=widths)
#     t.setStyle(TableStyle(cmds))
#     return t

# def _section(el, title):
#     sec_style = _style('Sec', 'Heading2', textColor=colors.HexColor("#1A252F"),
#                        fontSize=13, fontName='Helvetica-Bold', spaceBefore=12, spaceAfter=6)
#     el += [Paragraph(title, sec_style),
#            HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2E86C1")),
#            Spacer(1, 6)]

# def generate_pdf(data, path, user_query=None, sql=None, analysis=None, chart_config=None):
#     doc = SimpleDocTemplate(path, pagesize=A4,
#                             rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)

#     norm  = _style('Norm', fontSize=10, textColor=colors.HexColor("#2C3E50"), spaceAfter=4)
#     th    = _style('TH',   fontSize=9,  textColor=colors.white, alignment=1)
#     td    = _style('TD',   fontSize=8.5,textColor=colors.HexColor("#2C3E50"), alignment=1)

#     a_styles = {
#         "benefits":      _style('Ben', fontSize=10, textColor=colors.HexColor("#1E8449"), leftIndent=10, spaceAfter=4),
#         "disadvantages": _style('Dis', fontSize=10, textColor=colors.HexColor("#C0392B"), leftIndent=10, spaceAfter=4),
#         "suggestions":   _style('Sug', fontSize=10, textColor=colors.HexColor("#1A5276"), leftIndent=10, spaceAfter=4),
#     }

#     el = []

#     # Header
#     el.append(_table([["AI SQL REPORT"]], [515], [
#         ('BACKGROUND',(0,0),(-1,-1),colors.HexColor("#1A252F")),
#         ('TEXTCOLOR',(0,0),(-1,-1),colors.white),
#         ('ALIGN',(0,0),(-1,-1),'CENTER'),
#         ('FONTSIZE',(0,0),(-1,-1),20),
#         ('FONTNAME',(0,0),(-1,-1),'Helvetica-Bold'),
#         ('TOPPADDING',(0,0),(-1,-1),14),
#         ('BOTTOMPADDING',(0,0),(-1,-1),14),
#     ]))
#     el.append(Spacer(1, 10))
#     el.append(_table([[
#         f"Generated: {datetime.now().strftime('%d %b %Y, %H:%M')}",
#         f"Total Records: {len(data) if data else 0}"
#     ]], [257, 258], [
#         ('BACKGROUND',(0,0),(-1,-1),colors.HexColor("#2E86C1")),
#         ('TEXTCOLOR',(0,0),(-1,-1),colors.white),
#         ('ALIGN',(0,0),(0,0),'LEFT'), ('ALIGN',(1,0),(1,0),'RIGHT'),
#         ('FONTSIZE',(0,0),(-1,-1),9), ('FONTNAME',(0,0),(-1,-1),'Helvetica'),
#         ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
#         ('LEFTPADDING',(0,0),(0,-1),10), ('RIGHTPADDING',(-1,0),(-1,-1),10),
#     ]))
#     el.append(Spacer(1, 16))

#     # User question
#     # if user_query:
#     #     _section(el, "User Question")
#     #     el += [Paragraph(user_query, norm), Spacer(1, 10)]

#     # # SQL
#     # if sql:
#     #     _section(el, "Generated SQL Query")
#     #     el += [Paragraph(sql, ParagraphStyle('SQL', parent=styles['Code'], fontSize=9,
#     #                      textColor=colors.HexColor("#1A252F"), backColor=colors.HexColor("#EBF5FB"),
#     #                      leftIndent=8, rightIndent=8, borderPad=6)),
#     #            Spacer(1, 14)]

#     if not data:
#         el.append(Paragraph("No data found for this query.", norm))
#         doc.build(el); return

#     # Data table
#     _section(el, "Query Result Data")
#     el.append(Spacer(1, 2))
#     keys = list(data[0].keys())
#     cw   = 515 / len(keys)
#     rows = [[Paragraph(f"<b>{k.upper()}</b>", th) for k in keys]]
#     rows += [[Paragraph(str(row[k])[:40], td) for k in keys] for row in data]
#     el.append(Table(rows, colWidths=[cw]*len(keys), repeatRows=1, style=TableStyle([
#         ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#1A252F")),
#         ('TEXTCOLOR',(0,0),(-1,0),colors.white),
#         ('ALIGN',(0,0),(-1,-1),'CENTER'), ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
#         ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
#         ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white, colors.HexColor("#EBF5FB")]),
#         ('GRID',(0,0),(-1,-1),0.3,colors.HexColor("#AED6F1")),
#         ('LINEBELOW',(0,0),(-1,0),1.5,colors.HexColor("#2E86C1")),
#     ])))
#     el.append(Spacer(1, 20))

#     # Charts
#     chart_paths = generate_chart(data, keys, os.path.join("static", "charts"))
#     if chart_paths:
#         _section(el, "Data Visualization")
#         el.append(Spacer(1, 2))
#         for cp in chart_paths:
#             if os.path.exists(cp):
#                 el += [Image(cp, width=6.5*inch, height=3.5*inch), Spacer(1, 12)]
#         el.append(Spacer(1, 8))

#     # AI Analysis
#     if analysis:
#         _section(el, "AI Data Analysis")
#         el.append(Spacer(1, 4))
#         for label, key, bg, fg in [
#             ("✅  BENEFITS",                     "benefits",      "#D5F5E3", "#1E8449"),
#             ("⚠️  DISADVANTAGES / LIMITATIONS",  "disadvantages", "#FADBD8", "#C0392B"),
#             ("💡  DATA IMPROVEMENT SUGGESTIONS", "suggestions",   "#D6EAF8", "#1A5276"),
#         ]:
#             el.append(_table([[label]], [515], [
#                 ('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),
#                 ('TEXTCOLOR',(0,0),(-1,-1),colors.HexColor(fg)),
#                 ('FONTNAME',(0,0),(-1,-1),'Helvetica-Bold'),
#                 ('FONTSIZE',(0,0),(-1,-1),11),
#                 ('TOPPADDING',(0,0),(-1,-1),8), ('BOTTOMPADDING',(0,0),(-1,-1),8),
#                 ('LEFTPADDING',(0,0),(-1,-1),12),
#             ]))
#             el.append(Spacer(1, 6))
#             for item in analysis.get(key, []):
#                 el.append(Paragraph(f"  • {item}", a_styles[key]))
#             el.append(Spacer(1, 10))

#     # Footer
#     el += [
#         HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#AED6F1")),
#         Spacer(1, 6),
#         Paragraph("Generated by AI SQL Assistant | Powered by Groq LLM",
#                   ParagraphStyle('Ft', parent=styles['Normal'], fontSize=8,
#                                  textColor=colors.HexColor("#7F8C8D"), alignment=1))
#     ]
#     doc.build(el)


# =============================================================================================

# import os
# from datetime import datetime
# from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, HRFlowable
# from reportlab.lib import colors
# from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
# from reportlab.lib.units import inch
# from reportlab.lib.pagesizes import A4
# from services.chart_service import generate_chart

# styles = getSampleStyleSheet()

# def _style(name, parent_key='Normal', **kw):
#     return ParagraphStyle(name, parent=styles[parent_key], **kw)

# def _table(rows, widths, cmds):
#     t = Table(rows, colWidths=widths)
#     t.setStyle(TableStyle(cmds))
#     return t

# def _section(el, title):
#     sec_style = _style('Sec', 'Heading2', textColor=colors.HexColor("#1A252F"),
#                        fontSize=13, fontName='Helvetica-Bold', spaceBefore=12, spaceAfter=6)
#     el += [Paragraph(title, sec_style),
#            HRFlowable(width="100%", thickness=1, color=colors.HexColor("#2E86C1")),
#            Spacer(1, 6)]

# def generate_pdf(data, path, user_query=None, sql=None, analysis=None):
#     doc = SimpleDocTemplate(path, pagesize=A4,
#                             rightMargin=40, leftMargin=40, topMargin=40, bottomMargin=40)

#     norm  = _style('Norm', fontSize=10, textColor=colors.HexColor("#2C3E50"), spaceAfter=4)
#     th    = _style('TH',   fontSize=9,  textColor=colors.white, alignment=1)
#     td    = _style('TD',   fontSize=8.5,textColor=colors.HexColor("#2C3E50"), alignment=1)

#     a_styles = {
#         "benefits":      _style('Ben', fontSize=10, textColor=colors.HexColor("#1E8449"), leftIndent=10, spaceAfter=4),
#         "disadvantages": _style('Dis', fontSize=10, textColor=colors.HexColor("#C0392B"), leftIndent=10, spaceAfter=4),
#         "suggestions":   _style('Sug', fontSize=10, textColor=colors.HexColor("#1A5276"), leftIndent=10, spaceAfter=4),
#     }

#     el = []

#     # Header
#     el.append(_table([["AI SQL REPORT"]], [515], [
#         ('BACKGROUND',(0,0),(-1,-1),colors.HexColor("#1A252F")),
#         ('TEXTCOLOR',(0,0),(-1,-1),colors.white),
#         ('ALIGN',(0,0),(-1,-1),'CENTER'),
#         ('FONTSIZE',(0,0),(-1,-1),20),
#         ('FONTNAME',(0,0),(-1,-1),'Helvetica-Bold'),
#         ('TOPPADDING',(0,0),(-1,-1),14),
#         ('BOTTOMPADDING',(0,0),(-1,-1),14),
#     ]))
#     el.append(Spacer(1, 10))
#     el.append(_table([[
#         f"Generated: {datetime.now().strftime('%d %b %Y, %H:%M')}",
#         f"Total Records: {len(data) if data else 0}"
#     ]], [257, 258], [
#         ('BACKGROUND',(0,0),(-1,-1),colors.HexColor("#2E86C1")),
#         ('TEXTCOLOR',(0,0),(-1,-1),colors.white),
#         ('ALIGN',(0,0),(0,0),'LEFT'), ('ALIGN',(1,0),(1,0),'RIGHT'),
#         ('FONTSIZE',(0,0),(-1,-1),9), ('FONTNAME',(0,0),(-1,-1),'Helvetica'),
#         ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
#         ('LEFTPADDING',(0,0),(0,-1),10), ('RIGHTPADDING',(-1,0),(-1,-1),10),
#     ]))
#     el.append(Spacer(1, 16))

#     # User question
#     # if user_query:
#     #     _section(el, "User Question")
#     #     el += [Paragraph(user_query, norm), Spacer(1, 10)]

#     # # SQL
#     # if sql:
#     #     _section(el, "Generated SQL Query")
#     #     el += [Paragraph(sql, ParagraphStyle('SQL', parent=styles['Code'], fontSize=9,
#     #                      textColor=colors.HexColor("#1A252F"), backColor=colors.HexColor("#EBF5FB"),
#     #                      leftIndent=8, rightIndent=8, borderPad=6)),
#     #            Spacer(1, 14)]

#     if not data:
#         el.append(Paragraph("No data found for this query.", norm))
#         doc.build(el); return

#     # Data table
#     _section(el, "Query Result Data")
#     el.append(Spacer(1, 2))
#     keys = list(data[0].keys())
#     cw   = 515 / len(keys)
#     rows = [[Paragraph(f"<b>{k.upper()}</b>", th) for k in keys]]
#     rows += [[Paragraph(str(row[k])[:40], td) for k in keys] for row in data]
#     el.append(Table(rows, colWidths=[cw]*len(keys), repeatRows=1, style=TableStyle([
#         ('BACKGROUND',(0,0),(-1,0),colors.HexColor("#1A252F")),
#         ('TEXTCOLOR',(0,0),(-1,0),colors.white),
#         ('ALIGN',(0,0),(-1,-1),'CENTER'), ('VALIGN',(0,0),(-1,-1),'MIDDLE'),
#         ('TOPPADDING',(0,0),(-1,-1),6), ('BOTTOMPADDING',(0,0),(-1,-1),6),
#         ('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white, colors.HexColor("#EBF5FB")]),
#         ('GRID',(0,0),(-1,-1),0.3,colors.HexColor("#AED6F1")),
#         ('LINEBELOW',(0,0),(-1,0),1.5,colors.HexColor("#2E86C1")),
#     ])))
#     el.append(Spacer(1, 20))

#     # Charts — AI decides which charts to generate
#     chart_config = analysis.get("chart_config") if analysis else None
#     chart_paths = generate_chart(data, keys, os.path.join("static", "charts"), chart_config=chart_config)
#     if chart_paths:
#         _section(el, "Data Visualization")
#         el.append(Spacer(1, 2))

#         # Show AI chart reasoning
#         if chart_config:
#             chosen_charts = ", ".join([c.upper() for c in chart_config.get("chart_types", [])]) or "BAR"
#             insight = chart_config.get("insight", "")
#             reason_txt = f"<b>AI Selected Charts:</b> {chosen_charts}"
#             if insight:
#                 reason_txt += f"  |  <b>Why:</b> {insight}"
#             el.append(Paragraph(reason_txt, _style('ChartReason', fontSize=9,
#                                 textColor=colors.HexColor("#1A5276"),
#                                 backColor=colors.HexColor("#EBF5FB"),
#                                 borderPad=6, leftIndent=6, spaceAfter=8)))
#             el.append(Spacer(1, 6))

#         for cp in chart_paths:
#             if os.path.exists(cp):
#                 el += [Image(cp, width=6.5*inch, height=3.5*inch), Spacer(1, 12)]
#         el.append(Spacer(1, 8))

#     # AI Analysis
#     if analysis:
#         _section(el, "AI Data Analysis")
#         el.append(Spacer(1, 4))
#         for label, key, bg, fg in [
#             ("✅  BENEFITS",                     "benefits",      "#D5F5E3", "#1E8449"),
#             ("⚠️  DISADVANTAGES / LIMITATIONS",  "disadvantages", "#FADBD8", "#C0392B"),
#             ("💡  DATA IMPROVEMENT SUGGESTIONS", "suggestions",   "#D6EAF8", "#1A5276"),
#         ]:
#             el.append(_table([[label]], [515], [
#                 ('BACKGROUND',(0,0),(-1,-1),colors.HexColor(bg)),
#                 ('TEXTCOLOR',(0,0),(-1,-1),colors.HexColor(fg)),
#                 ('FONTNAME',(0,0),(-1,-1),'Helvetica-Bold'),
#                 ('FONTSIZE',(0,0),(-1,-1),11),
#                 ('TOPPADDING',(0,0),(-1,-1),8), ('BOTTOMPADDING',(0,0),(-1,-1),8),
#                 ('LEFTPADDING',(0,0),(-1,-1),12),
#             ]))
#             el.append(Spacer(1, 6))
#             for item in analysis.get(key, []):
#                 el.append(Paragraph(f"  • {item}", a_styles[key]))
#             el.append(Spacer(1, 10))

#     # Footer
#     el += [
#         HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#AED6F1")),
#         Spacer(1, 6),
#         Paragraph("Generated by AI SQL Assistant | Powered by Groq LLM",
#                   ParagraphStyle('Ft', parent=styles['Normal'], fontSize=8,
#                                  textColor=colors.HexColor("#7F8C8D"), alignment=1))
#     ]
#     doc.build(el)



import os
from datetime import datetime
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer, Image, HRFlowable
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.lib.pagesizes import A4
from services.chart_service import generate_chart

styles = getSampleStyleSheet()

def _style(name, parent_key='Normal', **kw):
    return ParagraphStyle(name, parent=styles[parent_key], **kw)

def _table(rows, widths, cmds):
    t = Table(rows, colWidths=widths)
    t.setStyle(TableStyle(cmds))
    return t

def generate_pdf(data, path, user_query=None, sql=None, analysis=None):
    doc = SimpleDocTemplate(path, pagesize=A4,
                            rightMargin=36, leftMargin=36, topMargin=30, bottomMargin=30)

    th = _style('TH', fontSize=8,  textColor=colors.white, alignment=1)
    td = _style('TD', fontSize=7.5, textColor=colors.HexColor("#2C3E50"), alignment=1)
    ai = {
        "benefits":      _style('Ben', fontSize=8.5, textColor=colors.HexColor("#1E8449"), leftIndent=8, spaceAfter=2),
        "disadvantages": _style('Dis', fontSize=8.5, textColor=colors.HexColor("#C0392B"), leftIndent=8, spaceAfter=2),
        "suggestions":   _style('Sug', fontSize=8.5, textColor=colors.HexColor("#1A5276"), leftIndent=8, spaceAfter=2),
    }

    el = []

    # ── Header (compact single row) ──
    el.append(_table([[
        "AI SQL REPORT",
        f"{datetime.now().strftime('%d %b %Y, %H:%M')}  |  Records: {len(data) if data else 0}"
    ]], [320, 195], [
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor("#1A252F")),
        ('TEXTCOLOR',  (0,0), (-1,-1), colors.white),
        ('ALIGN',      (0,0), (0,0),   'LEFT'),
        ('ALIGN',      (1,0), (1,0),   'RIGHT'),
        ('FONTNAME',   (0,0), (0,0),   'Helvetica-Bold'),
        ('FONTSIZE',   (0,0), (0,0),   14),
        ('FONTSIZE',   (1,0), (1,0),   8),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING',  (0,0), (0,-1), 10),
        ('RIGHTPADDING', (-1,0),(-1,-1),10),
    ]))
    el.append(Spacer(1, 8))

    if not data:
        el.append(Paragraph("No data found.", _style('N', fontSize=9)))
        doc.build(el); return

    # ── Data Table ──
    el.append(Paragraph("<b>Query Result</b>", _style('ST', fontSize=10, textColor=colors.HexColor("#1A252F"), spaceAfter=3)))
    el.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#2E86C1")))
    el.append(Spacer(1, 3))

    keys = list(data[0].keys())
    cw   = 523 / len(keys)
    rows = [[Paragraph(f"<b>{k.upper()}</b>", th) for k in keys]]
    rows += [[Paragraph(str(row[k])[:35], td) for k in keys] for row in data]
    el.append(Table(rows, colWidths=[cw]*len(keys), repeatRows=1, style=TableStyle([
        ('BACKGROUND',   (0,0), (-1,0),  colors.HexColor("#1A252F")),
        ('TEXTCOLOR',    (0,0), (-1,0),  colors.white),
        ('ALIGN',        (0,0), (-1,-1), 'CENTER'),
        ('VALIGN',       (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING',   (0,0), (-1,-1), 4),
        ('BOTTOMPADDING',(0,0), (-1,-1), 4),
        ('ROWBACKGROUNDS',(0,1),(-1,-1), [colors.white, colors.HexColor("#EBF5FB")]),
        ('GRID',         (0,0), (-1,-1), 0.3, colors.HexColor("#AED6F1")),
        ('LINEBELOW',    (0,0), (-1,0),  1.2, colors.HexColor("#2E86C1")),
    ])))
    el.append(Spacer(1, 10))

    # ── Charts (2 charts side by side to save space) ──
    chart_config = analysis.get("chart_config") if analysis else None
    chart_paths  = generate_chart(data, keys, os.path.join("static", "charts"), chart_config=chart_config)
    if chart_paths:
        el.append(Paragraph("<b>Data Visualization</b>", _style('ST2', fontSize=10, textColor=colors.HexColor("#1A252F"), spaceAfter=3)))
        el.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#2E86C1")))
        el.append(Spacer(1, 3))

        if chart_config:
            chosen  = ", ".join([c.upper() for c in chart_config.get("chart_types", [])]) or "BAR"
            insight = chart_config.get("insight", "")
            txt     = f"<b>AI Charts:</b> {chosen}" + (f"  —  {insight}" if insight else "")
            el.append(Paragraph(txt, _style('CR', fontSize=8, textColor=colors.HexColor("#1A5276"), spaceAfter=4)))

        imgs = [cp for cp in chart_paths if os.path.exists(cp)]
        if len(imgs) == 2:
            # Side by side — saves one full page
            el.append(Table(
                [[Image(imgs[0], width=3.8*inch, height=2.4*inch),
                  Image(imgs[1], width=3.8*inch, height=2.4*inch)]],
                colWidths=[3.9*inch, 3.9*inch],
                style=TableStyle([('ALIGN', (0,0),(-1,-1),'CENTER'),
                                  ('VALIGN',(0,0),(-1,-1),'MIDDLE')])
            ))
        else:
            for cp in imgs:
                el.append(Image(cp, width=6*inch, height=3*inch))
        el.append(Spacer(1, 8))

    # ── AI Analysis (compact inline bullets) ──
    if analysis:
        el.append(Paragraph("<b>AI Analysis</b>", _style('ST3', fontSize=10, textColor=colors.HexColor("#1A252F"), spaceAfter=3)))
        el.append(HRFlowable(width="100%", thickness=0.8, color=colors.HexColor("#2E86C1")))
        el.append(Spacer(1, 3))

        for label, key, bg, fg in [
            ("✅ Benefits",    "benefits",      "#D5F5E3", "#1E8449"),
            ("⚠️ Limitations", "disadvantages", "#FADBD8", "#C0392B"),
            ("💡 Suggestions", "suggestions",   "#D6EAF8", "#1A5276"),
        ]:
            items = analysis.get(key, [])
            if not items: continue
            content = "  •  ".join(items)  # inline to save vertical space
            el.append(_table([[
                Paragraph(f"<b>{label}</b>", _style(f'L{key}', fontSize=8.5, textColor=colors.HexColor(fg))),
                Paragraph(content, _style(f'C{key}', fontSize=8, textColor=colors.HexColor(fg)))
            ]], [105, 418], [
                ('BACKGROUND',    (0,0), (-1,-1), colors.HexColor(bg)),
                ('VALIGN',        (0,0), (-1,-1), 'TOP'),
                ('TOPPADDING',    (0,0), (-1,-1), 6),
                ('BOTTOMPADDING', (0,0), (-1,-1), 6),
                ('LEFTPADDING',   (0,0), (-1,-1), 8),
                ('GRID',          (0,0), (-1,-1), 0, colors.white),
            ]))
            el.append(Spacer(1, 4))

    # ── Footer ──
    el += [
        Spacer(1, 6),
        HRFlowable(width="100%", thickness=0.5, color=colors.HexColor("#AED6F1")),
        Paragraph("Generated by AI SQL Assistant | Powered by Groq LLM",
                  ParagraphStyle('Ft', parent=styles['Normal'], fontSize=7,
                                 textColor=colors.HexColor("#7F8C8D"), alignment=1))
    ]

    doc.build(el)