from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, HRFlowable, KeepTogether
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_LEFT, TA_RIGHT
from dotenv import load_dotenv
import os

load_dotenv()

# Paleta sobria y arquitectónica
INK_PRIMARY = colors.HexColor('#1B2A38')
ACCENT_STEEL = colors.HexColor('#3B6978')
TEXT_BODY = colors.HexColor('#2D3748')
TEXT_MUTED = colors.HexColor('#64748B')
SURFACE_TINT = colors.HexColor('#F4F7F9')
ROW_ALT = colors.HexColor('#F9FBFD')
RULE_LIGHT = colors.HexColor('#DCE3E8')
HEADER_META = colors.HexColor('#D8E2EA')


def formato_clp(valor):
    try:
        numero = int(round(float(valor)))
        return f"${numero:,.0f}".replace(",", ".")
    except (ValueError, TypeError):
        return f"${valor}"


def crear_pdf(presupuesto):
    margen_x = 1.6 * cm
    margen_top = 1.6 * cm
    margen_bottom = 1.8 * cm

    def header(canvas, doc):
        nombre = os.getenv('NOMBRE') or ''
        empresa = os.getenv('EMPRESA') or ''
        telefono = os.getenv('TELEFONO') or ''
        page_w, page_h = doc.pagesize

        canvas.saveState()

        # Banda superior principal
        banda_h = 2.6 * cm
        banda_y = page_h - banda_h
        canvas.setFillColor(INK_PRIMARY)
        canvas.rect(0, banda_y, page_w, banda_h, stroke=0, fill=1)

        # Línea de acento bajo la banda superior
        acento_h = 0.08 * cm
        canvas.setFillColor(ACCENT_STEEL)
        canvas.rect(0, banda_y - acento_h, page_w, acento_h, stroke=0, fill=1)

        # Datos de empresa (izquierda) y contacto (derecha)
        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 17)
        canvas.drawString(margen_x, page_h - 1.52 * cm, empresa)

        canvas.setFillColor(HEADER_META)
        canvas.setFont("Helvetica", 9)
        canvas.drawRightString(page_w - margen_x, page_h - 1.18 * cm, f"Contacto: {nombre}")
        canvas.drawRightString(page_w - margen_x, page_h - 1.68 * cm, f"Teléfono: {telefono}")

        # Banda de datos del cliente
        cliente_h = 1.65 * cm
        cliente_y = banda_y - acento_h - cliente_h
        canvas.setFillColor(SURFACE_TINT)
        canvas.rect(0, cliente_y, page_w, cliente_h, stroke=0, fill=1)

        canvas.setStrokeColor(RULE_LIGHT)
        canvas.setLineWidth(0.75)
        canvas.line(0, cliente_y, page_w, cliente_y)

        canvas.setFillColor(ACCENT_STEEL)
        canvas.setFont("Helvetica-Bold", 9.5)
        canvas.drawString(margen_x, cliente_y + 1.08 * cm, "Cliente:")

        canvas.setFillColor(TEXT_BODY)
        canvas.setFont("Helvetica", 9)
        y_cliente_datos = cliente_y + 0.45 * cm
        canvas.drawString(margen_x, y_cliente_datos, f"Nombre: {presupuesto.nombre_cliente}")
        canvas.drawString(margen_x + 6.4 * cm, y_cliente_datos, f"Dirección: {presupuesto.direccion_cliente}")
        canvas.drawRightString(page_w - margen_x, y_cliente_datos, f"Teléfono: {presupuesto.telefono_cliente}")

        canvas.restoreState()

    def later_pages(canvas, doc):
        page_w, page_h = doc.pagesize
        canvas.saveState()
        canvas.setFillColor(INK_PRIMARY)
        canvas.rect(0, page_h - 0.12 * cm, page_w, 0.12 * cm, stroke=0, fill=1)
        canvas.restoreState()

    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=letter,
        leftMargin=margen_x,
        rightMargin=margen_x,
        topMargin=margen_top,
        bottomMargin=margen_bottom,
    )
    styles = getSampleStyleSheet()
    ancho_total = doc.width

    espacio_sm = Spacer(1, 6)
    espacio_md = Spacer(1, 12)
    espacio_lg = Spacer(1, 18)

    estilo_celda = ParagraphStyle(
        'CeldaTexto',
        parent=styles['BodyText'],
        fontName='Helvetica',
        fontSize=9,
        leading=12,
        textColor=TEXT_BODY,
        alignment=TA_LEFT,
    )

    estilo_titulo_trabajo = ParagraphStyle(
        'TituloTrabajo',
        parent=styles['Heading3'],
        fontName='Helvetica-Bold',
        textColor=INK_PRIMARY,
        fontSize=11.5,
        leading=15,
        spaceAfter=0,
        spaceBefore=0,
    )

    estilo_subtitulo = ParagraphStyle(
        'Subtitulo',
        parent=styles['BodyText'],
        fontName='Helvetica-Bold',
        fontSize=9.5,
        leading=13,
        textColor=ACCENT_STEEL,
        spaceAfter=4,
        spaceBefore=4,
        keepWithNext=True,
    )

    estilo_total_trabajo = ParagraphStyle(
        'TotalTrabajo',
        parent=styles['BodyText'],
        alignment=TA_RIGHT,
        fontSize=10.5,
        leading=14,
        fontName='Helvetica-Bold',
        textColor=INK_PRIMARY,
        rightIndent=8,
    )

    estilo_notas = ParagraphStyle(
        'Notas',
        parent=styles['BodyText'],
        fontName='Helvetica-Oblique',
        fontSize=8.5,
        leading=12.5,
        textColor=TEXT_MUTED,
        spaceBefore=0,
        spaceAfter=0,
    )

    def crear_estilo_tabla(cols_derecha, col_label_subtotal):
        comandos = [
            ("BACKGROUND", (0, 0), (-1, 0), SURFACE_TINT),
            ("TEXTCOLOR", (0, 0), (-1, 0), INK_PRIMARY),
            ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
            ("FONTSIZE", (0, 0), (-1, 0), 8.5),
            ("TOPPADDING", (0, 0), (-1, 0), 7),
            ("BOTTOMPADDING", (0, 0), (-1, 0), 7),
            ("LINEABOVE", (0, 0), (-1, 0), 0.75, RULE_LIGHT),
            ("LINEBELOW", (0, 0), (-1, 0), 1.0, ACCENT_STEEL),

            ("TEXTCOLOR", (0, 1), (-1, -2), TEXT_BODY),
            ("FONTNAME", (0, 1), (-1, -2), "Helvetica"),
            ("FONTSIZE", (0, 1), (-1, -2), 9),
            ("TOPPADDING", (0, 1), (-1, -2), 6),
            ("BOTTOMPADDING", (0, 1), (-1, -2), 6),
            ("LEFTPADDING", (0, 0), (-1, -1), 8),
            ("RIGHTPADDING", (0, 0), (-1, -1), 8),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("ALIGN", (0, 0), (-1, -1), "LEFT"),
            ("ROWBACKGROUNDS", (0, 1), (-1, -2), [colors.white, ROW_ALT]),
            ("LINEBELOW", (0, 1), (-1, -2), 0.4, RULE_LIGHT),

            # Fila de subtotal integrada (evita huérfanos en saltos de página)
            ("SPAN", (0, -1), (col_label_subtotal, -1)),
            ("BACKGROUND", (0, -1), (-1, -1), colors.white),
            ("ALIGN", (0, -1), (-1, -1), "RIGHT"),
            ("FONTNAME", (0, -1), (-1, -1), "Helvetica-Bold"),
            ("FONTSIZE", (0, -1), (-1, -1), 9),
            ("TEXTCOLOR", (0, -1), (col_label_subtotal, -1), TEXT_MUTED),
            ("TEXTCOLOR", (-1, -1), (-1, -1), INK_PRIMARY),
            ("TOPPADDING", (0, -1), (-1, -1), 7),
            ("BOTTOMPADDING", (0, -1), (-1, -1), 5),
            ("NOSPLIT", (0, -2), (-1, -1)),
        ]
        for col in cols_derecha:
            comandos.append(("ALIGN", (col, 0), (col, -2), "RIGHT"))
        return TableStyle(comandos)

    estilo_tabla_materiales = crear_estilo_tabla(cols_derecha=[1, 2, 3], col_label_subtotal=2)
    estilo_tabla_mo = crear_estilo_tabla(cols_derecha=[1, 2, 4], col_label_subtotal=3)

    # Espacio inicial para despejar la cabecera de la primera página
    elementos = [Spacer(1, 3.25 * cm)]

    for trabajo in presupuesto.trabajos.all():
        titulo_trabajo_data = [[Paragraph(f"{trabajo.name}", estilo_titulo_trabajo)]]
        titulo_trabajo_tabla = Table(titulo_trabajo_data, colWidths=[ancho_total])
        titulo_trabajo_tabla.setStyle(TableStyle([
            ('BACKGROUND', (0, 0), (-1, -1), SURFACE_TINT),
            ('LINEBEFORE', (0, 0), (0, -1), 3.0, ACCENT_STEEL),
            ('TOPPADDING', (0, 0), (-1, -1), 7),
            ('BOTTOMPADDING', (0, 0), (-1, -1), 7),
            ('LEFTPADDING', (0, 0), (-1, -1), 11),
            ('RIGHTPADDING', (0, 0), (-1, -1), 10),
        ]))
        elementos.append(titulo_trabajo_tabla)
        elementos.append(espacio_sm)

        materiales_qs = list(trabajo.materiales.all())
        if materiales_qs:
            col_mat = [ancho_total * 0.46, ancho_total * 0.20, ancho_total * 0.14, ancho_total * 0.20]
            datos_materiales = [["Material", "Precio", "Cantidad", "Total"]]
            for m in materiales_qs:
                datos_materiales.append([
                    Paragraph(str(m.material), estilo_celda),
                    formato_clp(m.precio),
                    str(m.cantidad),
                    formato_clp(m.total),
                ])
            total_mat = sum(m.total for m in materiales_qs)
            datos_materiales.append(["Total Materiales:", "", "", formato_clp(total_mat)])

            elementos.append(Paragraph("Materiales:", estilo_subtitulo))
            tabla_materiales = Table(datos_materiales, colWidths=col_mat, repeatRows=1)
            tabla_materiales.setStyle(estilo_tabla_materiales)
            elementos.append(tabla_materiales)
            elementos.append(espacio_md)

        mo_qs = list(trabajo.mano_de_obra.all())
        if mo_qs:
            col_mo = [
                ancho_total * 0.34,
                ancho_total * 0.18,
                ancho_total * 0.13,
                ancho_total * 0.15,
                ancho_total * 0.20,
            ]
            datos_mo = [["Descripción", "Precio", "Cantidad", "Unidad", "Total"]]
            for mano_obra in mo_qs:
                datos_mo.append([
                    Paragraph(str(mano_obra.descripcion), estilo_celda),
                    formato_clp(mano_obra.precio),
                    str(mano_obra.cantidad),
                    str(mano_obra.unidad),
                    formato_clp(mano_obra.total),
                ])
            total_mo_val = sum(mo.total for mo in mo_qs)
            datos_mo.append(["Total Mano de Obra:", "", "", "", formato_clp(total_mo_val)])

            elementos.append(Paragraph("Mano de obra:", estilo_subtitulo))
            tabla_mo = Table(datos_mo, colWidths=col_mo, repeatRows=1)
            tabla_mo.setStyle(estilo_tabla_mo)
            elementos.append(tabla_mo)
            elementos.append(espacio_md)

        total_trabajo = Paragraph(f"Total trabajo: {formato_clp(trabajo.total)}", estilo_total_trabajo)
        elementos.append(total_trabajo)
        elementos.append(espacio_sm)
        elementos.append(HRFlowable(width="100%", thickness=0.6, color=RULE_LIGHT))
        elementos.append(espacio_lg)

    # Resumen de totales finales
    datos_totales = [
        ["Sub Total", formato_clp(presupuesto.sub_total)],
        ["IVA (19%)", formato_clp(presupuesto.iva)],
        ["Total", formato_clp(presupuesto.total)],
    ]

    tabla_totales = Table(datos_totales, colWidths=[3.8 * cm, 3.6 * cm])
    tabla_totales.setStyle(TableStyle([
        ('ALIGN', (0, 0), (0, -1), 'LEFT'),
        ('ALIGN', (1, 0), (1, -1), 'RIGHT'),
        ('FONTNAME', (0, 0), (-1, 1), 'Helvetica'),
        ('FONTSIZE', (0, 0), (-1, 1), 9.5),
        ('TEXTCOLOR', (0, 0), (0, 1), TEXT_MUTED),
        ('TEXTCOLOR', (1, 0), (1, 1), TEXT_BODY),
        ('TOPPADDING', (0, 0), (-1, 1), 5),
        ('BOTTOMPADDING', (0, 0), (-1, 1), 5),
        ('LEFTPADDING', (0, 0), (-1, -1), 10),
        ('RIGHTPADDING', (0, 0), (-1, -1), 10),

        ('BACKGROUND', (0, 2), (-1, 2), SURFACE_TINT),
        ('LINEABOVE', (0, 2), (-1, 2), 1.2, ACCENT_STEEL),
        ('FONTNAME', (0, 2), (-1, 2), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 2), (-1, 2), 11),
        ('TEXTCOLOR', (0, 2), (-1, 2), INK_PRIMARY),
        ('TOPPADDING', (0, 2), (-1, 2), 8),
        ('BOTTOMPADDING', (0, 2), (-1, 2), 8),
    ]))
    tabla_totales.hAlign = 'RIGHT'

    notas_tabla = Table([[Paragraph(f"*{presupuesto.consideraciones}", estilo_notas)]], colWidths=[ancho_total])
    notas_tabla.setStyle(TableStyle([
        ('LINEBEFORE', (0, 0), (0, 0), 2.0, RULE_LIGHT),
        ('LEFTPADDING', (0, 0), (0, 0), 10),
        ('RIGHTPADDING', (0, 0), (0, 0), 4),
        ('TOPPADDING', (0, 0), (0, 0), 3),
        ('BOTTOMPADDING', (0, 0), (0, 0), 3),
    ]))

    elementos.append(KeepTogether([tabla_totales, espacio_md, notas_tabla]))

    doc.build(elementos, onFirstPage=header, onLaterPages=later_pages)

    buffer.seek(0)

    return buffer