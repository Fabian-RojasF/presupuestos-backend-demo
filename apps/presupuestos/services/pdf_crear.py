from io import BytesIO

from reportlab.lib import colors
from reportlab.lib.units import cm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.styles import getSampleStyleSheet
from dotenv import load_dotenv
import os

load_dotenv()

def crear_pdf(presupuesto):
    def header(canvas, doc):
        nombre = os.getenv('NOMBRE')
        empresa = os.getenv('EMPRESA')
        telefono = os.getenv('TELEFONO')
        canvas.saveState()

        canvas.setFillColor(colors.black)
        canvas.setStrokeColor(colors.black)
        canvas.rect(0, doc.height + doc.topMargin, doc.width + 2 * doc.leftMargin, 4.5 * cm, fill=1)

        canvas.setFillColor(colors.white)
        canvas.setFont("Helvetica-Bold", 16)
        canvas.drawString(2 * cm, doc.height + doc.topMargin + 2 * cm, empresa)

        canvas.setFont("Helvetica", 9)
        canvas.drawString(2 * cm, doc.height + doc.topMargin + 1.6 * cm, f"Contacto: {nombre}")
        canvas.drawString(2 * cm, doc.height + doc.topMargin + 1.2 * cm, f"Teléfono: {telefono}")

        canvas.setFont("Helvetica-Bold", 12)
        canvas.drawString(2 * cm, doc.height + doc.topMargin + 0.6 * cm, "Cliente:")
        canvas.setFont("Helvetica", 9)
        canvas.drawString(2 * cm, doc.height + doc.topMargin + 0.2 * cm, f'Nombre: {presupuesto.nombre_cliente}')
        canvas.drawString(8 * cm, doc.height + doc.topMargin + 0.2 * cm, f'Direccion: {presupuesto.direccion_cliente}')
        canvas.drawString(16 * cm, doc.height + doc.topMargin + 0.2 * cm, f'Telefono: {presupuesto.telefono_cliente}')

        canvas.restoreState()

    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer)
    styles = getSampleStyleSheet()
    espacio = Spacer(1,12)
    titulo_m = Paragraph("Materiales:", styles["BodyText"])
    titulo_mo = Paragraph("Mano de obra:", styles["BodyText"])

    datos_materiales = [["Material", "Precio", "Cantidad", "Unidad", "Total"]]

    for m in presupuesto.materiales.all():
        datos_materiales.append([
            m.material,
            m.precio,
            m.cantidad,
            m.unidad,
            m.total
        ])

    datos_mo = [["Descripcion", "Precio", "Cantidad", "Unidad", "Total"]]

    for mano_obra in presupuesto.mano_de_obra.all():
        datos_mo.append([
            mano_obra.descripcion,
            mano_obra.precio,
            mano_obra.cantidad,
            mano_obra.unidad,
            mano_obra.total
        ])

    mano_de_obra = Table(datos_mo, colWidths=[7*cm, 3*cm, 2*cm, 2*cm, 3*cm])

    mano_de_obra.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ("TOPPADDING", (0, 1), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 4),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
    ]))

    materiales = Table(datos_materiales, colWidths=[7*cm, 3*cm, 2*cm, 2*cm, 3*cm])

    materiales.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.grey),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.whitesmoke),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("BOTTOMPADDING", (0, 0), (-1, 0), 12),
        ("TOPPADDING", (0, 1), (-1, -1), 4),
        ("BOTTOMPADDING", (0, 1), (-1, -1), 4),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.black),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.lightgrey]),
    ]))

    datos_totales = [
        [f'Sub Total = ${presupuesto.sub_total}'],
        [f'IVA (19%) = ${presupuesto.iva}'],
        [f'Total = ${presupuesto.total}']
    ]

    tabla_totales = Table(datos_totales, colWidths=[6*cm])
    tabla_totales.setStyle(TableStyle([
        ('ALIGN', (0, 0), (-1, -1), 'RIGHT'),
        ('FONTNAME', (0, -1), (-1, -1), 'Helvetica-Bold'),  # Total en negrita
    ]))
    tabla_totales.hAlign = 'RIGHT'

    notas = Paragraph(f'*{presupuesto.consideraciones}', styles["BodyText"])


    doc.build([titulo_m, espacio, materiales,espacio, titulo_mo, espacio, mano_de_obra, espacio,tabla_totales, espacio, notas], onFirstPage=header)

    buffer.seek(0)

    return buffer
