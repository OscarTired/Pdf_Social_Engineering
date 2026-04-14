"""Genera PDF con apariencia de factura y enlace al payload."""

import os
from reportlab.lib.pagesizes import letter
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from reportlab.pdfgen import canvas
from reportlab.platypus import Table, TableStyle

PAYLOAD_URL = "http://localhost:8080"
OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "factura_pendiente.pdf")


def create_pdf():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    c = canvas.Canvas(OUTPUT_FILE, pagesize=letter)
    width, height = letter

    # Cabecera
    c.setFillColor(HexColor("#1a237e"))
    c.rect(0, height - 100, width, 100, fill=True, stroke=False)

    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica-Bold", 28)
    c.drawString(40, height - 55, "SECURITAS")

    c.setFont("Helvetica", 11)
    c.drawString(40, height - 75, "Servicios Financieros Globales S.A.C.")

    c.setFont("Helvetica-Bold", 22)
    c.drawRightString(width - 40, height - 55, "FACTURA")

    c.setFont("Helvetica", 10)
    c.drawRightString(width - 40, height - 75, "N. FAC-2026-00847")

    # Detalles de factura
    y = height - 140

    c.setFillColor(HexColor("#333333"))
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Fecha de emision:")
    c.setFont("Helvetica", 11)
    c.drawString(170, y, "13 de abril de 2026")

    c.setFont("Helvetica-Bold", 11)
    c.drawString(350, y, "Fecha de vencimiento:")
    c.setFont("Helvetica", 11)
    c.drawString(500, y, "20 de abril de 2026")

    y -= 30
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "Cliente:")
    c.setFont("Helvetica", 11)
    c.drawString(100, y, "Departamento de Tecnologia - Empresa XYZ")

    y -= 18
    c.setFont("Helvetica-Bold", 11)
    c.drawString(40, y, "RUC:")
    c.setFont("Helvetica", 11)
    c.drawString(100, y, "20548763210")

    # Banner de urgencia
    y -= 45
    c.setFillColor(HexColor("#ff1744"))
    c.roundRect(40, y - 5, width - 80, 35, 5, fill=True, stroke=False)

    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica-Bold", 13)
    c.drawCentredString(width / 2, y + 7,
                        "PAGO PENDIENTE -- ACCION REQUERIDA INMEDIATAMENTE")

    # Tabla
    y -= 50

    table_data = [
        ["Codigo", "Descripcion", "Cant.", "Precio Unit.", "Total"],
        ["SRV-001", "Auditoria de seguridad informatica", "1", "S/ 2,500.00", "S/ 2,500.00"],
        ["SRV-002", "Pruebas de penetracion (pentest)", "1", "S/ 3,800.00", "S/ 3,800.00"],
        ["SRV-003", "Consultoria GDPR / Proteccion de datos", "1", "S/ 1,200.00", "S/ 1,200.00"],
        ["SRV-004", "Monitoreo SOC 24/7 (mensual)", "3", "S/ 950.00", "S/ 2,850.00"],
        ["", "", "", "Subtotal:", "S/ 10,350.00"],
        ["", "", "", "IGV (18%):", "S/ 1,863.00"],
        ["", "", "", "TOTAL:", "S/ 12,213.00"],
    ]

    col_widths = [70, 220, 40, 90, 90]
    table = Table(table_data, colWidths=col_widths)

    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), HexColor("#1a237e")),
        ('TEXTCOLOR', (0, 0), (-1, 0), HexColor("#ffffff")),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, 0), 10),
        ('FONTNAME', (0, 1), (-1, -1), 'Helvetica'),
        ('FONTSIZE', (0, 1), (-1, -1), 9),
        ('ALIGN', (2, 0), (-1, -1), 'CENTER'),
        ('ALIGN', (3, 0), (-1, -1), 'RIGHT'),
        ('ALIGN', (4, 0), (-1, -1), 'RIGHT'),
        ('GRID', (0, 0), (-1, 4), 0.5, HexColor("#cccccc")),
        ('BACKGROUND', (0, 1), (-1, 1), HexColor("#f5f5f5")),
        ('BACKGROUND', (0, 3), (-1, 3), HexColor("#f5f5f5")),
        ('FONTNAME', (3, -1), (4, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (3, -1), (4, -1), 11),
        ('TEXTCOLOR', (4, -1), (4, -1), HexColor("#d32f2f")),
        ('LINEABOVE', (3, -3), (-1, -3), 1, HexColor("#1a237e")),
        ('TOPPADDING', (0, 0), (-1, -1), 6),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))

    table_width = sum(col_widths)
    table_x = (width - table_width) / 2
    table.wrapOn(c, width, height)
    table.drawOn(c, table_x, y - len(table_data) * 25)

    # Boton de accion
    btn_y = y - len(table_data) * 25 - 60
    btn_width = 320
    btn_height = 50
    btn_x = (width - btn_width) / 2

    c.setFillColor(HexColor("#d32f2f"))
    c.roundRect(btn_x, btn_y, btn_width, btn_height, 8, fill=True, stroke=False)

    c.setFillColor(HexColor("#b71c1c"))
    c.roundRect(btn_x, btn_y - 3, btn_width, 8, 3, fill=True, stroke=False)

    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica-Bold", 15)
    c.drawCentredString(width / 2, btn_y + 18, "VERIFICAR Y PAGAR AHORA")

    c.linkURL(PAYLOAD_URL, (btn_x, btn_y, btn_x + btn_width, btn_y + btn_height))

    # Texto secundario
    btn_y -= 30
    c.setFillColor(HexColor("#666666"))
    c.setFont("Helvetica", 8)
    c.drawCentredString(width / 2, btn_y,
                        "Si no realiza el pago antes de la fecha de vencimiento, "
                        "se aplicaran recargos del 5% mensual.")

    btn_y -= 15
    c.setFont("Helvetica", 8)
    c.drawCentredString(width / 2, btn_y,
                        "Para consultas, contacte a facturacion@securitas-global.com "
                        "| Tel: +51 1 234 5678")

    # Pie de pagina
    c.setFillColor(HexColor("#1a237e"))
    c.rect(0, 0, width, 40, fill=True, stroke=False)

    c.setFillColor(HexColor("#ffffff"))
    c.setFont("Helvetica", 8)
    c.drawCentredString(width / 2, 22,
                        "SECURITAS -- Servicios Financieros Globales S.A.C. "
                        "| Av. Javier Prado Este 4600, Lima - Peru")
    c.drawCentredString(width / 2, 10,
                        "Este documento es confidencial. "
                        "Si lo recibio por error, notifique al remitente.")

    c.save()
    print(f"PDF generado: {OUTPUT_FILE}")


if __name__ == "__main__":
    create_pdf()
