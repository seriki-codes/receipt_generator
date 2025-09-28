from os import startfile

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from datetime import datetime, date


def generate_gym_receipt(filename="audu_gym_equipment_receipt.pdf"):
    doc = SimpleDocTemplate(filename, pagesize=A4)
    styles = getSampleStyleSheet()
    elements = []

    # Company Header
    company_name = Paragraph("<b>EINSOF Integrated Services Ltd.</b>", styles['Title'])
    company_info = Paragraph(
        "9 Adekunle Kuye street, <br/>Surulere, Lagos, <br/>Nigeria<br/>Phone: +234-8036-008-504<br/>Email: sales@einsof.com", styles['Normal'])

    elements.append(company_name)
    elements.append(company_info)
    elements.append(Spacer(1, 12))

    # Receipt Details
    receipt_title = Paragraph("<b>RECEIPT</b>", styles['Heading2'])
    receipt_date = Paragraph(f"Date: {date(2025,6,28).strftime('%d-%m-%Y')}", styles['Normal'])
    # receipt_date = Paragraph(f"Date: {dateti.today().strftime('%d-%m-%Y')}", styles['Normal'])
    receipt_number = Paragraph("Receipt No: 2025-389", styles['Normal'])

    elements.append(receipt_title)
    elements.append(receipt_date)
    elements.append(receipt_number)
    elements.append(Spacer(1, 12))

    # Customer Info
    customer_info = Paragraph("<b>Customer:</b><br/> Audu Usman Shehu <br/>  A19, Promanade Estate,<br/> Lokogoma, Abuja.", styles['Normal'])
    elements.append(customer_info)
    elements.append(Spacer(1, 12))

    # Items Table
    data = [
        ["Item", "Quantity", "Unit Price (₦)", "Total (₦)"],
        ["Generic Adjustable Sit-up Bench", "1", "129,000", "129,000"],
        ["Adjustable Dumbbell Set", "2", "75,000", "150,000"],
        ["Workout Bench", "1", "60,000", "60,000"],
        ["Yoga Mat", "1", "15,000", "15,000"],
        ["", "", "Subtotal", "354,000"],
        ["", "", "VAT (7.5%)", "26,550"],
        ["", "", "Grand Total", "380,550"],
    ]

    table = Table(data, colWidths=[200, 70, 100, 100])
    table.setStyle(TableStyle([
        ('BACKGROUND', (0, 0), (-1, 0), colors.grey),
        ('TEXTCOLOR', (0, 0), (-1, 0), colors.whitesmoke),
        ('ALIGN', (1, 1), (-1, -1), 'CENTER'),
        ('GRID', (0, 0), (-1, -1), 1, colors.black),
        ('FONTNAME', (0, 0), (-1, 0), 'Helvetica-Bold'),
    ]))

    elements.append(table)
    elements.append(Spacer(1, 24))

    # Footer
    footer = Paragraph("<i>Thank you for your purchase! Stay strong, stay fit 💪🏽</i>", styles['Normal'])
    elements.append(footer)

    doc.build(elements)
    print(f"Receipt saved as {filename}")


# Generate the receipt
generate_gym_receipt()
startfile("gym_equipment_receipt_2.pdf")
